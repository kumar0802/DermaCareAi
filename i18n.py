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
    return lang if lang in LANGUAGES else "en"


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


# Bengali, Marathi and Tamil: untranslated keys fall back to English
LANGUAGES.update({'en': 'English', 'hi': 'हिन्दी', 'bn': 'বাংলা', 'mr': 'मराठी', 'ta': 'தமிழ்'})
STRINGS["en"]["landing_start_btn"] = 'Start Skin Check'
STRINGS["hi"]["landing_start_btn"] = 'त्वचा जाँच शुरू करें'
STRINGS["bn"] = {'about_model_body': '- **মডেলের নাম:** {name}\n'
                     '- **ব্যাকবোন:** {backbone}\n'
                     '- **ইনপুট আকার:** {h}×{w}\n'
                     '- **আকার:** {size:.1f} MB\n'
                     '- **সংরক্ষিত:** {saved}\n'
                     '- **Keras সংস্করণ:** {keras}\n'
                     '- **শ্রেণি ({count}):** {classes}',
 'about_model_title': 'মডেল তথ্য',
 'about_privacy_body': '- ছবি আপনার সেশনে বিশ্লেষণের জন্য ব্যবহৃত হয়।\n'
                       '- কনফিগার থাকলে নোট, অডিও ও প্রশ্ন Groq API-তে পাঠানো হয়।\n'
                       '- ব্যক্তিগত পরিচয়পত্র বা সংবেদনশীল তথ্য আপলোড করবেন না।',
 'about_privacy_title': 'গোপনীয়তা ও সীমাবদ্ধতা',
 'ai_btn': 'ব্যাখ্যা তৈরি করুন',
 'ai_empty_reply': 'এই মুহূর্তে উত্তর তৈরি করা যায়নি। অনুগ্রহ করে আবার চেষ্টা করুন।',
 'ai_fail': 'ব্যাখ্যা ব্যর্থ: {err}',
 'ai_heading': 'সহজ ভাষায় AI ব্যাখ্যা',
 'ai_need_key': 'ব্যাখ্যার জন্য GROQ_API_KEY যুক্ত করুন।',
 'ai_offline': 'AI নির্দেশিকা অফলাইন (GROQ_API_KEY দিন)',
 'ai_question_label': 'ব্যাখ্যার জন্য আপনার প্রশ্ন',
 'ai_ready': 'AI নির্দেশিকা প্রস্তুত ({model})',
 'ai_spinner': 'সহজ ব্যাখ্যা লেখা হচ্ছে...',
 'audio_label': 'অথবা ছোট ভয়েস নোট রেকর্ড করুন',
 'badge_high': 'উচ্চ মিল',
 'badge_low': 'কম মিল',
 'badge_mid': 'মাঝারি মিল',
 'below_threshold_warn': 'শীর্ষ সম্ভাবনা {threshold:.0%}-এর কম; অনিশ্চিত ধরুন।',
 'camera_label': 'ছবি তুলুন',
 'class_count_warn': 'মডেলে {model_n}টি শ্রেণি আছে, কিন্তু classes.json-এ {json_n}টি।',
 'col_combined': 'সমন্বিত',
 'col_condition': 'অবস্থা',
 'col_matched': 'মিলে যাওয়া লক্ষণ',
 'col_photo_only': 'শুধু ছবি',
 'col_probability': 'সম্ভাবনা',
 'combined_caption': 'শুধু বোঝার জন্য; চিকিৎসকের বিকল্প নয়।',
 'combined_heading': 'লক্ষণ-সমন্বিত তালিকা (অনুমানিক)',
 'disclaimer': 'এটি একটি শিক্ষামূলক প্রোটোটাইপ — কোনো চিকিৎসা যন্ত্র নয় এবং ত্বক বিশেষজ্ঞের '
               'পরামর্শের বিকল্প নয়।',
 'extract_btn': 'লেখা/কণ্ঠ থেকে লক্ষণ শনাক্ত করুন',
 'extract_err': 'লক্ষণ শনাক্তকরণ ব্যর্থ: {err}',
 'extract_none': 'নোট থেকে কোনো লক্ষণ মেলেনি।',
 'extract_offline': 'ভয়েস ও স্বয়ংক্রিয় শনাক্তকরণের জন্য GROQ_API_KEY দিন।',
 'extract_ok': '{n}টি লক্ষণ মিলেছে: {items}',
 'extract_spinner': 'লক্ষণ শনাক্ত করা হচ্ছে...',
 'gradcam_caption': 'Grad-CAM ফোকাস: {label}',
 'gradcam_help': 'শীর্ষ পূর্বাভাসে সবচেয়ে বেশি প্রভাব ফেলা অংশ দেখায়।',
 'gradcam_label': 'Grad-CAM হিটম্যাপ দেখান',
 'gradcam_spinner': 'Grad-CAM হিটম্যাপ তৈরি হচ্ছে...',
 'heard_prefix': 'শোনা গেছে:',
 'landing_start_btn': 'ত্বক পরীক্ষা শুরু করুন',
 'lang_label': 'ভাষা',
 'llm_lang_instruction': 'Respond in clear, simple, reassuring Bengali (বাংলা) using everyday '
                         'words that a non-medical reader can easily understand. Keep medical '
                         'terms simple and easy to skim with bullet points.',
 'metric_gap': '#২ এর সাথে ব্যবধান',
 'metric_top_score': 'শীর্ষ স্কোর',
 'missing_model': 'মডেল বা classes.json ফাইল পাওয়া যায়নি।',
 'otc_checkbox': 'আমি বুঝি যে এই প্রোটোটাইপ ওষুধের পরামর্শ দিতে পারে না।',
 'otc_expander': 'সাধারণ নির্দেশিকা যাচাই (ঐচ্ছিক)',
 'otc_need_symptom': 'সাধারণ নির্দেশিকা দেখতে অন্তত একটি লক্ষণ নির্বাচন করুন।',
 'otc_pack_caption': 'কেবল সাধারণ যত্নের তথ্য; চিকিৎসক বা ফার্মাসিস্টের সাথে যাচাই করুন।',
 'perf_acc': 'টেস্ট নির্ভুলতা',
 'perf_chart_title': 'শ্রেণিভিত্তিক F1 স্কোর',
 'perf_classes': 'শ্রেণি',
 'perf_f1': 'ম্যাক্রো F1',
 'perf_limits': 'মেট্রিক্স অফলাইন টেস্ট ডেটার ওপর ভিত্তি করে তৈরি।',
 'perf_loss': 'টেস্ট লস',
 'perf_mismatch': 'লোড হওয়া ব্যাকবোন ({loaded}, {hw}, {saved}) মেট্রিক্স ({metrics}) থেকে আলাদা।',
 'perf_missing': 'metrics.json পাওয়া যায়নি।',
 'perf_plot_acc': 'প্রশিক্ষণ ও ভ্যালিডেশন নির্ভুলতা',
 'perf_plot_cm': 'কনফিউশন ম্যাট্রিক্স',
 'perf_plot_loss': 'প্রশিক্ষণ ও ভ্যালিডেশন লস',
 'perf_plots_title': 'সংরক্ষিত গ্রাফ',
 'perf_table_exp': 'সম্পূর্ণ মেট্রিক্স তালিকা',
 'perf_title': 'মূল্যায়ন মেট্রিক্স',
 'perf_weak_note': 'কম F1 (< 0.50) শ্রেণিগুলো সতর্কভাবে দেখুন: {items}',
 'photo_caption': 'আপলোড করা ছবি ({w}×{h} px)',
 'photo_estimate': 'শুধু ছবির ভিত্তিতে অনুমান',
 'prob_caption': 'এগুলো কেবল মডেলের অনুমান, রোগনির্ণয় নয়।',
 'quality_ok': 'ছবি ঠিক আছে (উজ্জ্বলতা: {brightness:.0f}, তীক্ষ্ণতা: {sharpness:.0f})',
 'quality_title': 'ছবির মান যাচাই',
 'sidebar_caption': 'বহুভাষিক শিক্ষামূলক প্রোটোটাইপ',
 'sidebar_settings': 'অনুমান সেটিংস',
 'src_camera': 'ক্যামেরা ব্যবহার',
 'src_label': 'ছবির উৎস',
 'src_upload': 'ফাইল আপলোড',
 'step1': 'ধাপ ১',
 'step1_title': 'একটি স্পষ্ট ছবি আপলোড বা তুলুন',
 'step2': 'ধাপ ২',
 'step2_privacy': 'লেখা নোট, ভয়েস রেকর্ড ও লক্ষণ শনাক্তকরণ Groq-এ পাঠানো হতে পারে।',
 'step2_title': 'আপনার লক্ষণগুলো যোগ করুন (ঐচ্ছিক)',
 'step3': 'ধাপ ৩',
 'step3_title': 'নিরাপদ নির্দেশিকা ও সারাংশ',
 'subtitle': 'শিক্ষামূলক ত্বকের ছবির বিশ্লেষণ, লক্ষণ তথ্য ও সহজ নির্দেশিকা',
 'summary_btn': 'সারাংশ ডাউনলোড করুন (.txt)',
 'summary_heading': 'চিকিৎসকের জন্য সারাংশ',
 'symptom_multi_label': 'নির্বাচিত লক্ষণ',
 'symptom_text_label': 'কী অনুভব করছেন বা কতদিন ধরে আছে তা লিখুন',
 'symptom_text_ph': 'যেমন, ২ সপ্তাহ ধরে গোল চুলকানি দাগ...',
 'tab_about': 'পরিচিতি ও গোপনীয়তা',
 'tab_perf': 'মডেলের পারফরম্যান্স',
 'tab_predict': 'পরীক্ষা করুন',
 'threshold_help': 'এর নিচের স্কোর কম নিশ্চিত হিসেবে চিহ্নিত হয়।',
 'threshold_label': 'আস্থার সীমা (Threshold)',
 'tip_bg_body': 'ত্বকের অংশটি মাঝে রাখুন।',
 'tip_bg_title': 'পরিষ্কার ফ্রেম',
 'tip_focus_body': 'প্রায় ১৫–২০ সেমি দূর থেকে স্থির ছবি তুলুন।',
 'tip_focus_title': 'তীক্ষ্ণ ফোকাস',
 'tip_light_body': 'দিনের আলোয় ছবি তুলুন; কড়া ফ্ল্যাশ এড়িয়ে চলুন।',
 'tip_light_title': 'ভালো আলো',
 'tips_title': 'স্পষ্ট ছবির জন্য টিপস',
 'top_k_label': 'দেখানোর মতো শীর্ষ অবস্থা',
 'transcribe_err': 'অডিও রূপান্তর করা যায়নি: {err}',
 'transcribing': 'অডিও লেখায় রূপান্তর হচ্ছে...',
 'tta_help': 'মূল ও উল্টানো ছবির পূর্বাভাসের গড় নেয়।',
 'tta_label': 'টেস্ট-টাইম অগমেন্টেশন (ফ্লিপ TTA)',
 'uncertain_warn': 'শীর্ষ শ্রেণিগুলোর স্কোর কাছাকাছি; বিশেষজ্ঞ দেখান।',
 'upload_prompt': 'শুরু করতে ছবি আপলোড করুন বা ক্যামেরা ব্যবহার করুন।',
 'uploader_help': 'JPG, JPEG, PNG ও WEBP সমর্থিত।',
 'uploader_label': 'ছবি নির্বাচন করুন',
 'warn_multi_label': 'কোনো সতর্কতা সংকেত আছে কি?',
 'warn_selected_alert': 'সতর্কতা সংকেত নির্বাচিত হয়েছে। দ্রুত চিকিৎসকের পরামর্শ নিন।'}
SYMPTOM_LABELS["bn"] = {'itching': 'চুলকানি', 'ring_shaped_rash': 'গোলাকার দাগ', 'scaling': 'খোসা ওঠা', 'redness': 'লালচে ভাব', 'oozing_crusting': 'রস পড়া / জমাট', 'pain_tenderness': 'ব্যথা / সংবেদনশীলতা', 'sweat_aggravated': 'ঘাম/গরমে বাড়ে'}
WARNING_LABELS["bn"] = {'rapid_spread': 'দ্রুত ছড়িয়ে পড়া', 'fever': 'জ্বর বা কাঁপুনি', 'pus_drainage': 'পুঁজ বা দুর্গন্ধ', 'severe_pain': 'তীব্র ব্যথা', 'eye_or_genital': 'চোখ, মুখ বা যৌনাঙ্গের কাছে'}
QUICK_QUESTIONS_BY_LANG["bn"] = ['এই সম্ভাব্য অবস্থাগুলোর সাধারণ অর্থ কী?', 'চিকিৎসক দেখানোর আগে সাধারণ যত্ন কী হতে পারে?', 'কোন লক্ষণগুলোতে আজই চিকিৎসক দেখানো উচিত?', 'চর্মরোগ বিশেষজ্ঞকে কী প্রশ্ন করা উচিত?']
STRINGS["mr"] = {'about_model_body': '- **मॉडेल नाव:** {name}\n'
                     '- **बॅकबोन:** {backbone}\n'
                     '- **इनपुट आकार:** {h}×{w}\n'
                     '- **आकार:** {size:.1f} MB\n'
                     '- **जतन केले:** {saved}\n'
                     '- **Keras आवृत्ती:** {keras}\n'
                     '- **वर्ग ({count}):** {classes}',
 'about_model_title': 'मॉडेल माहिती',
 'about_privacy_body': '- फोटो तुमच्या सत्रात विश्लेषणासाठी वापरला जातो.\n'
                       '- कॉन्फिगर असल्यास नोंदी, ऑडिओ आणि प्रश्न Groq API कडे पाठवले जातात.\n'
                       '- ओळखपत्रे किंवा संवेदनशील माहिती अपलोड करू नका.',
 'about_privacy_title': 'गोपनीयता आणि मर्यादा',
 'ai_btn': 'स्पष्टीकरण तयार करा',
 'ai_empty_reply': 'सध्या उत्तर तयार करता आले नाही. कृपया पुन्हा प्रयत्न करा.',
 'ai_fail': 'स्पष्टीकरण अयशस्वी: {err}',
 'ai_heading': 'सोप्या भाषेत AI स्पष्टीकरण',
 'ai_need_key': 'स्पष्टीकरणासाठी GROQ_API_KEY जोडा.',
 'ai_offline': 'AI मार्गदर्शन ऑफलाइन (GROQ_API_KEY सेट करा)',
 'ai_question_label': 'स्पष्टीकरणासाठी तुमचा प्रश्न',
 'ai_ready': 'AI मार्गदर्शन तयार ({model})',
 'ai_spinner': 'सोपे स्पष्टीकरण लिहिले जात आहे...',
 'audio_label': 'किंवा लहान व्हॉइस नोट रेकॉर्ड करा',
 'badge_high': 'उच्च जुळणी',
 'badge_low': 'कमी जुळणी',
 'badge_mid': 'मध्यम जुळणी',
 'below_threshold_warn': 'सर्वोच्च शक्यता {threshold:.0%} पेक्षा कमी आहे; अनिश्चित समजा.',
 'camera_label': 'फोटो काढा',
 'class_count_warn': 'मॉडेलमध्ये {model_n} वर्ग आहेत, पण classes.json मध्ये {json_n} आहेत.',
 'col_combined': 'एकत्रित',
 'col_condition': 'स्थिती',
 'col_matched': 'जुळलेली लक्षणे',
 'col_photo_only': 'केवळ फोटो',
 'col_probability': 'शक्यता',
 'combined_caption': 'केवळ माहितीसाठी; वैद्यकीय सल्ल्याचा पर्याय नाही.',
 'combined_heading': 'लक्षण-समायोजित क्रम (अंदाजित)',
 'disclaimer': 'हा एक शैक्षणिक प्रोटोटाइप आहे — वैद्यकीय उपकरण नाही आणि त्वचारोग तज्ज्ञांच्या '
               'सल्ल्याचा पर्याय नाही.',
 'extract_btn': 'मजकूर/आवाजावरून लक्षणे शोधा',
 'extract_err': 'लक्षण शोध अयशस्वी: {err}',
 'extract_none': 'नोंदीत कोणतेही जुळणारे लक्षण आढळले नाही.',
 'extract_offline': 'व्हॉइस आणि स्वयं-ओळखीसाठी GROQ_API_KEY सेट करा.',
 'extract_ok': '{n} लक्षणे आढळली: {items}',
 'extract_spinner': 'लक्षणे शोधली जात आहेत...',
 'gradcam_caption': 'Grad-CAM फोकस: {label}',
 'gradcam_help': 'प्रमुख अंदाजावर सर्वाधिक परिणाम करणारे भाग दाखवते.',
 'gradcam_label': 'Grad-CAM हीटमॅप दाखवा',
 'gradcam_spinner': 'Grad-CAM हीटमॅप तयार होत आहे...',
 'heard_prefix': 'ऐकले:',
 'landing_start_btn': 'त्वचा तपासणी सुरू करा',
 'lang_label': 'भाषा',
 'llm_lang_instruction': 'Respond in clear, simple, reassuring Marathi (मराठी) using everyday '
                         'words that a non-medical reader can easily understand. Keep medical '
                         'terms simple and easy to skim with bullet points.',
 'metric_gap': '#२ पेक्षा फरक',
 'metric_top_score': 'सर्वोच्च स्कोअर',
 'missing_model': 'मॉडेल किंवा classes.json फाइल सापडली नाही.',
 'otc_checkbox': 'हा प्रोटोटाइप औषधांचा सल्ला देऊ शकत नाही याची मला जाणीव आहे.',
 'otc_expander': 'सर्वसाधारण मार्गदर्शन तपासणी (ऐच्छिक)',
 'otc_need_symptom': 'सामान्य मार्गदर्शन पाहण्यासाठी किमान एक लक्षण निवडा.',
 'otc_pack_caption': 'केवळ सामान्य काळजी माहिती; डॉक्टर किंवा फार्मासिस्टशी खात्री करा.',
 'perf_acc': 'चाचणी अचूकता',
 'perf_chart_title': 'वर्गानुसार F1 स्कोअर',
 'perf_classes': 'वर्ग',
 'perf_f1': 'मॅक्रो F1',
 'perf_limits': 'मेट्रिक्स ऑफलाइन चाचणी डेटावर आधारित आहेत.',
 'perf_loss': 'चाचणी लॉस',
 'perf_mismatch': 'लोड केलेला बॅकबोन ({loaded}, {hw}, {saved}) मेट्रिक्स ({metrics}) पेक्षा वेगळा '
                  'आहे.',
 'perf_missing': 'metrics.json सापडले नाही.',
 'perf_plot_acc': 'प्रशिक्षण आणि व्हॅलिडेशन अचूकता',
 'perf_plot_cm': 'कन्फ्यूजन मॅट्रिक्स',
 'perf_plot_loss': 'प्रशिक्षण आणि व्हॅलिडेशन लॉस',
 'perf_plots_title': 'जतन केलेले आलेख',
 'perf_table_exp': 'संपूर्ण मेट्रिक्स तक्ता',
 'perf_title': 'मूल्यांकन मेट्रिक्स',
 'perf_weak_note': 'कमी F1 (< 0.50) असलेल्या वर्गांचा काळजीपूर्वक अर्थ लावा: {items}',
 'photo_caption': 'अपलोड केलेला फोटो ({w}×{h} px)',
 'photo_estimate': 'केवळ फोटोवर आधारित अंदाज',
 'prob_caption': 'हे केवळ मॉडेल अंदाज आहेत, वैद्यकीय निदान नव्हे.',
 'quality_ok': 'फोटो योग्य आहे (उजेड: {brightness:.0f}, स्पष्टता: {sharpness:.0f})',
 'quality_title': 'फोटो गुणवत्ता तपासणी',
 'sidebar_caption': 'बहुभाषिक शैक्षणिक प्रोटोटाइप',
 'sidebar_settings': 'अंदाज सेटिंग्ज',
 'src_camera': 'कॅमेरा वापरा',
 'src_label': 'प्रतिमा स्रोत',
 'src_upload': 'फाइल अपलोड करा',
 'step1': 'पायरी १',
 'step1_title': 'स्पष्ट फोटो अपलोड करा किंवा काढा',
 'step2': 'पायरी २',
 'step2_privacy': 'लिहिलेल्या नोंदी, व्हॉइस रेकॉर्डिंग आणि लक्षणे Groq कडे पाठवली जाऊ शकतात.',
 'step2_title': 'तुमची लक्षणे जोडा (ऐच्छिक)',
 'step3': 'पायरी ३',
 'step3_title': 'सुरक्षित मार्गदर्शन आणि सारांश',
 'subtitle': 'शैक्षणिक त्वचा प्रतिमा विश्लेषण आणि लक्षण मार्गदर्शक',
 'summary_btn': 'सारांश डाउनलोड करा (.txt)',
 'summary_heading': 'डॉक्टर भेटीचा सारांश',
 'symptom_multi_label': 'निवडलेली लक्षणे',
 'symptom_text_label': 'काय जाणवते किंवा किती दिवसांपासून आहे ते लिहा',
 'symptom_text_ph': 'उदा., २ आठवड्यांपासून गोल खाज सुटणारा चट्टा...',
 'tab_about': 'माहिती आणि गोपनीयता',
 'tab_perf': 'मॉडेल कामगिरी',
 'tab_predict': 'तपासणी करा',
 'threshold_help': 'यापेक्षा कमी स्कोअर कमी खात्रीशीर मानला जातो.',
 'threshold_label': 'विश्वास मर्यादा (Threshold)',
 'tip_bg_body': 'त्वचेचा भाग मध्यभागी ठेवा.',
 'tip_bg_title': 'स्वच्छ फ्रेम',
 'tip_focus_body': 'सुमारे १५–२० सेमी अंतरावरून स्थिर फोटो घ्या.',
 'tip_focus_title': 'स्पष्ट फोकस',
 'tip_light_body': 'नैसर्गिक प्रकाशात फोटो घ्या; कडक फ्लॅश टाळा.',
 'tip_light_title': 'चांगला प्रकाश',
 'tips_title': 'स्पष्ट फोटोसाठी टिप्स',
 'top_k_label': 'दाखवायच्या प्रमुख स्थिती',
 'transcribe_err': 'ऑडिओ वाचता आला नाही: {err}',
 'transcribing': 'ऑडिओ मजकुरात बदलत आहे...',
 'tta_help': 'मूळ आणि उलट्या फोटोच्या अंदाजाची सरासरी काढते.',
 'tta_label': 'टेस्ट-टाइम ऑग्मेंटेशन (फ्लिप TTA)',
 'uncertain_warn': 'प्रमुख वर्गांचे स्कोअर जवळचे आहेत; तज्ज्ञांचा सल्ला घ्या.',
 'upload_prompt': 'सुरू करण्यासाठी फोटो अपलोड करा किंवा कॅमेरा वापरा.',
 'uploader_help': 'JPG, JPEG, PNG आणि WEBP समर्थित आहेत.',
 'uploader_label': 'प्रतिमा निवडा',
 'warn_multi_label': 'कोणतीही धोक्याची लक्षणे आहेत का?',
 'warn_selected_alert': 'धोक्याची लक्षणे निवडली आहेत. कृपया तात्काळ डॉक्टरांना भेटा.'}
SYMPTOM_LABELS["mr"] = {'itching': 'खाज', 'ring_shaped_rash': 'वर्तुळाकार पुरळ', 'scaling': 'खवले पडणे', 'redness': 'लालसरपणा', 'oozing_crusting': 'स्राव / खपली', 'pain_tenderness': 'वेदना / संवेदनशीलता', 'sweat_aggravated': 'घामाने/उष्णतेने वाढते'}
WARNING_LABELS["mr"] = {'rapid_spread': 'वेगाने पसरणे', 'fever': 'ताप किंवा थंडी', 'pus_drainage': 'पू किंवा दुर्गंधी', 'severe_pain': 'तीव्र वेदना', 'eye_or_genital': 'डोळे, तोंड किंवा जननेंद्रियाजवळ'}
QUICK_QUESTIONS_BY_LANG["mr"] = ['या संभाव्य स्थितींचा सर्वसाधारण अर्थ काय आहे?', 'डॉक्टरांना भेटण्यापूर्वी कोणती काळजी घेता येईल?', 'कोणत्या लक्षणांमध्ये आजच दवाखान्यात जावे?', 'त्वचारोग तज्ज्ञांना कोणते प्रश्न विचारावेत?']
STRINGS["ta"] = {'about_model_body': '- **மாடல் பெயர்:** {name}\n'
                     '- **பேக்போன்:** {backbone}\n'
                     '- **உள்ளீட்டு அளவு:** {h}×{w}\n'
                     '- **அளவு:** {size:.1f} MB\n'
                     '- **சேமிக்கப்பட்டது:** {saved}\n'
                     '- **Keras பதிப்பு:** {keras}\n'
                     '- **வகைகள் ({count}):** {classes}',
 'about_model_title': 'மாடல் விவரங்கள்',
 'about_privacy_body': '- படங்கள் உங்கள் அமர்வில் பகுப்பாய்வுக்குப் பயன்படுத்தப்படுகின்றன.\n'
                       '- அமைக்கப்பட்டால் குறிப்புகள், ஒலி மற்றும் கேள்விகள் Groq API-க்கு '
                       'அனுப்பப்படும்.\n'
                       '- அடையாள ஆவணங்கள் அல்லது தனிப்பட்ட விவரங்களைப் பதிவேற்ற வேண்டாம்.',
 'about_privacy_title': 'தனியுரிமை மற்றும் வரம்புகள்',
 'ai_btn': 'விளக்கத்தை உருவாக்கு',
 'ai_empty_reply': 'தற்போது பதிலை உருவாக்க முடியவில்லை. மீண்டும் முயற்சிக்கவும்.',
 'ai_fail': 'விளக்கம் தோல்வி: {err}',
 'ai_heading': 'எளிய தமிழில் AI விளக்கம்',
 'ai_need_key': 'விளக்கத்திற்கு GROQ_API_KEY சேர்க்கவும்.',
 'ai_offline': 'AI வழிகாட்டி ஆஃப்லைன் (GROQ_API_KEY அமைக்கவும்)',
 'ai_question_label': 'விளக்கத்திற்கான உங்கள் கேள்வி',
 'ai_ready': 'AI வழிகாட்டி தயார் ({model})',
 'ai_spinner': 'எளிய விளக்கம் எழுதப்படுகிறது...',
 'audio_label': 'அல்லது சிறிய குரல் குறிப்பைப் பதிவு செய்யவும்',
 'badge_high': 'அதிக பொருத்தம்',
 'badge_low': 'குறைந்த பொருத்தம்',
 'badge_mid': 'மிதமான பொருத்தம்',
 'below_threshold_warn': 'முதன்மை நிகழ்தகவு {threshold:.0%}-க்குக் கீழே உள்ளது.',
 'camera_label': 'புகைப்படம் எடுக்கவும்',
 'class_count_warn': 'மாடலில் {model_n} வகைகள் உள்ளன, ஆனால் classes.json-இல் {json_n}.',
 'col_combined': 'இணைந்தது',
 'col_condition': 'நிலை',
 'col_matched': 'பொருந்திய அறிகுறிகள்',
 'col_photo_only': 'படம் மட்டும்',
 'col_probability': 'நிகழ்தகவு',
 'combined_caption': 'புரிதலுக்காக மட்டுமே; மருத்துவ ஆலோசனைக்கு மாற்றல்ல.',
 'combined_heading': 'அறிகுறி சார்ந்த வரிசை (அனுமானம்)',
 'disclaimer': 'இது ஒரு கல்வி முன்மாதிரி மட்டுமே — மருத்துவக் கருவி அல்ல; தோல் மருத்துவரின் '
               'ஆலோசனைக்கு மாற்றல்ல.',
 'extract_btn': 'உரை/குரலிலிருந்து அறிகுறிகளைக் கண்டறிக',
 'extract_err': 'அறிகுறி கண்டறிதல் தோல்வி: {err}',
 'extract_none': 'குறிப்பில் பொருந்தும் அறிகுறிகள் எதுவும் இல்லை.',
 'extract_offline': 'குரல் மற்றும் தானியங்கு கண்டறிதலுக்கு GROQ_API_KEY அமைக்கவும்.',
 'extract_ok': '{n} அறிகுறிகள் கண்டறியப்பட்டன: {items}',
 'extract_spinner': 'அறிகுறிகள் கண்டறியப்படுகின்றன...',
 'gradcam_caption': 'Grad-CAM கவனம்: {label}',
 'gradcam_help': 'முதன்மை கணிப்பை பாதித்த படப் பகுதிகளைக் காட்டுகிறது.',
 'gradcam_label': 'Grad-CAM வெப்பப்படத்தைக் காட்டு',
 'gradcam_spinner': 'Grad-CAM வெப்பப்படம் உருவாக்கப்படுகிறது...',
 'heard_prefix': 'கேட்டது:',
 'landing_start_btn': 'தோல் பரிசோதனையைத் தொடங்கு',
 'lang_label': 'மொழி',
 'llm_lang_instruction': 'Respond in clear, simple, reassuring Tamil (தமிழ்) using everyday words '
                         'that a non-medical reader can easily understand. Keep medical terms '
                         'simple and easy to skim with bullet points.',
 'metric_gap': '#2 உடன் இடைவெளி',
 'metric_top_score': 'முதன்மை மதிப்பு',
 'missing_model': 'மாடல் அல்லது classes.json கோப்பு கிடைக்கவில்லை.',
 'otc_checkbox': 'இந்த முன்மாதிரி மருந்து பரிந்துரைக்காது என்பதை அறிகிறேன்.',
 'otc_expander': 'பொதுவான வழிகாட்டுதல் சரிபார்ப்பு (விருப்பம்)',
 'otc_need_symptom': 'பொதுவான வழிகாட்டுதலைக் காண குறைந்தது ஒரு அறிகுறியைத் தேர்ந்தெடுக்கவும்.',
 'otc_pack_caption': 'பொதுவான பராமரிப்பு குறிப்புகள் மட்டுமே; மருத்துவரிடம் உறுதிப்படுத்தவும்.',
 'perf_acc': 'சோதனை துல்லியம்',
 'perf_chart_title': 'வகை வாரியான F1 மதிப்பு',
 'perf_classes': 'வகைகள்',
 'perf_f1': 'மேக்ரோ F1',
 'perf_limits': 'அளவுகள் ஆஃப்லைன் சோதனைத் தரவின் அடிப்படையில் அமைந்துள்ளன.',
 'perf_loss': 'சோதனை இழப்பு',
 'perf_mismatch': 'ஏற்றப்பட்ட பேக்போன் ({loaded}, {hw}, {saved}) அளவீடுகளுடன் ({metrics}) '
                  'மாறுபடுகிறது.',
 'perf_missing': 'metrics.json கிடைக்கவில்லை.',
 'perf_plot_acc': 'பயிற்சி மற்றும் சரிபார்ப்பு துல்லியம்',
 'perf_plot_cm': 'குழப்ப அணி (Confusion Matrix)',
 'perf_plot_loss': 'பயிற்சி மற்றும் சரிபார்ப்பு இழப்பு',
 'perf_plots_title': 'சேமிக்கப்பட்ட வரைபடங்கள்',
 'perf_table_exp': 'முழு அளவீட்டு அட்டவணை',
 'perf_title': 'மதிப்பீட்டு அளவீடுகள்',
 'perf_weak_note': 'குறைந்த F1 (< 0.50) வகைகளை கவனமாகப் பார்க்கவும்: {items}',
 'photo_caption': 'பதிவேற்றிய புகைப்படம் ({w}×{h} px)',
 'photo_estimate': 'புகைப்பட அடிப்படையிலான மதிப்பீடு',
 'prob_caption': 'இவை மாடல் மதிப்பீடுகள் மட்டுமே; மருத்துவ நோயறிதல் அல்ல.',
 'quality_ok': 'படம் சரி (வெளிச்சம்: {brightness:.0f}, தெளிவு: {sharpness:.0f})',
 'quality_title': 'புகைப்பட தரச் சோதனை',
 'sidebar_caption': 'பன்மொழி கல்வி முன்மாதிரி',
 'sidebar_settings': 'கணிப்பு அமைப்புகள்',
 'src_camera': 'கேமராவைப் பயன்படுத்து',
 'src_label': 'பட மூலம்',
 'src_upload': 'கோப்பைப் பதிவேற்று',
 'step1': 'படி 1',
 'step1_title': 'தெளிவான புகைப்படத்தை பதிவேற்றவும் அல்லது எடுக்கவும்',
 'step2': 'படி 2',
 'step2_privacy': 'குறிப்புகள், குரல் பதிவு மற்றும் அறிகுறிகள் Groq-க்கு அனுப்பப்படலாம்.',
 'step2_title': 'உங்கள் அறிகுறிகளைச் சேர்க்கவும் (விருப்பம்)',
 'step3': 'படி 3',
 'step3_title': 'பாதுகாப்பான வழிகாட்டுதல் மற்றும் சுருக்கம்',
 'subtitle': 'கல்வி நோக்கத்திற்கான தோல் பட பகுப்பாய்வு மற்றும் அறிகுறி வழிகாட்டி',
 'summary_btn': 'சுருக்கத்தைத் தரவிறக்கு (.txt)',
 'summary_heading': 'மருத்துவப் பரிசோதனை சுருக்கம்',
 'symptom_multi_label': 'தேர்ந்தெடுத்த அறிகுறிகள்',
 'symptom_text_label': 'எப்படி உணர்கிறீர்கள் அல்லது எத்தனை நாட்களாக உள்ளது என எழுதுங்கள்',
 'symptom_text_ph': 'உதா., 2 வாரங்களாக வட்டமான அரிப்புத் திட்டு...',
 'tab_about': 'விவரம் மற்றும் தனியுரிமை',
 'tab_perf': 'மாடல் செயல்திறன்',
 'tab_predict': 'பரிசோதனை',
 'threshold_help': 'இதற்குக் குறைவான மதிப்புகள் குறைந்த நம்பிக்கையாகக் கருதப்படும்.',
 'threshold_label': 'நம்பக வரம்பு (Threshold)',
 'tip_bg_body': 'தோல் பகுதியை மையத்தில் வைக்கவும்.',
 'tip_bg_title': 'தூய்மையான சட்டகம்',
 'tip_focus_body': 'சுமார் 15–20 செ.மீ தொலைவிலிருந்து நிலையாக எடுக்கவும்.',
 'tip_focus_title': 'தெளிவான கவனம்',
 'tip_light_body': 'இயற்கை வெளிச்சத்தில் எடுக்கவும்; கடுமையான ஃப்ளாஷ் தவிர்க்கவும்.',
 'tip_light_title': 'நல்ல வெளிச்சம்',
 'tips_title': 'தெளிவான புகைப்படத்திற்கான குறிப்புகள்',
 'top_k_label': 'காட்ட வேண்டிய முதன்மை நிலைகள்',
 'transcribe_err': 'ஒலியை மாற்ற முடியவில்லை: {err}',
 'transcribing': 'ஒலி உரையாக மாற்றப்படுகிறது...',
 'tta_help': 'அசல் மற்றும் திருப்பப்பட்ட படங்களின் கணிப்புகளை சராசரி செய்கிறது.',
 'tta_label': 'டெஸ்ட்-டைம் ஆக்மென்டேஷன் (Flip TTA)',
 'uncertain_warn': 'முதன்மை வகைகள் நெருக்கமாக உள்ளன; மருத்துவரை அணுகவும்.',
 'upload_prompt': 'தொடங்க புகைப்படத்தை பதிவேற்றவும் அல்லது கேமராவைப் பயன்படுத்தவும்.',
 'uploader_help': 'JPG, JPEG, PNG மற்றும் WEBP ஆதரிக்கப்படுகின்றன.',
 'uploader_label': 'படத்தைத் தேர்ந்தெடுக்கவும்',
 'warn_multi_label': 'எச்சரிக்கை அறிகுறிகள் ஏதேனும் உள்ளதா?',
 'warn_selected_alert': 'எச்சரிக்கை அறிகுறிகள் தேர்ந்தெடுக்கப்பட்டுள்ளன. உடனே மருத்துவரை அணுகவும்.'}
SYMPTOM_LABELS["ta"] = {'itching': 'அரிப்பு', 'ring_shaped_rash': 'வட்டமான தடிப்பு', 'scaling': 'செதில் உதிர்தல்', 'redness': 'சிவப்பு நிறம்', 'oozing_crusting': 'கசிவு / மேலோடு', 'pain_tenderness': 'வலி / மென்மை', 'sweat_aggravated': 'வியர்வை/வெப்பத்தால் அதிகரிப்பு'}
WARNING_LABELS["ta"] = {'rapid_spread': 'வேகமாகப் பரவுதல்', 'fever': 'காய்ச்சல் அல்லது குளிர்', 'pus_drainage': 'சீழ் அல்லது துர்நாற்றம்', 'severe_pain': 'கடுமையான வலி', 'eye_or_genital': 'கண்கள், வாய் அல்லது பிறப்புறுப்பு அருகில்'}
QUICK_QUESTIONS_BY_LANG["ta"] = ['இந்த சாத்தியமான நிலைகளின் பொதுவான அர்த்தம் என்ன?', 'மருத்துவரைப் பார்க்கும் முன் பொதுவான பராமரிப்பு என்ன?', 'எந்த அறிகுறிகளில் இன்றே மருத்துவரைக் காண வேண்டும்?', 'தோல் மருத்துவரிடம் நான் என்ன கேள்விகள் கேட்க வேண்டும்?']

# Remaining Bengali, Marathi and Tamil text (order follows _KEYS)
_KEYS = ["loading_model","q_low_res","q_dark","q_bright","q_low_contrast","q_blurry","otc_empty","otc_urgent",
 "otc_warn_signs","otc_confirm_prompt","otc_not_listed","otc_disagree","otc_ok","sum_title","sum_generated",
 "sum_note","sum_photo","sum_symptoms","sum_combined","sum_warnings","sum_notes","sum_ai","sum_questions_hdr",
 "sum_q1","sum_q2","sum_q3","sum_q4"]
_MORE = {
"bn": ["মডেল লোড হচ্ছে...","ছবির মান কম ({w}×{h}px)। কাছ থেকে পরিষ্কার ছবি তুলুন।","ছবিটি অন্ধকার। ভালো আলোতে তুলুন।",
 "ছবিতে আলো বেশি। সরাসরি ফ্ল্যাশ এড়ান।","ছবিতে ত্বক স্পষ্ট নয়। আলো ঠিক করুন।","ছবি ঝাপসা হতে পারে। ফোন স্থির রেখে তুলুন।",
 "ছবি দিন ও লক্ষণ বাছুন।","জরুরি বিপদের লক্ষণ আছে। এখনই হাসপাতালে যান।","বিপদের লক্ষণ ({signs}) আছে। নিজে ওষুধ না নিয়ে ডাক্তার দেখান।",
 "পরামর্শ দেখতে ওপরের নিরাপত্তা বাক্সে টিক দিন।","{label}-এর জন্য কোনো ওষুধের পরামর্শ নেই। ত্বকের ডাক্তার দেখান।",
 "ছবি ও লক্ষণ যথেষ্ট মেলেনি ({threshold:.0%} সীমার নিচে বা ২টির কম লক্ষণ)। ডাক্তার বা ফার্মাসিস্টকে জিজ্ঞাসা করুন।",
 "ডাক্তার যদি নিশ্চিত করেন এটি {label}: {advice}","DermaCare AI — সাক্ষাতের সারাংশ","তৈরি: {ts}","নোট: {disclaimer}",
 "শুধু ছবি থেকে অনুমান:","জানানো লক্ষণ:","ছবি ও লক্ষণ মিলিয়ে অনুমান:","বিপদের লক্ষণ:","নিজের নোট:","AI ব্যাখ্যা:",
 "ডাক্তারকে যা জিজ্ঞাসা করতে পারেন:","  1. এটি কি অন্য কিছু হতে পারে?","  2. কোন পরীক্ষা দরকার?",
 "  3. আমার জন্য কোন যত্ন বা চিকিৎসা নিরাপদ?","  4. কী বদল দেখলে আগে আসব?"],
"mr": ["मॉडेल लोड होत आहे...","फोटोची गुणवत्ता कमी आहे ({w}×{h}px). जवळून स्पष्ट फोटो घ्या.","फोटो अंधारा आहे. चांगल्या प्रकाशात घ्या.",
 "फोटोत प्रकाश जास्त आहे. थेट फ्लॅश टाळा.","फोटोत त्वचा स्पष्ट नाही. प्रकाश नीट करा.","फोटो धूसर असू शकतो. फोन स्थिर धरा.",
 "फोटो टाका आणि लक्षणे निवडा.","तातडीची धोक्याची चिन्हे आहेत. लगेच रुग्णालयात जा.","धोक्याची चिन्हे ({signs}) आहेत. स्वतः औषध न घेता डॉक्टरांना दाखवा.",
 "सल्ला पाहण्यासाठी वरील सुरक्षा चौकटीत खूण करा.","{label} साठी औषधाचा सल्ला नाही. त्वचारोग तज्ज्ञांना दाखवा.",
 "फोटो आणि लक्षणे पुरेशी जुळत नाहीत ({threshold:.0%} मर्यादेखाली किंवा २ पेक्षा कमी लक्षणे). डॉक्टर किंवा फार्मासिस्टला विचारा.",
 "डॉक्टरांनी हे {label} असल्याचे निश्चित केल्यास: {advice}","DermaCare AI — भेटीचा सारांश","तयार: {ts}","टीप: {disclaimer}",
 "फक्त फोटोवरून अंदाज:","सांगितलेली लक्षणे:","फोटो व लक्षणे मिळून अंदाज:","धोक्याची चिन्हे:","माझ्या नोंदी:","AI स्पष्टीकरण:",
 "डॉक्टरांना विचारण्याचे प्रश्न:","  1. हे दुसरे काही असू शकते का?","  2. कोणती तपासणी करावी?",
 "  3. माझ्यासाठी कोणती काळजी किंवा उपचार सुरक्षित आहेत?","  4. कोणता बदल दिसल्यास लवकर यावे?"],
"ta": ["மாதிரி ஏற்றப்படுகிறது...","படத்தின் தரம் குறைவு ({w}×{h}px). அருகிலிருந்து தெளிவாக எடுங்கள்.","படம் இருட்டாக உள்ளது. நல்ல வெளிச்சத்தில் எடுங்கள்.",
 "படத்தில் வெளிச்சம் அதிகம். நேரடி ஃபிளாஷைத் தவிருங்கள்.","படத்தில் தோல் தெளிவாக இல்லை. வெளிச்சத்தைச் சரிசெய்யுங்கள்.","படம் மங்கலாக இருக்கலாம். போனை அசையாமல் பிடியுங்கள்.",
 "படத்தைச் சேர்த்து அறிகுறிகளைத் தேர்வு செய்யுங்கள்.","அவசர ஆபத்து அறிகுறிகள் உள்ளன. உடனே மருத்துவமனைக்குச் செல்லுங்கள்.","ஆபத்து அறிகுறிகள் ({signs}) உள்ளன. நீங்களே மருந்து எடுக்காமல் மருத்துவரைப் பாருங்கள்.",
 "ஆலோசனையைக் காண மேலே உள்ள பாதுகாப்புப் பெட்டியைத் தேர்வு செய்யுங்கள்.","{label} க்கு மருந்துப் பரிந்துரை இல்லை. தோல் மருத்துவரைப் பாருங்கள்.",
 "படமும் அறிகுறிகளும் போதுமான அளவு ஒத்துப்போகவில்லை ({threshold:.0%} வரம்புக்குக் கீழ் அல்லது 2 க்கும் குறைவான அறிகுறிகள்). மருத்துவர் அல்லது மருந்தாளரைக் கேளுங்கள்.",
 "இது {label} என மருத்துவர் உறுதிசெய்தால்: {advice}","DermaCare AI — சந்திப்புச் சுருக்கம்","உருவாக்கியது: {ts}","குறிப்பு: {disclaimer}",
 "படத்தின் அடிப்படையில் மட்டும்:","சொன்ன அறிகுறிகள்:","படமும் அறிகுறிகளும் சேர்ந்த கணிப்பு:","ஆபத்து அறிகுறிகள்:","என் குறிப்புகள்:","AI விளக்கம்:",
 "மருத்துவரிடம் கேட்கக்கூடிய கேள்விகள்:","  1. இது வேறு ஏதாவதாக இருக்குமா?","  2. என்ன பரிசோதனை தேவை?",
 "  3. எனக்கு எந்தப் பராமரிப்பு அல்லது சிகிச்சை பாதுகாப்பானது?","  4. என்ன மாற்றம் வந்தால் விரைவில் வர வேண்டும்?"]}

# Medicine advice: Acne, Tinea, Candidiasis, Eczema, sun damage, insect bites
_OTC_IDS = ["Acne","Tinea","Candidiasis","Eczema","Sun_Sunlight_Damage","Infestations_Bites"]
_OTC = {
"bn": ["বেনজয়েল পারক্সাইড 2.5% জেল। ত্বক শুষ্ক করতে ও কাপড়ের রং তুলতে পারে।","ক্লোট্রিমাজোল 1% ক্রিম। স্টেরয়েড বা মিশ্র ক্রিম লাগাবেন না।",
 "ক্লোট্রিমাজোল 1% ক্রিম বা পাউডার, শুধু ত্বকের ভাঁজে।","সুগন্ধিহীন ময়েশ্চারাইজার। স্টেরয়েড ক্রিমের আগে ডাক্তার দেখান।",
 "সাধারণ ময়েশ্চারাইজার ও সানস্ক্রিন।","সাধারণ পোকার কামড়ে ক্যালামাইন লোশন (স্ক্যাবিসের জন্য নয়)।"],
"mr": ["बेन्झॉयल पेरॉक्साइड 2.5% जेल. त्वचा कोरडी होऊ शकते व कपड्यांचा रंग जाऊ शकतो.","क्लोट्रिमाझोल 1% क्रीम. स्टेरॉइड किंवा मिश्र क्रीम लावू नका.",
 "क्लोट्रिमाझोल 1% क्रीम किंवा पावडर, फक्त त्वचेच्या घड्यांसाठी.","सुगंधविरहित मॉइश्चरायझर. स्टेरॉइड क्रीमपूर्वी डॉक्टरांना विचारा.",
 "साधे मॉइश्चरायझर आणि सनस्क्रीन.","साध्या कीटकदंशासाठी कॅलामाइन लोशन (खरजेसाठी नाही)."],
"ta": ["பென்சாயில் பெராக்சைடு 2.5% ஜெல். தோல் வறளலாம், துணி நிறம் மங்கலாம்.","க்ளோட்ரிமசோல் 1% க்ரீம். ஸ்டீராய்டு அல்லது கலவை க்ரீம் வேண்டாம்.",
 "க்ளோட்ரிமசோல் 1% க்ரீம் அல்லது பவுடர், தோல் மடிப்புகளுக்கு மட்டும்.","வாசனையற்ற மாய்ஸ்சரைசர். ஸ்டீராய்டு க்ரீமுக்கு முன் மருத்துவரைக் கேளுங்கள்.",
 "சாதாரண மாய்ஸ்சரைசர் மற்றும் சன்ஸ்கிரீன்.","சாதாரணப் பூச்சிக்கடிக்கு கேலமைன் லோஷன் (சொறிசிரங்குக்கு அல்ல)."]}

# Warning signs, in the order of the app's list, then the numb patch
_SIGN_IDS = ["fever","spreading quickly","severe pain or swelling","blisters in mouth or eyes",
 "breathing difficulty","bleeding or changing mole","lasting more than 2 weeks","numb skin patch"]
_SIGNS = {
"en": ["fever","spreading quickly","severe pain or swelling","blisters in mouth or eyes","breathing difficulty","bleeding or changing mole","lasting more than 2 weeks","numb skin patch"],
"hi": ["बुखार","तेज़ी से फैलना","तेज़ दर्द या सूजन","मुँह या आँखों में छाले","साँस लेने में तकलीफ़","तिल से खून या बदलाव","2 हफ़्ते से ज़्यादा","सुन्न दाग"],
"bn": ["জ্বর","দ্রুত ছড়াচ্ছে","তীব্র ব্যথা বা ফোলা","মুখে বা চোখে ফোস্কা","শ্বাসকষ্ট","তিল থেকে রক্ত বা পরিবর্তন","২ সপ্তাহের বেশি","অসাড় দাগ"],
"mr": ["ताप","वेगाने पसरणे","तीव्र वेदना किंवा सूज","तोंडात किंवा डोळ्यांत फोड","श्वास घेण्यास त्रास","तिळातून रक्त किंवा बदल","२ आठवड्यांपेक्षा जास्त","बधिर डाग"],
"ta": ["காய்ச்சல்","வேகமாகப் பரவுகிறது","கடும் வலி அல்லது வீக்கம்","வாய் அல்லது கண்ணில் கொப்புளம்","மூச்சுத் திணறல்","மச்சத்தில் ரத்தம் அல்லது மாற்றம்","2 வாரத்துக்கு மேல்","மரத்த திட்டு"]}

for _l in _MORE:
    STRINGS[_l].update(zip(_KEYS, _MORE[_l]))
    OTC_TEXT[_l] = dict(zip(_OTC_IDS, _OTC[_l]))
for _l in _SIGNS:
    WARNING_LABELS.setdefault(_l, {}).update(zip(_SIGN_IDS, _SIGNS[_l]))
