"""DermaCare AI: Streamlit app (EfficientNetB3 classifier + Groq LLM).

Educational prototype, not a medical device.
"""
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st
import tensorflow as tf
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from PIL import Image, ImageOps

BASE = Path(__file__).resolve().parent
load_dotenv(BASE / ".env")

PROMPT = ChatPromptTemplate.from_messages([
    ("system",
     "You are a skin health information assistant. You give general, "
     "educational information about skin conditions based on the results of "
     "an image classifier. The classifier is often wrong and you cannot see "
     "the photo, so treat its results as possibilities, not a diagnosis. "
     "Never confirm a diagnosis and never suggest medicines or doses. "
     "Use simple language. First answer the user's question, then briefly "
     "give: what the top condition generally is, general gentle skin care, "
     "warning signs that need urgent care, and advice to see a "
     "dermatologist. If the top result is Unknown Normal, say this does not "
     "rule out a problem. If the question is not about skin health, politely "
     "say you can only help with skin-related topics."),
    ("human", "Classifier results:\n{results}\n\nQuestion: {question}"),
]),
DISCLAIMER = ("Educational prototype, not a medical device. It cannot diagnose. "
              "Please see a dermatologist for any skin concern.")

st.set_page_config(page_title="DermaCare AI", page_icon="🩺", layout="wide")


@st.cache_resource(show_spinner="Loading model...")
def load_model():
    model = tf.keras.models.load_model(BASE / "skin.keras")
    classes = json.loads((BASE / "classes.json").read_text())
    return model, [c.replace("_", " ") for c in classes]


def predict(model, classes, image, top_k):
    x = np.asarray(image, dtype="float32")        # 0-255; the model rescales itself
    x = tf.image.resize(x, model.input_shape[1:3])
    probs = model.predict(tf.expand_dims(x, 0), verbose=0)[0]
    return [(classes[i], float(probs[i])) for i in np.argsort(probs)[::-1][:top_k]]


def explain(results, question):
    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.2)
    lines = "\n".join(f"- {name}: {p:.1%}" for name, p in results)
    return (PROMPT | llm).invoke({"results": lines, "question": question}).content


with st.sidebar:
    st.title("🩺 DermaCare AI")
    top_k = st.slider("Predictions to show", 1, 5, 3)
    threshold = st.slider("Low-confidence warning below", 0.0, 1.0, 0.60, 0.05)
    st.warning(DISCLAIMER)

if not (BASE / "skin.keras").exists() or not (BASE / "classes.json").exists():
    st.error("Put skin.keras and classes.json in the same folder as app.py.")
    st.stop()
model, classes = load_model()

tab_predict, tab_perf, tab_about = st.tabs(["Predict", "Model performance", "About"])

with tab_predict:
    source = st.radio("Image source", ["Upload", "Camera"], horizontal=True)
    if source == "Upload":
        file = st.file_uploader("Skin photo", type=["jpg", "jpeg", "png", "webp"])
    else:
        file = st.camera_input("Take a photo")

    if file:
        image = ImageOps.exif_transpose(Image.open(file)).convert("RGB")
        left, right = st.columns(2)
        left.image(image, width="stretch")
        with right:
            results = predict(model, classes, image, top_k)
            name, prob = results[0]
            st.subheader(name)
            st.metric("Confidence", f"{prob:.1%}")
            if prob < threshold:
                st.warning("Low confidence. Do not rely on this result.")
            table = pd.DataFrame(results, columns=["Condition", "Probability"])
            st.bar_chart(table.set_index("Condition"), horizontal=True)

            question = st.text_input("Ask about this result", "What does this result mean?")
            if st.button("Explain with AI"):
                if not os.getenv("GROQ_API_KEY"):
                    st.error("Add GROQ_API_KEY in Settings > Secrets.")
                else:
                    try:
                        with st.spinner("Asking the LLM..."):
                            st.markdown(explain(results, question))
                    except Exception as e:
                        st.error(f"LLM request failed: {e}")

with tab_perf:
    path = BASE / "metrics.json"
    if path.exists():
        m = json.loads(path.read_text())
        a, b, c = st.columns(3)
        a.metric("Test accuracy", f"{m['test_accuracy']:.2%}")
        b.metric("Macro F1", f"{m['macro_f1']:.3f}")
        c.metric("Test loss", f"{m['test_loss']:.3f}")
        st.dataframe(pd.DataFrame(m["classes"]).T)
    else:
        st.info("Add metrics.json to show the results.")
    for img in ["accuracy.png", "loss.png", "confusion_matrix.png"]:
        if (BASE / img).exists():
            st.image(str(BASE / img), width="stretch")

with tab_about:
    st.markdown(
        "**Model:** EfficientNetB3 (ImageNet) with transfer learning, 300×300 input, "
        "class weights and augmentation. Stage 1 trains the new head; stage 2 "
        "fine-tunes the last 40 layers.\n\n**Classes:** " + ", ".join(classes))
    st.error(DISCLAIMER)
