"""English and Hindi (हिन्दी) localization strings for DermaCare AI.

Kept free of heavy runtime imports so core helpers and tests stay fast.
Internal IDs (class IDs, SYMPTOMS, WARNING_SIGNS) remain canonical English strings;
only UI display text is translated here.
"""
from __future__ import annotations

LANGUAGES: dict[str, str] = {
    "en": "English",
    "hi": "हिन्दी (Hindi)",
}

# Canonical class ID -> localized display label.
# Hindi keeps the English medical term in parentheses so both patients and doctors recognize it.
CLASS_LABELS: dict[str, dict[str, str]] = {
    "en": {
        "Acne": "Acne",
        "Actinic_Keratosis": "Actinic Keratosis",
        "Benign_tumors": "Benign Tumors",
        "Candidiasis": "Candidiasis",
        "DrugEruption": "Drug Eruption",
        "Eczema": "Eczema",
        "Infestations_Bites": "Infestations & Bites",
        "Lichen": "Lichen",
        "Lupus": "Lupus",
        "Moles": "Moles",
        "Psoriasis": "Psoriasis",
        "Sun_Sunlight_Damage": "Sun / Sunlight Damage",
        "Tinea": "Tinea",
        "Unknown_Normal": "Unknown / Normal",
        "Vasculitis": "Vasculitis",
        "Vitiligo": "Vitiligo",
    },
    "hi": {
        "Acne": "मुंहासे (Acne)",
        "Actinic_Keratosis": "सूर्य-क्षति खुरदुरे धब्बे (Actinic Keratosis)",
        "Benign_tumors": "सौम्य गांठें (Benign Tumors)",
        "Candidiasis": "फंगल संक्रमण / कैंडिडिआसिस (Candidiasis)",
        "DrugEruption": "दवा से त्वचा प्रतिक्रिया (Drug Eruption)",
        "Eczema": "एक्ज़िमा (Eczema)",
        "Infestations_Bites": "कीड़े के काटने / संक्रमण (Infestations & Bites)",
        "Lichen": "लाइकेन (Lichen)",
        "Lupus": "ल्यूपस (Lupus)",
        "Moles": "तिल / मस्से (Moles)",
        "Psoriasis": "सोरायसिस (Psoriasis)",
        "Sun_Sunlight_Damage": "धूप से त्वचा क्षति (Sun Damage)",
        "Tinea": "दाद / टीनिया (Tinea)",
        "Unknown_Normal": "अज्ञात / सामान्य त्वचा (Unknown / Normal)",
        "Vasculitis": "वैस्कुलिटिस (Vasculitis)",
        "Vitiligo": "सफ़ेद दाग / विटिलिगो (Vitiligo)",
    },
}

# Canonical symptom string -> localized label.
SYMPTOM_LABELS: dict[str, dict[str, str]] = {
    "hi": {
        "itching": "खुजली",
        "burning": "जलन",
        "pain": "दर्द",
        "redness": "लालिमा",
        "dry or rough skin": "रूखी या खुरदुरी त्वचा",
        "scaling": "पपड़ी उतरना",
        "ring-shaped patch": "गोलाकार / छल्ले जैसा दाग",
        "pimples or blackheads": "मुंहासे या ब्लैकहेड्स",
        "oily skin": "तैलीय त्वचा",
        "blisters": "छाले / फफोले",
        "oozing or crusting": "पानी रिसना या पपड़ी जमना",
        "bite marks": "कीड़े के काटने के निशान",
        "raised bumps": "उभरे हुए दाने",
        "white patches": "सफ़ेद धब्बे",
        "thick silvery patches": "मोटी चांदी जैसी पपड़ी वाले धब्बे",
        "rash in skin folds": "त्वचा की तहों में चकत्ते",
        "rash after a new medicine": "नई दवा के बाद चकत्ते",
        "worse after sun": "धूप में जाने से बढ़ना",
        "new or changing spot": "नया या बदलता हुआ धब्बा/तिल",
        "purple spots": "बैंगनी धब्बे",
        "joint pain": "जोड़ों में दर्द",
    }
}

# Canonical warning sign string -> localized label.
WARNING_LABELS: dict[str, dict[str, str]] = {
    "hi": {
        "fever": "बुखार",
        "spreading quickly": "तेज़ी से फैलना",
        "severe pain or swelling": "तेज़ दर्द या सूजन",
        "blisters in mouth or eyes": "मुंह या आंखों में छाले",
        "breathing difficulty": "सांस लेने में तकलीफ",
        "bleeding or changing mole": "तिल से खून आना या बदलाव",
        "lasting more than 2 weeks": "2 हफ्ते से ज़्यादा समय से रहना",
    }
}

# Fixed, rule-based OTC guidance (the LLM never chooses medicines or doses).
OTC_TEXT: dict[str, dict[str, str]] = {
    "en": {
        "Acne": "Benzoyl peroxide 2.5% gel. It can dry the skin and bleach cloth.",
        "Tinea": "Clotrimazole 1% cream. Do not use steroid or combination creams.",
        "Candidiasis": "Clotrimazole 1% cream or powder, for skin folds only.",
        "Eczema": "Fragrance-free moisturiser. Ask a doctor before any steroid cream.",
        "Sun_Sunlight_Damage": "Plain moisturiser and broad-spectrum sunscreen.",
        "Infestations_Bites": "Calamine lotion for simple insect bites (not for scabies).",
    },
    "hi": {
        "Acne": "बेंज़ॉयल पेरोक्साइड 2.5% जेल। इससे त्वचा सूख सकती है और कपड़ों का रंग उड़ सकता है।",
        "Tinea": "क्लोट्रिमाज़ोल 1% क्रीम। स्टेरॉयड या कॉम्बिनेशन क्रीम का उपयोग न करें।",
        "Candidiasis": "क्लोट्रिमाज़ोल 1% क्रीम या पाउडर, केवल त्वचा की तहों के लिए।",
        "Eczema": "बिना खुशबू वाला मॉइस्चराइज़र। किसी भी स्टेरॉयड क्रीम से पहले डॉक्टर से पूछें।",
        "Sun_Sunlight_Damage": "सादा मॉइस्चराइज़र और ब्रॉड-स्पेक्ट्रम सनस्क्रीन।",
        "Infestations_Bites": "साधारण कीड़े के काटने पर कैलामाइन लोशन (स्कैबीज़ के लिए नहीं)।",
    },
}

CONDITION_NOTES_BY_LANG: dict[str, dict[str, tuple[str, str]]] = {
    "en": {
        "Moles": (
            "warning",
            "Check changing spots with the ABCDE rule (Asymmetry, Border, Color, "
            "Diameter, Evolving). Any new, changing, or bleeding mole should be checked "
            "in person by a dermatologist.",
        ),
        "Actinic_Keratosis": (
            "warning",
            "Rough, scaly sun-damaged spots can sometimes be precancerous. Avoid OTC "
            "removal products and book a dermatologist evaluation.",
        ),
        "Benign_tumors": (
            "info",
            "Many growths are harmless, but a visual AI tool cannot rule out more "
            "serious lesions. Have new, firm, growing, or bleeding bumps examined.",
        ),
        "Lupus": (
            "warning",
            "Sun-sensitive rashes paired with joint pain, fatigue, or fever need "
            "prompt evaluation by a doctor rather than home treatment.",
        ),
        "Vasculitis": (
            "error",
            "Purple spots (especially if painful, spreading, or paired with fever or "
            "joint pain) warrant prompt medical assessment.",
        ),
        "DrugEruption": (
            "warning",
            "If a rash started after a new medicine, contact your doctor or pharmacist "
            "right away. Seek urgent care for fever, blistering, or mouth/eye sores.",
        ),
        "Unknown_Normal": (
            "info",
            "A result of Unknown / Normal does not rule out a skin condition. If you "
            "have ongoing symptoms or a changing spot, consult a dermatologist.",
        ),
    },
    "hi": {
        "Moles": (
            "warning",
            "बदलते तिल की जांच ABCDE नियम (असमान आकार, किनारा, रंग, व्यास, बदलाव) से करें। "
            "किसी भी नए, बदलते या खून बहने वाले तिल को त्वचा विशेषज्ञ (डर्मेटोलॉजिस्ट) से ज़रूर दिखाएं।",
        ),
        "Actinic_Keratosis": (
            "warning",
            "धूप से क्षतिग्रस्त खुरदुरे व पपड़ीदार धब्बे कभी-कभी प्री-कैंसरस हो सकते हैं। "
            "घरेलू/OTC हटाने वाले उत्पादों से बचें और डर्मेटोलॉजिस्ट से जांच कराएं।",
        ),
        "Benign_tumors": (
            "info",
            "कई गांठें हानिरहित होती हैं, लेकिन AI टूल गंभीर समस्याओं से इंकार नहीं कर सकता। "
            "नई, सख्त, बढ़ती या खून बहने वाली गांठ की डॉक्टर से जांच कराएं।",
        ),
        "Lupus": (
            "warning",
            "धूप से बढ़ने वाले चकत्ते के साथ जोड़ों में दर्द, थकान या बुखार हो तो घरेलू इलाज "
            "के बजाय तुरंत डॉक्टर से सलाह लें।",
        ),
        "Vasculitis": (
            "error",
            "बैंगनी धब्बे (खासकर दर्द, तेज़ी से फैलना, बुखार या जोड़ों के दर्द के साथ) होने पर "
            "शीघ्र चिकित्सीय जांच आवश्यक है।",
        ),
        "DrugEruption": (
            "warning",
            "यदि किसी नई दवा के बाद चकत्ते हुए हैं, तो तुरंत अपने डॉक्टर या फार्मासिस्ट से संपर्क करें। "
            "बुखार, छाले या मुंह/आंखों में घाव होने पर तुरंत आपातकालीन देखभाल लें।",
        ),
        "Unknown_Normal": (
            "info",
            "‘अज्ञात / सामान्य’ परिणाम किसी त्वचा समस्या से पूरी तरह इंकार नहीं करता। "
            "यदि लक्षण बने रहते हैं या कोई धब्बा बदल रहा है, तो डर्मेटोलॉजिस्ट से मिलें।",
        ),
    },
}

QUICK_QUESTIONS_BY_LANG: dict[str, list[str]] = {
    "en": [
        "What does this result mean?",
        "What gentle care is safe while I wait to see a doctor?",
        "Which symptoms should make me seek urgent care?",
        "What questions should I ask my dermatologist?",
    ],
    "hi": [
        "इस परिणाम का क्या मतलब है?",
        "डॉक्टर से मिलने तक कौन सी हल्की देखभाल सुरक्षित है?",
        "किन लक्षणों पर तुरंत डॉक्टर को दिखाना चाहिए?",
        "डर्मेटोलॉजिस्ट से मुझे कौन से सवाल पूछने चाहिए?",
    ],
}

STRINGS: dict[str, dict[str, str]] = {
    "en": {
        "lang_label": "Language / भाषा",
        "sidebar_caption": "Educational skin photo & symptom helper",
        "sidebar_settings": "Display & Analysis",
        "top_k_label": "Predictions to show",
        "threshold_label": "Low-confidence warning below",
        "threshold_help": "Also controls the confidence gate for conservative OTC guidance.",
        "tta_label": "Flip averaging (TTA)",
        "tta_help": "Averages the prediction across the original and horizontally flipped photo.",
        "gradcam_label": "Show attention heatmap (Grad-CAM)",
        "gradcam_help": "Highlights image regions that influenced the top prediction.",
        "disclaimer": (
            "Educational prototype, not a medical device. It cannot diagnose any "
            "condition. Please consult a qualified dermatologist or doctor for any "
            "skin concern."
        ),
        "ai_ready": "AI Assistant ready · `{model}`",
        "ai_offline": "AI Assistant offline (add `GROQ_API_KEY` to enable explanations & voice input).",
        "loading_model": "Loading skin classifier model...",
        "missing_model": (
            "Missing model files. Place `skin.keras` and `classes.json` in the same "
            "folder as `dermacareapp.py`."
        ),
        "class_count_warn": (
            "Heads up: `skin.keras` has {model_n} output classes "
            "but `classes.json` lists {json_n}. Predictions may be misaligned."
        ),
        "subtitle": (
            "Upload a skin photo, add optional symptoms, and get plain-language "
            "educational guidance you can bring to a dermatologist."
        ),
        "tab_predict": "🔍 Check a Photo",
        "tab_perf": "📊 Model Performance",
        "tab_about": "ℹ️ About & Privacy",
        "tips_title": "📸 Tips for a clearer photo",
        "tip_light_title": "Good lighting",
        "tip_light_body": "Use bright, indirect daylight and avoid harsh flash glare.",
        "tip_focus_title": "Sharp focus",
        "tip_focus_body": "Hold steady about 10–15 cm away and center the skin area.",
        "tip_bg_title": "Plain background",
        "tip_bg_body": "Minimize clothing, hair, or ink marks around the spot.",
        "step1": "Step 1 of 3",
        "step1_title": "Add a skin photo",
        "src_label": "Image source",
        "src_upload": "Upload photo",
        "src_camera": "Use camera",
        "uploader_label": "Choose a clear photo of the skin area",
        "uploader_help": "Photos are processed in memory and are never sent to Groq.",
        "camera_label": "Take a photo of the skin area",
        "upload_prompt": "Upload or take a photo above to begin. Your photo stays local to this app session.",
        "photo_caption": "Uploaded photo ({w}×{h}px)",
        "gradcam_caption": "Grad-CAM focus for {label} (warmer = stronger influence)",
        "gradcam_spinner": "Generating attention heatmap...",
        "quality_title": "Photo quality check",
        "quality_ok": "Photo quality looks okay · brightness {brightness}, sharpness {sharpness}",
        "q_low_res": "Low resolution ({w}×{h}px). Try taking a closer, clearer photo.",
        "q_dark": "Photo looks quite dark. Move into bright, indirect natural light.",
        "q_bright": "Photo looks overexposed or washed out. Avoid direct flash glare.",
        "q_low_contrast": "Very low contrast detected. Ensure the skin area is clearly visible against lighting.",
        "q_blurry": "Photo may be blurry or out of focus. Hold steady and tap to focus before capturing.",
        "photo_estimate": "Photo estimate",
        "badge_high": "Higher confidence",
        "badge_mid": "Moderate confidence",
        "badge_low": "Low confidence",
        "metric_top_score": "Top model score",
        "metric_gap": "Gap to #2",
        "below_threshold_warn": (
            "Score is below your **{threshold:.0%}** warning threshold. "
            "Do not rely on this estimate — please check with a doctor."
        ),
        "uncertain_warn": (
            "The model is spread across multiple possibilities (or this image "
            "may look unusual compared to training photos). Treat with extra caution."
        ),
        "col_condition": "Condition",
        "col_probability": "Probability",
        "col_photo_only": "Photo only",
        "col_combined": "Combined estimate",
        "col_matched": "Matched symptoms",
        "prob_caption": (
            "These scores reflect pattern similarity to the training dataset, "
            "not a confirmed medical probability."
        ),
        "step2": "Step 2 of 3 · Optional",
        "step2_title": "Add your symptoms for context",
        "step2_privacy": (
            "Only text or audio you enter here is sent to Groq when you extract symptoms "
            "or record audio. Please avoid including your name or personal details."
        ),
        "symptom_text_label": "Describe what it feels like or when it started (any language)",
        "symptom_text_ph": "e.g., Itchy ring-shaped patch on my arm for 5 days...",
        "audio_label": "Or record your symptoms",
        "transcribing": "Transcribing audio...",
        "heard_prefix": "Heard:",
        "transcribe_err": "Could not transcribe audio: {err}",
        "extract_btn": "Extract symptoms from text/voice",
        "extract_spinner": "Matching your description to symptoms...",
        "extract_ok": "Matched {n} symptom(s): {items}",
        "extract_none": "No matching symptoms detected — you can select them below.",
        "extract_err": "Could not extract symptoms: {err}",
        "extract_offline": "Add `GROQ_API_KEY` to enable automatic text/voice symptom extraction.",
        "symptom_multi_label": "Review or select your symptoms directly",
        "combined_heading": "Photo + Symptom comparison (top 3)",
        "combined_caption": (
            "Combined ranking uses an IDF-weighted, smoothed heuristic to avoid "
            "over-boosting conditions with fewer listed symptoms. It is not a "
            "clinically validated probability."
        ),
        "step3": "Step 3 of 3",
        "step3_title": "Safe guidance & next steps",
        "warn_multi_label": "Do you have any of these warning signs?",
        "warn_selected_alert": (
            "Warning signs selected. Please arrange prompt medical evaluation "
            "(seek urgent care for breathing difficulty or blisters in the mouth/eyes)."
        ),
        "otc_expander": "Check if basic over-the-counter (OTC) care info applies",
        "otc_checkbox": (
            "I have no warning signs, I am 18+, not pregnant or breastfeeding, "
            "have no related allergy, and the area is not near eyes, genitals, "
            "or broken skin."
        ),
        "otc_pack_caption": (
            "Always follow the pack label and confirm with a pharmacist. "
            "Stop and see a doctor if symptoms worsen or do not improve."
        ),
        "otc_need_symptom": "Select at least one symptom in Step 2 so we can cross-check photo and symptoms.",
        "otc_empty": "Upload a photo and select symptoms to evaluate guidance.",
        "otc_urgent": (
            "You reported urgent warning signs. Please seek immediate medical care "
            "or visit an emergency department."
        ),
        "otc_warn_signs": (
            "You reported warning signs ({signs}). "
            "Please see a doctor rather than relying on over-the-counter care."
        ),
        "otc_confirm_prompt": "Confirm the safety checklist above to see whether general OTC care may apply.",
        "otc_not_listed": "No OTC suggestion is provided for {label}. Please see a dermatologist.",
        "otc_disagree": (
            "The photo and symptoms do not agree strongly enough (below the "
            "{threshold:.0%} confidence threshold or fewer than 2 matching symptoms). "
            "Please ask a doctor or pharmacist."
        ),
        "otc_ok": "If a clinician confirms this is {label}: {advice}",
        "ai_heading": "Ask the AI Educational Assistant",
        "ai_need_key": "Add `GROQ_API_KEY` in `.env` or Streamlit Secrets to unlock AI explanations.",
        "ai_question_label": "Your question",
        "ai_btn": "Explain with AI",
        "ai_spinner": "Generating plain-language explanation...",
        "ai_fail": "AI request failed: {err}",
        "ai_empty_reply": "No explanation returned.",
        "summary_heading": "Save a summary for your dermatologist",
        "summary_btn": "📄 Download visit summary (.txt)",
        "perf_title": "Model evaluation metrics",
        "perf_acc": "Test accuracy",
        "perf_f1": "Macro F1",
        "perf_loss": "Test loss",
        "perf_classes": "Classes",
        "perf_mismatch": (
            "Heads up: The currently loaded `skin.keras` uses **{loaded}** "
            "({hw}, saved `{saved}`), while `metrics.json` reflects **{metrics}**. "
            "Retrain with the fixed notebook split and update `skin.keras` + `metrics.json` "
            "together so these numbers stay in sync."
        ),
        "perf_chart_title": "Per-class F1 score (weakest first)",
        "perf_weak_note": "Conditions below 0.50 F1 (extra caution recommended): {items}",
        "perf_table_exp": "View full classification table",
        "perf_missing": "Add `metrics.json` to display model evaluation metrics.",
        "perf_plots_title": "Training & evaluation plots",
        "perf_plot_acc": "Training vs Validation Accuracy",
        "perf_plot_loss": "Training vs Validation Loss",
        "perf_plot_cm": "Test Set Confusion Matrix",
        "perf_limits": (
            "**Limitations:** Skin-condition datasets vary widely in lighting, camera quality, "
            "and skin-tone representation (e.g., Fitzpatrick skin types). Performance may be "
            "lower on darker or lighter skin tones, rare presentations, or out-of-distribution photos."
        ),
        "about_model_title": "Loaded model details",
        "about_model_body": (
            "- **Model name:** `{name}`\n"
            "- **Backbone:** `{backbone}`\n"
            "- **Input size:** `{h} × {w} × 3`\n"
            "- **File size:** `{size:.2f} MB`\n"
            "- **Saved:** `{saved}`\n"
            "- **Keras version (saved):** `{keras}`\n"
            "- **Classes ({count}):** {classes}"
        ),
        "about_privacy_title": "Privacy & data handling",
        "about_privacy_body": (
            "- **Your photo stays local** to the Streamlit server running the model. "
            "It is **never** sent to Groq or any LLM.\n"
            "- **Groq API** only receives symptom text/audio and classifier score summaries "
            "when you record audio, click **Extract symptoms**, or click **Explain with AI**.\n"
            "- **No accounts or database:** results and visit summaries exist only in your "
            "active browser session."
        ),
        "sum_title": "DermaCare AI — Educational Visit Summary",
        "sum_generated": "Generated: {ts}",
        "sum_note": "NOTE: {disclaimer}",
        "sum_photo": "Photo-Only Top Estimates:",
        "sum_symptoms": "Reported Symptoms:",
        "sum_combined": "Combined Photo + Symptom Ranking (heuristic estimate):",
        "sum_warnings": "Reported Warning Signs:",
        "sum_notes": "Personal Notes / Timeline:",
        "sum_ai": "AI Educational Explanation:",
        "sum_questions_hdr": "Questions you may want to ask a dermatologist:",
        "sum_q1": "  1. Could this be something other than the conditions listed above?",
        "sum_q2": "  2. What tests or close-up checks (such as dermoscopy) are recommended?",
        "sum_q3": "  3. What skin care or treatments are safe for my skin type and history?",
        "sum_q4": "  4. What changes should prompt an earlier follow-up?",
        "llm_lang_instruction": "Respond in clear, simple English.",
    },
    "hi": {
        "lang_label": "Language / भाषा",
        "sidebar_caption": "शैक्षणिक त्वचा फोटो और लक्षण सहायक",
        "sidebar_settings": "डिस्प्ले और विश्लेषण",
        "top_k_label": "कितने परिणाम दिखाएं",
        "threshold_label": "कम भरोसे की चेतावनी सीमा",
        "threshold_help": "यह साधारण OTC सलाह के लिए भरोसा सीमा भी तय करती है।",
        "tta_label": "फ्लिप औसत (TTA)",
        "tta_help": "असली और पलटी हुई फोटो दोनों के परिणामों का औसत निकालता है।",
        "gradcam_label": "ध्यान हीटमैप दिखाएं (Grad-CAM)",
        "gradcam_help": "फोटो के वे हिस्से हाइलाइट करता है जिन्होंने मुख्य परिणाम को प्रभावित किया।",
        "disclaimer": (
            "यह केवल शैक्षणिक प्रोटोटाइप है, कोई मेडिकल डिवाइस नहीं। यह किसी भी बीमारी की "
            "पुष्टि या निदान नहीं कर सकता। किसी भी त्वचा समस्या के लिए योग्य त्वचा विशेषज्ञ "
            "(डर्मेटोलॉजिस्ट) या डॉक्टर से परामर्श लें।"
        ),
        "ai_ready": "AI सहायक तैयार · `{model}`",
        "ai_offline": "AI सहायक ऑफ़लाइन (व्याख्या और आवाज़ इनपुट के लिए `GROQ_API_KEY` जोड़ें)।",
        "loading_model": "त्वचा मॉडल लोड हो रहा है...",
        "missing_model": (
            "मॉडल फ़ाइलें नहीं मिलीं। `skin.keras` और `classes.json` को `dermacareapp.py` "
            "वाले फ़ोल्डर में रखें।"
        ),
        "class_count_warn": (
            "ध्यान दें: `skin.keras` में {model_n} क्लास हैं लेकिन `classes.json` में "
            "{json_n} क्लास हैं। परिणाम असंगत हो सकते हैं।"
        ),
        "subtitle": (
            "त्वचा की फोटो अपलोड करें, अपने लक्षण जोड़ें, और डॉक्टर को दिखाने योग्य "
            "आसान भाषा में शैक्षणिक जानकारी पाएं।"
        ),
        "tab_predict": "🔍 फोटो जांचें",
        "tab_perf": "📊 मॉडल प्रदर्शन",
        "tab_about": "ℹ️ जानकारी और गोपनीयता",
        "tips_title": "📸 साफ़ फोटो लेने के सुझाव",
        "tip_light_title": "अच्छी रोशनी",
        "tip_light_body": "तेज़ फ्लैश से बचें और साफ़, हल्की प्राकृतिक रोशनी का उपयोग करें।",
        "tip_focus_title": "साफ़ फ़ोकस",
        "tip_focus_body": "कैमरा लगभग 10–15 सेमी दूर स्थिर रखें और त्वचा का हिस्सा बीच में रखें।",
        "tip_bg_title": "सादा बैकग्राउंड",
        "tip_bg_body": "दाग के आसपास कपड़े, बाल या निशान कम से कम दिखें।",
        "step1": "चरण 1 / 3",
        "step1_title": "त्वचा की फोटो जोड़ें",
        "src_label": "फोटो का स्रोत",
        "src_upload": "फोटो अपलोड करें",
        "src_camera": "कैमरे से खींचें",
        "uploader_label": "प्रभावित त्वचा की साफ़ फोटो चुनें",
        "uploader_help": "फोटो केवल इस ऐप में प्रोसेस होती है और Groq को कभी नहीं भेजी जाती।",
        "camera_label": "त्वचा की फोटो खींचें",
        "upload_prompt": "शुरू करने के लिए ऊपर फोटो अपलोड करें या खींचें। आपकी फोटो स्थानीय सेशन में ही रहती है।",
        "photo_caption": "अपलोड की गई फोटो ({w}×{h}px)",
        "gradcam_caption": "{label} के लिए Grad-CAM फ़ोकस (ज़्यादा गर्म रंग = ज़्यादा प्रभाव)",
        "gradcam_spinner": "ध्यान हीटमैप बन रहा है...",
        "quality_title": "फोटो गुणवत्ता जांच",
        "quality_ok": "फोटो गुणवत्ता ठीक लग रही है · चमक {brightness}, स्पष्टता {sharpness}",
        "q_low_res": "रिज़ॉल्यूशन कम है ({w}×{h}px)। कृपया थोड़ा पास से साफ़ फोटो लें।",
        "q_dark": "फोटो काफी अंधेरी लग रही है। अच्छी प्राकृतिक रोशनी में फोटो लें।",
        "q_bright": "फोटो बहुत ज़्यादा चमकदार है। सीधी फ्लैश लाइट से बचें।",
        "q_low_contrast": "कॉन्ट्रास्ट बहुत कम है। सुनिश्चित करें कि प्रभावित त्वचा साफ़ दिखाई दे।",
        "q_blurry": "फोटो धुंधली हो सकती है। हाथ स्थिर रखें और फ़ोकस करके फिर खींचें।",
        "photo_estimate": "फोटो आधारित अनुमान",
        "badge_high": "अधिक भरोसा",
        "badge_mid": "मध्यम भरोसा",
        "badge_low": "कम भरोसा",
        "metric_top_score": "शीर्ष मॉडल स्कोर",
        "metric_gap": "दूसरे से अंतर",
        "below_threshold_warn": (
            "स्कोर आपकी **{threshold:.0%}** चेतावनी सीमा से कम है। "
            "इस अनुमान पर भरोसा न करें — कृपया डॉक्टर से जांच कराएं।"
        ),
        "uncertain_warn": (
            "मॉडल कई संभावनाओं के बीच बंटा हुआ है (या यह फोटो प्रशिक्षण डेटा से अलग लग रही है)। "
            "कृपया अतिरिक्त सावधानी बरतें।"
        ),
        "col_condition": "संभावित स्थिति",
        "col_probability": "संभावना",
        "col_photo_only": "केवल फोटो",
        "col_combined": "मिला-जुला अनुमान",
        "col_matched": "मिले हुए लक्षण",
        "prob_caption": (
            "ये स्कोर प्रशिक्षण डेटा से समानता दर्शाते हैं, किसी पक्के मेडिकल निदान "
            "की संभावना नहीं।"
        ),
        "step2": "चरण 2 / 3 · वैकल्पिक",
        "step2_title": "बेहतर संदर्भ के लिए अपने लक्षण जोड़ें",
        "step2_privacy": (
            "लक्षण निकालने या आवाज़ रिकॉर्ड करने पर केवल वही टेक्स्ट/ऑडियो Groq को भेजा "
            "जाता है। कृपया अपना नाम या निजी जानकारी न डालें।"
        ),
        "symptom_text_label": "लक्षण और शुरुआत का समय लिखें (किसी भी भाषा में)",
        "symptom_text_ph": "जैसे: 5 दिन से हाथ पर खुजली वाला गोल दाग है...",
        "audio_label": "या बोलकर लक्षण बताएं",
        "transcribing": "ऑडियो लिखा जा रहा है...",
        "heard_prefix": "सुना गया:",
        "transcribe_err": "ऑडियो प्रोसेस नहीं हो सका: {err}",
        "extract_btn": "टेक्स्ट/आवाज़ से लक्षण निकालें",
        "extract_spinner": "आपके विवरण से लक्षण मिलाए जा रहे हैं...",
        "extract_ok": "{n} लक्षण मिले: {items}",
        "extract_none": "कोई मेल खाने वाला लक्षण नहीं मिला — आप नीचे से चुन सकते हैं।",
        "extract_err": "लक्षण निकाले नहीं जा सके: {err}",
        "extract_offline": "टेक्स्ट/आवाज़ से लक्षण निकालने के लिए `GROQ_API_KEY` जोड़ें।",
        "symptom_multi_label": "लक्षण जांचें या सीधे चुनें",
        "combined_heading": "फोटो + लक्षण तुलना (शीर्ष 3)",
        "combined_caption": (
            "यह मिला-जुला स्कोर एक संतुलित नियम-आधारित अनुमान है ताकि कम लक्षणों वाली "
            "स्थितियों को अनुचित बढ़त न मिले। यह चिकित्सकीय रूप से प्रमाणित संभावना नहीं है।"
        ),
        "step3": "चरण 3 / 3",
        "step3_title": "सुरक्षित मार्गदर्शन और अगले कदम",
        "warn_multi_label": "क्या इनमें से कोई चेतावनी संकेत है?",
        "warn_selected_alert": (
            "चेतावनी संकेत चुने गए हैं। कृपया शीघ्र डॉक्टर से दिखाएं "
            "(सांस लेने में तकलीफ या मुंह/आंखों में छाले हों तो तुरंत आपातकालीन देखभाल लें)।"
        ),
        "otc_expander": "देखें कि क्या साधारण ओवर-द-काउंटर (OTC) देखभाल जानकारी लागू होती है",
        "otc_checkbox": (
            "मुझे कोई चेतावनी संकेत नहीं है, मेरी उम्र 18+ है, मैं गर्भवती या स्तनपान कराने "
            "वाली नहीं हूं, मुझे कोई संबंधित एलर्जी नहीं है, और प्रभावित जगह आंखों, निजी अंगों "
            "या कटी/खुली त्वचा के पास नहीं है।"
        ),
        "otc_pack_caption": (
            "हमेशा पैक के निर्देश पढ़ें और फार्मासिस्ट से पुष्टि करें। "
            "स्थिति बिगड़ने या सुधार न होने पर डॉक्टर से मिलें।"
        ),
        "otc_need_symptom": "फोटो और लक्षण मिलाने के लिए चरण 2 में कम से कम एक लक्षण चुनें।",
        "otc_empty": "मार्गदर्शन देखने के लिए फोटो अपलोड करें और लक्षण चुनें।",
        "otc_urgent": (
            "आपने गंभीर चेतावनी संकेत चुने हैं। कृपया तुरंत चिकित्सीय सहायता लें "
            "या नज़दीकी आपातकालीन विभाग में जाएं।"
        ),
        "otc_warn_signs": (
            "आपने चेतावनी संकेत चुने हैं ({signs})। "
            "OTC देखभाल के बजाय कृपया डॉक्टर से मिलें।"
        ),
        "otc_confirm_prompt": "यह जानने के लिए कि साधारण OTC जानकारी लागू होती है या नहीं, ऊपर के सुरक्षा चेकबॉक्स की पुष्टि करें।",
        "otc_not_listed": "{label} के लिए कोई OTC सुझाव नहीं दिया गया है। कृपया डर्मेटोलॉजिस्ट से मिलें।",
        "otc_disagree": (
            "फोटो और लक्षण पर्याप्त रूप से मेल नहीं खाते ({threshold:.0%} भरोसा सीमा से कम "
            "या 2 से कम मेल खाते लक्षण)। कृपया डॉक्टर या फार्मासिस्ट से पूछें।"
        ),
        "otc_ok": "यदि डॉक्टर पुष्टि करें कि यह {label} है: {advice}",
        "ai_heading": "AI शैक्षणिक सहायक से पूछें",
        "ai_need_key": "AI व्याख्या शुरू करने के लिए `.env` या Streamlit Secrets में `GROQ_API_KEY` जोड़ें।",
        "ai_question_label": "आपका सवाल",
        "ai_btn": "AI से आसान भाषा में समझें",
        "ai_spinner": "आसान भाषा में व्याख्या बन रही है...",
        "ai_fail": "AI अनुरोध विफल रहा: {err}",
        "ai_empty_reply": "कोई व्याख्या प्राप्त नहीं हुई।",
        "summary_heading": "डॉक्टर के लिए सारांश सेव करें",
        "summary_btn": "📄 विज़िट सारांश डाउनलोड करें (.txt)",
        "perf_title": "मॉडल मूल्यांकन आंकड़े",
        "perf_acc": "टेस्ट सटीकता",
        "perf_f1": "मैक्रो F1",
        "perf_loss": "टेस्ट लॉस",
        "perf_classes": "कुल क्लास",
        "perf_mismatch": (
            "ध्यान दें: वर्तमान में लोड किया गया `skin.keras` **{loaded}** "
            "({hw}, सेव तिथि `{saved}`) है, जबकि `metrics.json` **{metrics}** से जुड़ा है। "
            "सही आंकड़ों के लिए संशोधित नोटबुक से रीट्रेन करके दोनों साथ अपडेट करें।"
        ),
        "perf_chart_title": "प्रति-क्लास F1 स्कोर (सबसे कम पहले)",
        "perf_weak_note": "0.50 F1 से नीचे वाली स्थितियां (अतिरिक्त सावधानी बरतें): {items}",
        "perf_table_exp": "पूरी क्लासिफिकेशन तालिका देखें",
        "perf_missing": "मॉडल मूल्यांकन आंकड़े देखने के लिए `metrics.json` जोड़ें।",
        "perf_plots_title": "प्रशिक्षण और मूल्यांकन ग्राफ़",
        "perf_plot_acc": "प्रशिक्षण बनाम सत्यापन सटीकता",
        "perf_plot_loss": "प्रशिक्षण बनाम सत्यापन लॉस",
        "perf_plot_cm": "टेस्ट सेट कन्फ्यूज़न मैट्रिक्स",
        "perf_limits": (
            "**सीमाएं:** त्वचा रोग डेटासेट में रोशनी, कैमरा गुणवत्ता और त्वचा की रंगत "
            "(जैसे Fitzpatrick स्किन टाइप) का संतुलन अलग-अलग हो सकता है। दुर्लभ लक्षणों या "
            "अलग तरह की फोटो में सटीकता कम हो सकती है।"
        ),
        "about_model_title": "लोड किए गए मॉडल का विवरण",
        "about_model_body": (
            "- **मॉडल नाम:** `{name}`\n"
            "- **बैकबोन:** `{backbone}`\n"
            "- **इनपुट आकार:** `{h} × {w} × 3`\n"
            "- **फ़ाइल आकार:** `{size:.2f} MB`\n"
            "- **सेव तिथि:** `{saved}`\n"
            "- **Keras संस्करण (सेव):** `{keras}`\n"
            "- **क्लास ({count}):** {classes}"
        ),
        "about_privacy_title": "गोपनीयता और डेटा उपयोग",
        "about_privacy_body": (
            "- **आपकी फोटो स्थानीय रहती है** और मॉडल चलाने वाले सर्वर पर ही प्रोसेस होती है। "
            "यह Groq या किसी अन्य LLM को **कभी नहीं** भेजी जाती।\n"
            "- **Groq API** को केवल तभी टेक्स्ट/ऑडियो और स्कोर सारांश भेजा जाता है जब आप "
            "ऑडियो रिकॉर्ड करते हैं, **लक्षण निकालें** दबाते हैं, या **AI से समझें** चुनते हैं।\n"
            "- **कोई खाता या डेटाबेस नहीं:** परिणाम केवल आपके चालू ब्राउज़र सेशन में रहते हैं।"
        ),
        "sum_title": "DermaCare AI — शैक्षणिक डॉक्टर विज़िट सारांश",
        "sum_generated": "तैयार समय: {ts}",
        "sum_note": "सूचना: {disclaimer}",
        "sum_photo": "केवल फोटो के शीर्ष अनुमान:",
        "sum_symptoms": "बताए गए लक्षण:",
        "sum_combined": "फोटो + लक्षण संयुक्त रैंकिंग (अनुमान):",
        "sum_warnings": "चुने गए चेतावनी संकेत:",
        "sum_notes": "निजी नोट्स / समय:",
        "sum_ai": "AI शैक्षणिक व्याख्या:",
        "sum_questions_hdr": "डर्मेटोलॉजिस्ट से पूछने योग्य सवाल:",
        "sum_q1": "  1. क्या यह ऊपर बताई गई स्थितियों के अलावा कुछ और हो सकता है?",
        "sum_q2": "  2. क्या डर्मोस्कोपी या किसी अन्य जांच की ज़रूरत है?",
        "sum_q3": "  3. मेरी त्वचा और इतिहास के हिसाब से कौन सी देखभाल या दवा सुरक्षित है?",
        "sum_q4": "  4. किन बदलावों पर मुझे जल्दी दोबारा दिखाना चाहिए?",
        "llm_lang_instruction": (
            "Respond entirely in simple, natural, reassuring Hindi using Devanagari script. "
            "Keep common English medical condition names in parentheses on first mention "
            "so they are easy to recognize."
        ),
    },
}


def normalize_lang(lang: str | None) -> str:
    return "hi" if lang == "hi" else "en"


def t(lang: str, key: str, **kwargs) -> str:
    """Look up a localized UI string with English fallback."""
    code = normalize_lang(lang)
    template = STRINGS.get(code, {}).get(key) or STRINGS["en"].get(key, key)
    return template.format(**kwargs) if kwargs else template


def class_label(class_id: str, lang: str = "en") -> str:
    code = normalize_lang(lang)
    labels = CLASS_LABELS.get(code, {})
    if class_id in labels:
        return labels[class_id]
    en_labels = CLASS_LABELS["en"]
    if class_id in en_labels:
        return en_labels[class_id]
    return class_id.replace("_", " ").strip()


def symptom_label(symptom: str, lang: str = "en") -> str:
    code = normalize_lang(lang)
    return SYMPTOM_LABELS.get(code, {}).get(symptom, symptom)


def warning_label(sign: str, lang: str = "en") -> str:
    code = normalize_lang(lang)
    return WARNING_LABELS.get(code, {}).get(sign, sign)


def otc_message(class_id: str, lang: str = "en") -> str | None:
    code = normalize_lang(lang)
    return OTC_TEXT.get(code, {}).get(class_id) or OTC_TEXT["en"].get(class_id)


def condition_note(class_id: str, lang: str = "en") -> tuple[str, str] | None:
    code = normalize_lang(lang)
    return (
        CONDITION_NOTES_BY_LANG.get(code, {}).get(class_id)
        or CONDITION_NOTES_BY_LANG["en"].get(class_id)
    )


def quick_questions(lang: str = "en") -> list[str]:
    code = normalize_lang(lang)
    return list(QUICK_QUESTIONS_BY_LANG.get(code, QUICK_QUESTIONS_BY_LANG["en"]))
