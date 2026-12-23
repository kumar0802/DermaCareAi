"""Symptom input (typing or speech), symptom matching and limited OTC guidance."""
import json
import os
import re

import pandas as pd
import streamlit as st
from groq import Groq
from langchain_groq import ChatGroq

SYMPTOMS = ["itching", "burning", "pain", "redness", "dry or rough skin", "scaling",
            "ring-shaped patch", "pimples or blackheads", "oily skin", "blisters",
            "oozing or crusting", "bite marks", "raised bumps", "white patches",
            "thick silvery patches", "rash in skin folds", "rash after a new medicine",
            "worse after sun", "new or changing spot", "purple spots", "joint pain"]

PROFILE = {
    "Acne": ["pimples or blackheads", "oily skin", "redness", "pain"],
    "Actinic Keratosis": ["dry or rough skin", "scaling", "worse after sun"],
    "Benign tumors": ["raised bumps", "new or changing spot"],
    "Candidiasis": ["itching", "burning", "redness", "rash in skin folds"],
    "DrugEruption": ["rash after a new medicine", "itching", "redness"],
    "Eczema": ["itching", "dry or rough skin", "redness", "oozing or crusting"],
    "Infestations Bites": ["itching", "bite marks", "raised bumps"],
    "Lichen": ["itching", "raised bumps", "purple spots"],
    "Lupus": ["worse after sun", "joint pain", "redness"],
    "Moles": ["raised bumps", "new or changing spot"],
    "Psoriasis": ["thick silvery patches", "scaling", "itching", "joint pain"],
    "Sun Sunlight Damage": ["worse after sun", "redness", "burning"],
    "Tinea": ["ring-shaped patch", "itching", "scaling"],
    "Vasculitis": ["purple spots", "pain", "joint pain"],
    "Vitiligo": ["white patches"],
}

# Fixed list on purpose: the LLM never chooses medicines
OTC = {
    "Acne": "Benzoyl peroxide 2.5% gel. It can dry the skin and bleach cloth.",
    "Tinea": "Clotrimazole 1% cream. Do not use steroid or combination creams.",
    "Candidiasis": "Clotrimazole 1% cream or powder, for skin folds only.",
    "Eczema": "Fragrance-free moisturiser. Ask a doctor before any steroid cream.",
    "Sun Sunlight Damage": "Plain moisturiser and broad-spectrum sunscreen.",
    "Infestations Bites": "Calamine lotion for simple insect bites (not for scabies).",
}

WARNING_SIGNS = ["fever", "spreading quickly", "severe pain or swelling",
                 "blisters in mouth or eyes", "breathing difficulty",
                 "bleeding or changing mole", "lasting more than 2 weeks"]


@st.cache_data(show_spinner="Transcribing...")
def transcribe(audio: bytes) -> str:
    return Groq().audio.transcriptions.create(
        file=("speech.wav", audio), model="whisper-large-v3-turbo").text


def extract(text: str) -> list:
    """Map free text (any language) to the fixed symptom list."""
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)
    reply = llm.invoke(
        "Return only a JSON array of the items from this list that the person says "
        "they HAVE (leave out denied ones).\nList: " + json.dumps(SYMPTOMS)
        + "\nPerson: " + text).content
    found = re.search(r"\[.*\]", reply, re.S)
    return [s for s in json.loads(found.group()) if s in SYMPTOMS] if found else []


def symptom_section(results, key):
    """results: list of (class, image probability) for ALL classes."""
    st.subheader("Your symptoms")
    st.caption("Text and audio are sent to Groq. Do not include your name.")
    typed = st.text_area("Type your symptoms", key=f"text_{key}")
    audio = st.audio_input("Or speak them", key=f"audio_{key}")

    spoken = ""
    if os.getenv("GROQ_API_KEY"):
        try:
            if audio:
                spoken = transcribe(audio.getvalue())
                st.info(f"Heard: {spoken}")
            if st.button("Find symptoms", key=f"find_{key}") and (typed or spoken):
                st.session_state[f"sym_{key}"] = extract(f"{typed} {spoken}")
        except Exception as e:
            st.error(f"Could not process symptoms: {e}")

    chosen = st.multiselect("Check and correct your symptoms", SYMPTOMS, key=f"sym_{key}")
    if not chosen:
        return

    matches = {c: set(chosen) & set(PROFILE.get(c, [])) for c, _ in results}
    scores = {c: p * (1 + 2 * len(matches[c]) / max(len(PROFILE.get(c, [])), 1))
              for c, p in results}
    total = sum(scores.values())
    ranked = sorted(results, key=lambda r: scores[r[0]], reverse=True)

    st.subheader("Photo and symptoms together")
    st.dataframe(pd.DataFrame(
        [(c, f"{p:.1%}", f"{scores[c] / total:.1%}") for c, p in ranked[:3]],
        columns=["Condition", "Photo only", "Combined score"]), hide_index=True)
    st.caption("The combined score is a simple rule-based estimate, not a tested probability.")

    st.subheader("Over-the-counter care")
    signs = st.multiselect("Warning signs you have", WARNING_SIGNS, key=f"warn_{key}")
    ok = st.checkbox(
        "I have no warning signs, I am 18+, not pregnant or breastfeeding, have no "
        "related allergy, and the area is not near eyes, genitals or broken skin.",
        key=f"ok_{key}")
    name = ranked[0][0]
    image_name, image_prob = results[0]

    if signs:
        st.error("Please see a doctor. Seek urgent care for breathing difficulty.")
    elif not ok:
        st.info("Confirm the statement above to see whether OTC care applies.")
    elif name not in OTC:
        st.warning(f"No OTC suggestion for {name}. Please see a dermatologist.")
    elif name != image_name or image_prob < 0.60 or len(matches[name]) < 2:
        st.warning("The photo and symptoms do not agree strongly enough. "
                   "Please ask a doctor or pharmacist.")
    else:
        st.success(f"If this is {name}: {OTC[name]}")
        st.caption("Follow the pack label and confirm with a pharmacist. Stop and see "
                   "a doctor if it gets worse or does not improve.")
