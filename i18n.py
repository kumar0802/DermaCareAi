"""Localization helpers for DermaCare AI (English, Hindi, Bengali, Marathi & Tamil)."""
from __future__ import annotations

from typing import Any

LANGUAGES: dict[str, str] = {
    "en": "English",
    "hi": "हिन्दी",
    "bn": "বাংলা",
    "mr": "मराठी",
    "ta": "தமிழ்",
}

TRANSLATIONS: dict[str, dict[str, str]] = {
    "en": {
        "lang_label": "Language",
        "llm_lang_instruction": (
            "Respond in clear, simple, reassuring English using everyday words "
            "that a non-medical reader can easily understand. Keep medical terms "
            "simple and easy to skim with bullet points."
        ),
        "subtitle": "Educational skin photo analysis, symptom context, and plain-language guidance",
        "landing_how_title": "How it works",
        "landing_start_btn": "Start Skin Check",
        "sidebar_caption": "Bilingual/multilingual educational prototype",
        "sidebar_settings": "Prediction Settings",
        "top_k_label": "Top conditions to show",
        "threshold_label": "Confidence threshold",
        "threshold_help": "Scores below this threshold are flagged as lower confidence.",
        "tta_label": "Test-time augmentation (flip TTA)",
        "tta_help": "Averages predictions on original and horizontally flipped images.",
        "gradcam_label": "Show Grad-CAM heatmap",
        "gradcam_help": "Highlights image regions that most influenced the top prediction.",
        "disclaimer": (
            "Educational prototype — not a medical device and not a substitute for "
            "professional dermatological care."
        ),
        "ai_ready": "AI guidance ready ({model})",
        "ai_offline": "AI guidance offline (set GROQ_API_KEY)",
        "missing_model": "Model or class list missing. Ensure skin.keras and classes.json exist.",
        "class_count_warn": (
            "Model outputs {model_n} classes, but classes.json lists {json_n}."
        ),
        "tab_predict": "Skin Check",
        "tab_perf": "Model Performance",
        "tab_about": "About & Privacy",
        "tips_title": "Tips for a clearer photo",
        "tip_light_title": "Good lighting",
        "tip_light_body": "Use bright, even daylight; avoid harsh flash glare.",
        "tip_focus_title": "Sharp focus",
        "tip_focus_body": "Hold steady ~15–20 cm away so texture stays crisp.",
        "tip_bg_title": "Clean framing",
        "tip_bg_body": "Center the skin area without distracting clutter.",
        "step1": "Step 1",
        "step1_title": "Upload or capture a skin photo",
        "src_label": "Image source",
        "src_upload": "Upload file",
        "src_camera": "Use camera",
        "uploader_label": "Choose an image",
        "uploader_help": "Supports JPG, JPEG, PNG, and WEBP.",
        "camera_label": "Take a photo",
        "upload_prompt": "Upload a photo or use your camera above to begin.",
        "photo_caption": "Uploaded photo ({w}×{h} px)",
        "gradcam_spinner": "Generating Grad-CAM heatmap...",
        "gradcam_caption": "Grad-CAM focus for: {label}",
        "quality_title": "Photo quality checks",
        "quality_ok": "Image check OK (brightness: {brightness:.0f}, sharpness: {sharpness:.0f})",
        "photo_estimate": "Photo-only estimate",
        "badge_high": "Higher match",
        "badge_mid": "Moderate match",
        "badge_low": "Low confidence",
        "metric_top_score": "Top score",
        "metric_gap": "Margin over #2",
        "below_threshold_warn": "Top probability is below {threshold:.0%}; treat as uncertain.",
        "uncertain_warn": "Top classes are close in score; consider asking a dermatologist.",
        "col_condition": "Condition",
        "col_probability": "Probability",
        "prob_caption": "Probabilities reflect model estimates, not a medical diagnosis.",
        "step2": "Step 2",
        "step2_title": "Add symptoms & context (optional)",
        "step2_privacy": "Typed notes, voice recordings, and symptom extraction may be sent to Groq.",
        "symptom_text_label": "Describe how it feels or how long it has lasted",
        "symptom_text_ph": "e.g., itchy ring-shaped patch for 2 weeks, worse after sweating...",
        "audio_label": "Or record a short voice note",
        "transcribing": "Transcribing audio...",
        "heard_prefix": "Heard:",
        "transcribe_err": "Could not transcribe audio: {err}",
        "extract_btn": "Detect symptoms from text/voice",
        "extract_spinner": "Detecting symptoms...",
        "extract_ok": "Detected {n} symptom(s): {items}",
        "extract_none": "No matching symptoms detected from the note.",
        "extract_err": "Symptom extraction failed: {err}",
        "extract_offline": "Set GROQ_API_KEY to enable voice transcription and auto-detection.",
        "symptom_multi_label": "Selected symptoms",
        "combined_heading": "Symptom-adjusted ranking (heuristic)",
        "col_photo_only": "Photo only",
        "col_combined": "Combined",
        "col_matched": "Matched symptoms",
        "combined_caption": "Heuristic adjustment for exploration only; does not replace clinical judgment.",
        "step3": "Step 3",
        "step3_title": "Warning signs, guidance & summary",
        "warn_multi_label": "Any warning signs present?",
        "warn_selected_alert": (
            "Warning signs selected. Please seek prompt or urgent medical evaluation."
        ),
        "otc_expander": "General non-prescription guidance check (optional)",
        "otc_checkbox": "I understand this prototype cannot prescribe or confirm safe treatments.",
        "otc_pack_caption": "General supportive care notes only; verify with a pharmacist or doctor.",
        "otc_need_symptom": "Select at least one symptom above to preview general guidance notes.",
        "ai_heading": "Plain-language AI explanation",
        "ai_need_key": "Add GROQ_API_KEY to generate explanations.",
        "ai_question_label": "Your question for the explanation",
        "ai_btn": "Generate explanation",
        "ai_spinner": "Writing plain-language explanation...",
        "ai_fail": "Explanation failed: {err}",
        "ai_empty_reply": "No explanation was returned. Please try again.",
        "summary_heading": "Doctor-visit summary",
        "summary_btn": "Download summary (.txt)",
        "perf_title": "Evaluation Metrics",
        "perf_acc": "Test Accuracy",
        "perf_f1": "Macro F1",
        "perf_loss": "Test Loss",
        "perf_classes": "Classes",
        "perf_mismatch": (
            "Loaded backbone ({loaded}, {hw}, saved {saved}) differs from metrics ({metrics})."
        ),
        "perf_chart_title": "Per-class F1 score",
        "perf_weak_note": "Lower F1 (< 0.50) classes to interpret cautiously: {items}",
        "perf_table_exp": "Full classification metrics table",
        "perf_missing": "metrics.json not found.",
        "perf_plot_acc": "Training and validation accuracy",
        "perf_plot_loss": "Training and validation loss",
        "perf_plot_cm": "Confusion matrix",
        "perf_plots_title": "Saved evaluation plots",
        "perf_limits": "Metrics reflect offline test splits and may not generalize to phone photos.",
        "about_model_title": "Model & Archive Info",
        "about_model_body": (
            "- **Model name:** {name}\n"
            "- **Backbone:** {backbone}\n"
            "- **Input size:** {h}×{w}\n"
            "- **Archive size:** {size:.1f} MB\n"
            "- **Saved:** {saved}\n"
            "- **Keras version:** {keras}\n"
            "- **Classes ({count}):** {classes}"
        ),
        "about_privacy_title": "Privacy & Limitations",
        "about_privacy_body": (
            "- Images are processed for local inference and Grad-CAM in your session.\n"
            "- If configured, text notes, audio, and prompts are sent to Groq APIs.\n"
            "- Never upload government IDs, faces, or sensitive personal identifiers."
        ),
    },
    "hi": {
        "lang_label": "भाषा",
        "llm_lang_instruction": (
            "Respond in clear, simple, reassuring Hindi (हिन्दी) using everyday "
            "words that a non-medical reader can easily understand. Keep medical "
            "terms simple and easy to skim with bullet points."
        ),
        "subtitle": "शैक्षणिक त्वचा फ़ोटो विश्लेषण, लक्षण संदर्भ और सरल मार्गदर्शन",
        "landing_how_title": "यह कैसे काम करता है",
        "landing_start_btn": "त्वचा जाँच शुरू करें",
        "sidebar_caption": "बहुभाषी शैक्षणिक प्रोटोटाइप",
        "sidebar_settings": "अनुमान सेटिंग्स",
        "top_k_label": "दिखाने के लिए शीर्ष स्थितियाँ",
        "threshold_label": "विश्वास सीमा (Threshold)",
        "threshold_help": "इससे कम स्कोर को कम भरोसेमंद माना जाता है।",
        "tta_label": "टेस्ट-टाइम ऑग्मेंटेशन (फ़्लिप TTA)",
        "tta_help": "मूल और उल्टी फ़ोटो के अनुमान का औसत निकालता है।",
        "gradcam_label": "Grad-CAM हीटमैप दिखाएँ",
        "gradcam_help": "फ़ोटो के उन हिस्सों को दिखाता है जिनका मुख्य अनुमान पर असर पड़ा।",
        "disclaimer": (
            "यह एक शैक्षणिक प्रोटोटाइप है — चिकित्सा उपकरण नहीं है और त्वचा "
            "विशेषज्ञ की सलाह का विकल्प नहीं है।"
        ),
        "ai_ready": "AI मार्गदर्शन तैयार ({model})",
        "ai_offline": "AI मार्गदर्शन ऑफ़लाइन (GROQ_API_KEY सेट करें)",
        "missing_model": "मॉडल या classes.json फ़ाइल नहीं मिली।",
        "class_count_warn": (
            "मॉडल में {model_n} वर्ग हैं, जबकि classes.json में {json_n} हैं।"
        ),
        "tab_predict": "त्वचा जाँच",
        "tab_perf": "मॉडल प्रदर्शन",
        "tab_about": "परिचय और गोपनीयता",
        "tips_title": "साफ़ फ़ोटो के लिए सुझाव",
        "tip_light_title": "अच्छी रोशनी",
        "tip_light_body": "प्राकृतिक उजाले में लें; तेज़ फ़्लैश से बचें।",
        "tip_focus_title": "स्पष्ट फ़ोकस",
        "tip_focus_body": "लगभग 15–20 सेमी दूर से स्थिर फ़ोटो लें।",
        "tip_bg_title": "साफ़ फ़्रेम",
        "tip_bg_body": "त्वचा के हिस्से को बीच में रखें।",
        "step1": "चरण 1",
        "step1_title": "त्वचा की फ़ोटो अपलोड करें या लें",
        "src_label": "छवि स्रोत",
        "src_upload": "फ़ाइल अपलोड करें",
        "src_camera": "कैमरा उपयोग करें",
        "uploader_label": "छवि चुनें",
        "uploader_help": "JPG, JPEG, PNG और WEBP समर्थित हैं।",
        "camera_label": "फ़ोटो खींचें",
        "upload_prompt": "शुरू करने के लिए फ़ोटो अपलोड करें या कैमरा चुनें।",
        "photo_caption": "अपलोड की गई फ़ोटो ({w}×{h} px)",
        "gradcam_spinner": "Grad-CAM हीटमैप बन रहा है...",
        "gradcam_caption": "Grad-CAM फ़ोकस: {label}",
        "quality_title": "फ़ोटो गुणवत्ता जाँच",
        "quality_ok": "फ़ोटो ठीक है (चमक: {brightness:.0f}, तीक्ष्णता: {sharpness:.0f})",
        "photo_estimate": "केवल फ़ोटो के आधार पर अनुमान",
        "badge_high": "अधिक मिलान",
        "badge_mid": "मध्यम मिलान",
        "badge_low": "कम भरोसा",
        "metric_top_score": "शीर्ष स्कोर",
        "metric_gap": "#2 से अंतर",
        "below_threshold_warn": "शीर्ष संभावना {threshold:.0%} से कम है; इसे अनिश्चित मानें।",
        "uncertain_warn": "शीर्ष स्थितियों के स्कोर करीब हैं; डॉक्टर से सलाह लें।",
        "col_condition": "स्थिति",
        "col_probability": "संभावना",
        "prob_caption": "ये केवल मॉडल अनुमान हैं, चिकित्सा निदान नहीं।",
        "step2": "चरण 2",
        "step2_title": "लक्षण और विवरण जोड़ें (वैकल्पिक)",
        "step2_privacy": "लिखे नोट्स, वॉइस रिकॉर्डिंग और लक्षण पहचान Groq को भेजे जा सकते हैं।",
        "symptom_text_label": "महसूस होने वाले लक्षण या अवधि लिखें",
        "symptom_text_ph": "जैसे, 2 हफ़्ते से गोल खुजली वाला चकत्ता...",
        "audio_label": "या छोटा वॉइस नोट रिकॉर्ड करें",
        "transcribing": "ऑडियो लिखा जा रहा है...",
        "heard_prefix": "सुना गया:",
        "transcribe_err": "ऑडियो नहीं पढ़ा जा सका: {err}",
        "extract_btn": "लेख/आवाज़ से लक्षण पहचानें",
        "extract_spinner": "लक्षण पहचाने जा रहे हैं...",
        "extract_ok": "{n} लक्षण मिले: {items}",
        "extract_none": "नोट में कोई मेल खाता लक्षण नहीं मिला।",
        "extract_err": "लक्षण पहचान विफल: {err}",
        "extract_offline": "वॉइस और स्वतः पहचान के लिए GROQ_API_KEY सेट करें।",
        "symptom_multi_label": "चुने गए लक्षण",
        "combined_heading": "लक्षण-समायोजित क्रम (अनुमानित)",
        "col_photo_only": "केवल फ़ोटो",
        "col_combined": "संयुक्त",
        "col_matched": "मेल खाते लक्षण",
        "combined_caption": "केवल समझने के लिए; डॉक्टरी सलाह का विकल्प नहीं।",
        "step3": "चरण 3",
        "step3_title": "चेतावनी संकेत, मार्गदर्शन और सारांश",
        "warn_multi_label": "क्या कोई चेतावनी संकेत हैं?",
        "warn_selected_alert": "चेतावनी संकेत चुने गए हैं। कृपया तुरंत डॉक्टर से संपर्क करें।",
        "otc_expander": "सामान्य मार्गदर्शन जाँच (वैकल्पिक)",
        "otc_checkbox": "मैं समझता/समझती हूँ कि यह प्रोटोटाइप दवा की सलाह नहीं दे सकता।",
        "otc_pack_caption": "केवल सामान्य देखभाल संकेत; फार्मासिस्ट या डॉक्टर से पुष्टि करें।",
        "otc_need_symptom": "सामान्य मार्गदर्शन देखने के लिए कम से कम एक लक्षण चुनें।",
        "ai_heading": "सरल भाषा में AI व्याख्या",
        "ai_need_key": "व्याख्या के लिए GROQ_API_KEY जोड़ें।",
        "ai_question_label": "व्याख्या के लिए आपका प्रश्न",
        "ai_btn": "व्याख्या तैयार करें",
        "ai_spinner": "सरल व्याख्या लिखी जा रही है...",
        "ai_fail": "व्याख्या विफल: {err}",
        "ai_empty_reply": "कोई उत्तर नहीं मिला। कृपया पुनः प्रयास करें।",
        "summary_heading": "डॉक्टर विज़िट सारांश",
        "summary_btn": "सारांश डाउनलोड करें (.txt)",
        "perf_title": "मूल्यांकन मेट्रिक्स",
        "perf_acc": "टेस्ट सटीकता",
        "perf_f1": "मैक्रो F1",
        "perf_loss": "टेस्ट लॉस",
        "perf_classes": "वर्ग",
        "perf_mismatch": "लोडेड बैकबोन ({loaded}, {hw}, {saved}) मेट्रिक्स ({metrics}) से भिन्न है।",
        "perf_chart_title": "प्रति-वर्ग F1 स्कोर",
        "perf_weak_note": "कम F1 (< 0.50) वाले वर्गों को सावधानी से देखें: {items}",
        "perf_table_exp": "पूरी मेट्रिक्स तालिका",
        "perf_missing": "metrics.json नहीं मिला।",
        "perf_plot_acc": "प्रशिक्षण और सत्यापन सटीकता",
        "perf_plot_loss": "प्रशिक्षण और सत्यापन लॉस",
        "perf_plot_cm": "कन्फ़्यूज़न मैट्रिक्स",
        "perf_plots_title": "सहेजे गए ग्राफ़",
        "perf_limits": "मेट्रिक्स ऑफ़लाइन टेस्ट डेटा पर आधारित हैं।",
        "about_model_title": "मॉडल जानकारी",
        "about_model_body": (
            "- **मॉडल नाम:** {name}\n"
            "- **बैकबोन:** {backbone}\n"
            "- **इनपुट आकार:** {h}×{w}\n"
            "- **आकार:** {size:.1f} MB\n"
            "- **सहेजा गया:** {saved}\n"
            "- **Keras संस्करण:** {keras}\n"
            "- **वर्ग ({count}):** {classes}"
        ),
        "about_privacy_title": "गोपनीयता और सीमाएँ",
        "about_privacy_body": (
            "- फ़ोटो आपके सत्र में विश्लेषण के लिए उपयोग होती है।\n"
            "- कॉन्फ़िगर होने पर नोट्स, ऑडियो और प्रश्न Groq API को भेजे जाते हैं।\n"
            "- पहचान पत्र या संवेदनशील जानकारी अपलोड न करें।"
        ),
    },
    "bn": {
        "lang_label": "ভাষা",
        "llm_lang_instruction": (
            "Respond in clear, simple, reassuring Bengali (বাংলা) using everyday "
            "words that a non-medical reader can easily understand. Keep medical "
            "terms simple and easy to skim with bullet points."
        ),
        "subtitle": "শিক্ষামূলক ত্বকের ছবির বিশ্লেষণ, লক্ষণ তথ্য ও সহজ নির্দেশিকা",
        "landing_how_title": "কীভাবে ব্যবহার করবেন",
        "landing_start_btn": "ত্বক পরীক্ষা শুরু করুন",
        "sidebar_caption": "বহুভাষিক শিক্ষামূলক প্রোটোটাইপ",
        "sidebar_settings": "অনুমান সেটিংস",
        "top_k_label": "দেখানোর মতো শীর্ষ অবস্থা",
        "threshold_label": "আস্থার সীমা (Threshold)",
        "threshold_help": "এর নিচের স্কোর কম নিশ্চিত হিসেবে চিহ্নিত হয়।",
        "tta_label": "টেস্ট-টাইম অগমেন্টেশন (ফ্লিপ TTA)",
        "tta_help": "মূল ও উল্টানো ছবির পূর্বাভাসের গড় নেয়।",
        "gradcam_label": "Grad-CAM হিটম্যাপ দেখান",
        "gradcam_help": "শীর্ষ পূর্বাভাসে সবচেয়ে বেশি প্রভাব ফেলা অংশ দেখায়।",
        "disclaimer": (
            "এটি একটি শিক্ষামূলক প্রোটোটাইপ — কোনো চিকিৎসা যন্ত্র নয় এবং ত্বক "
            "বিশেষজ্ঞের পরামর্শের বিকল্প নয়।"
        ),
        "ai_ready": "AI নির্দেশিকা প্রস্তুত ({model})",
        "ai_offline": "AI নির্দেশিকা অফলাইন (GROQ_API_KEY দিন)",
        "missing_model": "মডেল বা classes.json ফাইল পাওয়া যায়নি।",
        "class_count_warn": "মডেলে {model_n}টি শ্রেণি আছে, কিন্তু classes.json-এ {json_n}টি।",
        "tab_predict": "পরীক্ষা করুন",
        "tab_perf": "মডেলের পারফরম্যান্স",
        "tab_about": "পরিচিতি ও গোপনীয়তা",
        "tips_title": "স্পষ্ট ছবির জন্য টিপস",
        "tip_light_title": "ভালো আলো",
        "tip_light_body": "দিনের আলোয় ছবি তুলুন; কড়া ফ্ল্যাশ এড়িয়ে চলুন।",
        "tip_focus_title": "তীক্ষ্ণ ফোকাস",
        "tip_focus_body": "প্রায় ১৫–২০ সেমি দূর থেকে স্থির ছবি তুলুন।",
        "tip_bg_title": "পরিষ্কার ফ্রেম",
        "tip_bg_body": "ত্বকের অংশটি মাঝে রাখুন।",
        "step1": "ধাপ ১",
        "step1_title": "একটি স্পষ্ট ছবি আপলোড বা তুলুন",
        "src_label": "ছবির উৎস",
        "src_upload": "ফাইল আপলোড",
        "src_camera": "ক্যামেরা ব্যবহার",
        "uploader_label": "ছবি নির্বাচন করুন",
        "uploader_help": "JPG, JPEG, PNG ও WEBP সমর্থিত।",
        "camera_label": "ছবি তুলুন",
        "upload_prompt": "শুরু করতে ছবি আপলোড করুন বা ক্যামেরা ব্যবহার করুন।",
        "photo_caption": "আপলোড করা ছবি ({w}×{h} px)",
        "gradcam_spinner": "Grad-CAM হিটম্যাপ তৈরি হচ্ছে...",
        "gradcam_caption": "Grad-CAM ফোকাস: {label}",
        "quality_title": "ছবির মান যাচাই",
        "quality_ok": "ছবি ঠিক আছে (উজ্জ্বলতা: {brightness:.0f}, তীক্ষ্ণতা: {sharpness:.0f})",
        "photo_estimate": "শুধু ছবির ভিত্তিতে অনুমান",
        "badge_high": "উচ্চ মিল",
        "badge_mid": "মাঝারি মিল",
        "badge_low": "কম মিল",
        "metric_top_score": "শীর্ষ স্কোর",
        "metric_gap": "#২ এর সাথে ব্যবধান",
        "below_threshold_warn": "শীর্ষ সম্ভাবনা {threshold:.0%}-এর কম; অনিশ্চিত ধরুন।",
        "uncertain_warn": "শীর্ষ শ্রেণিগুলোর স্কোর কাছাকাছি; বিশেষজ্ঞ দেখান।",
        "col_condition": "অবস্থা",
        "col_probability": "সম্ভাবনা",
        "prob_caption": "এগুলো কেবল মডেলের অনুমান, রোগনির্ণয় নয়।",
        "step2": "ধাপ ২",
        "step2_title": "আপনার লক্ষণগুলো যোগ করুন (ঐচ্ছিক)",
        "step2_privacy": "লেখা নোট, ভয়েস রেকর্ড ও লক্ষণ শনাক্তকরণ Groq-এ পাঠানো হতে পারে।",
        "symptom_text_label": "কী অনুভব করছেন বা কতদিন ধরে আছে তা লিখুন",
        "symptom_text_ph": "যেমন, ২ সপ্তাহ ধরে গোল চুলকানি দাগ...",
        "audio_label": "অথবা ছোট ভয়েস নোট রেকর্ড করুন",
        "transcribing": "অডিও লেখায় রূপান্তর হচ্ছে...",
        "heard_prefix": "শোনা গেছে:",
        "transcribe_err": "অডিও রূপান্তর করা যায়নি: {err}",
        "extract_btn": "লেখা/কণ্ঠ থেকে লক্ষণ শনাক্ত করুন",
        "extract_spinner": "লক্ষণ শনাক্ত করা হচ্ছে...",
        "extract_ok": "{n}টি লক্ষণ মিলেছে: {items}",
        "extract_none": "নোট থেকে কোনো লক্ষণ মেলেনি।",
        "extract_err": "লক্ষণ শনাক্তকরণ ব্যর্থ: {err}",
        "extract_offline": "ভয়েস ও স্বয়ংক্রিয় শনাক্তকরণের জন্য GROQ_API_KEY দিন।",
        "symptom_multi_label": "নির্বাচিত লক্ষণ",
        "combined_heading": "লক্ষণ-সমন্বিত তালিকা (অনুমানিক)",
        "col_photo_only": "শুধু ছবি",
        "col_combined": "সমন্বিত",
        "col_matched": "মিলে যাওয়া লক্ষণ",
        "combined_caption": "শুধু বোঝার জন্য; চিকিৎসকের বিকল্প নয়।",
        "step3": "ধাপ ৩",
        "step3_title": "নিরাপদ নির্দেশিকা ও সারাংশ",
        "warn_multi_label": "কোনো সতর্কতা সংকেত আছে কি?",
        "warn_selected_alert": "সতর্কতা সংকেত নির্বাচিত হয়েছে। দ্রুত চিকিৎসকের পরামর্শ নিন।",
        "otc_expander": "সাধারণ নির্দেশিকা যাচাই (ঐচ্ছিক)",
        "otc_checkbox": "আমি বুঝি যে এই প্রোটোটাইপ ওষুধের পরামর্শ দিতে পারে না।",
        "otc_pack_caption": "কেবল সাধারণ যত্নের তথ্য; চিকিৎসক বা ফার্মাসিস্টের সাথে যাচাই করুন।",
        "otc_need_symptom": "সাধারণ নির্দেশিকা দেখতে অন্তত একটি লক্ষণ নির্বাচন করুন।",
        "ai_heading": "সহজ ভাষায় AI ব্যাখ্যা",
        "ai_need_key": "ব্যাখ্যার জন্য GROQ_API_KEY যুক্ত করুন।",
        "ai_question_label": "ব্যাখ্যার জন্য আপনার প্রশ্ন",
        "ai_btn": "ব্যাখ্যা তৈরি করুন",
        "ai_spinner": "সহজ ব্যাখ্যা লেখা হচ্ছে...",
        "ai_fail": "ব্যাখ্যা ব্যর্থ: {err}",
        "ai_empty_reply": "এই মুহূর্তে উত্তর তৈরি করা যায়নি। অনুগ্রহ করে আবার চেষ্টা করুন।",
        "summary_heading": "চিকিৎসকের জন্য সারাংশ",
        "summary_btn": "সারাংশ ডাউনলোড করুন (.txt)",
        "perf_title": "মূল্যায়ন মেট্রিক্স",
        "perf_acc": "টেস্ট নির্ভুলতা",
        "perf_f1": "ম্যাক্রো F1",
        "perf_loss": "টেস্ট লস",
        "perf_classes": "শ্রেণি",
        "perf_mismatch": "লোড হওয়া ব্যাকবোন ({loaded}, {hw}, {saved}) মেট্রিক্স ({metrics}) থেকে আলাদা।",
        "perf_chart_title": "শ্রেণিভিত্তিক F1 স্কোর",
        "perf_weak_note": "কম F1 (< 0.50) শ্রেণিগুলো সতর্কভাবে দেখুন: {items}",
        "perf_table_exp": "সম্পূর্ণ মেট্রিক্স তালিকা",
        "perf_missing": "metrics.json পাওয়া যায়নি।",
        "perf_plot_acc": "প্রশিক্ষণ ও ভ্যালিডেশন নির্ভুলতা",
        "perf_plot_loss": "প্রশিক্ষণ ও ভ্যালিডেশন লস",
        "perf_plot_cm": "কনফিউশন ম্যাট্রিক্স",
        "perf_plots_title": "সংরক্ষিত গ্রাফ",
        "perf_limits": "মেট্রিক্স অফলাইন টেস্ট ডেটার ওপর ভিত্তি করে তৈরি।",
        "about_model_title": "মডেল তথ্য",
        "about_model_body": (
            "- **মডেলের নাম:** {name}\n"
            "- **ব্যাকবোন:** {backbone}\n"
            "- **ইনপুট আকার:** {h}×{w}\n"
            "- **আকার:** {size:.1f} MB\n"
            "- **সংরক্ষিত:** {saved}\n"
            "- **Keras সংস্করণ:** {keras}\n"
            "- **শ্রেণি ({count}):** {classes}"
        ),
        "about_privacy_title": "গোপনীয়তা ও সীমাবদ্ধতা",
        "about_privacy_body": (
            "- ছবি আপনার সেশনে বিশ্লেষণের জন্য ব্যবহৃত হয়।\n"
            "- কনফিগার থাকলে নোট, অডিও ও প্রশ্ন Groq API-তে পাঠানো হয়।\n"
            "- ব্যক্তিগত পরিচয়পত্র বা সংবেদনশীল তথ্য আপলোড করবেন না।"
        ),
    },
    "mr": {
        "lang_label": "भाषा",
        "llm_lang_instruction": (
            "Respond in clear, simple, reassuring Marathi (मराठी) using everyday "
            "words that a non-medical reader can easily understand. Keep medical "
            "terms simple and easy to skim with bullet points."
        ),
        "subtitle": "शैक्षणिक त्वचा प्रतिमा विश्लेषण आणि लक्षण मार्गदर्शक",
        "landing_how_title": "कसे वापरावे",
        "landing_start_btn": "त्वचा तपासणी सुरू करा",
        "sidebar_caption": "बहुभाषिक शैक्षणिक प्रोटोटाइप",
        "sidebar_settings": "अंदाज सेटिंग्ज",
        "top_k_label": "दाखवायच्या प्रमुख स्थिती",
        "threshold_label": "विश्वास मर्यादा (Threshold)",
        "threshold_help": "यापेक्षा कमी स्कोअर कमी खात्रीशीर मानला जातो.",
        "tta_label": "टेस्ट-टाइम ऑग्मेंटेशन (फ्लिप TTA)",
        "tta_help": "मूळ आणि उलट्या फोटोच्या अंदाजाची सरासरी काढते.",
        "gradcam_label": "Grad-CAM हीटमॅप दाखवा",
        "gradcam_help": "प्रमुख अंदाजावर सर्वाधिक परिणाम करणारे भाग दाखवते.",
        "disclaimer": (
            "हा एक शैक्षणिक प्रोटोटाइप आहे — वैद्यकीय उपकरण नाही आणि त्वचारोग "
            "तज्ज्ञांच्या सल्ल्याचा पर्याय नाही."
        ),
        "ai_ready": "AI मार्गदर्शन तयार ({model})",
        "ai_offline": "AI मार्गदर्शन ऑफलाइन (GROQ_API_KEY सेट करा)",
        "missing_model": "मॉडेल किंवा classes.json फाइल सापडली नाही.",
        "class_count_warn": "मॉडेलमध्ये {model_n} वर्ग आहेत, पण classes.json मध्ये {json_n} आहेत.",
        "tab_predict": "तपासणी करा",
        "tab_perf": "मॉडेल कामगिरी",
        "tab_about": "माहिती आणि गोपनीयता",
        "tips_title": "स्पष्ट फोटोसाठी टिप्स",
        "tip_light_title": "चांगला प्रकाश",
        "tip_light_body": "नैसर्गिक प्रकाशात फोटो घ्या; कडक फ्लॅश टाळा.",
        "tip_focus_title": "स्पष्ट फोकस",
        "tip_focus_body": "सुमारे १५–२० सेमी अंतरावरून स्थिर फोटो घ्या.",
        "tip_bg_title": "स्वच्छ फ्रेम",
        "tip_bg_body": "त्वचेचा भाग मध्यभागी ठेवा.",
        "step1": "पायरी १",
        "step1_title": "स्पष्ट फोटो अपलोड करा किंवा काढा",
        "src_label": "प्रतिमा स्रोत",
        "src_upload": "फाइल अपलोड करा",
        "src_camera": "कॅमेरा वापरा",
        "uploader_label": "प्रतिमा निवडा",
        "uploader_help": "JPG, JPEG, PNG आणि WEBP समर्थित आहेत.",
        "camera_label": "फोटो काढा",
        "upload_prompt": "सुरू करण्यासाठी फोटो अपलोड करा किंवा कॅमेरा वापरा.",
        "photo_caption": "अपलोड केलेला फोटो ({w}×{h} px)",
        "gradcam_spinner": "Grad-CAM हीटमॅप तयार होत आहे...",
        "gradcam_caption": "Grad-CAM फोकस: {label}",
        "quality_title": "फोटो गुणवत्ता तपासणी",
        "quality_ok": "फोटो योग्य आहे (उजेड: {brightness:.0f}, स्पष्टता: {sharpness:.0f})",
        "photo_estimate": "केवळ फोटोवर आधारित अंदाज",
        "badge_high": "उच्च जुळणी",
        "badge_mid": "मध्यम जुळणी",
        "badge_low": "कमी जुळणी",
        "metric_top_score": "सर्वोच्च स्कोअर",
        "metric_gap": "#२ पेक्षा फरक",
        "below_threshold_warn": "सर्वोच्च शक्यता {threshold:.0%} पेक्षा कमी आहे; अनिश्चित समजा.",
        "uncertain_warn": "प्रमुख वर्गांचे स्कोअर जवळचे आहेत; तज्ज्ञांचा सल्ला घ्या.",
        "col_condition": "स्थिती",
        "col_probability": "शक्यता",
        "prob_caption": "हे केवळ मॉडेल अंदाज आहेत, वैद्यकीय निदान नव्हे.",
        "step2": "पायरी २",
        "step2_title": "तुमची लक्षणे जोडा (ऐच्छिक)",
        "step2_privacy": "लिहिलेल्या नोंदी, व्हॉइस रेकॉर्डिंग आणि लक्षणे Groq कडे पाठवली जाऊ शकतात.",
        "symptom_text_label": "काय जाणवते किंवा किती दिवसांपासून आहे ते लिहा",
        "symptom_text_ph": "उदा., २ आठवड्यांपासून गोल खाज सुटणारा चट्टा...",
        "audio_label": "किंवा लहान व्हॉइस नोट रेकॉर्ड करा",
        "transcribing": "ऑडिओ मजकुरात बदलत आहे...",
        "heard_prefix": "ऐकले:",
        "transcribe_err": "ऑडिओ वाचता आला नाही: {err}",
        "extract_btn": "मजकूर/आवाजावरून लक्षणे शोधा",
        "extract_spinner": "लक्षणे शोधली जात आहेत...",
        "extract_ok": "{n} लक्षणे आढळली: {items}",
        "extract_none": "नोंदीत कोणतेही जुळणारे लक्षण आढळले नाही.",
        "extract_err": "लक्षण शोध अयशस्वी: {err}",
        "extract_offline": "व्हॉइस आणि स्वयं-ओळखीसाठी GROQ_API_KEY सेट करा.",
        "symptom_multi_label": "निवडलेली लक्षणे",
        "combined_heading": "लक्षण-समायोजित क्रम (अंदाजित)",
        "col_photo_only": "केवळ फोटो",
        "col_combined": "एकत्रित",
        "col_matched": "जुळलेली लक्षणे",
        "combined_caption": "केवळ माहितीसाठी; वैद्यकीय सल्ल्याचा पर्याय नाही.",
        "step3": "पायरी ३",
        "step3_title": "सुरक्षित मार्गदर्शन आणि सारांश",
        "warn_multi_label": "कोणतीही धोक्याची लक्षणे आहेत का?",
        "warn_selected_alert": "धोक्याची लक्षणे निवडली आहेत. कृपया तात्काळ डॉक्टरांना भेटा.",
        "otc_expander": "सर्वसाधारण मार्गदर्शन तपासणी (ऐच्छिक)",
        "otc_checkbox": "हा प्रोटोटाइप औषधांचा सल्ला देऊ शकत नाही याची मला जाणीव आहे.",
        "otc_pack_caption": "केवळ सामान्य काळजी माहिती; डॉक्टर किंवा फार्मासिस्टशी खात्री करा.",
        "otc_need_symptom": "सामान्य मार्गदर्शन पाहण्यासाठी किमान एक लक्षण निवडा.",
        "ai_heading": "सोप्या भाषेत AI स्पष्टीकरण",
        "ai_need_key": "स्पष्टीकरणासाठी GROQ_API_KEY जोडा.",
        "ai_question_label": "स्पष्टीकरणासाठी तुमचा प्रश्न",
        "ai_btn": "स्पष्टीकरण तयार करा",
        "ai_spinner": "सोपे स्पष्टीकरण लिहिले जात आहे...",
        "ai_fail": "स्पष्टीकरण अयशस्वी: {err}",
        "ai_empty_reply": "सध्या उत्तर तयार करता आले नाही. कृपया पुन्हा प्रयत्न करा.",
        "summary_heading": "डॉक्टर भेटीचा सारांश",
        "summary_btn": "सारांश डाउनलोड करा (.txt)",
        "perf_title": "मूल्यांकन मेट्रिक्स",
        "perf_acc": "चाचणी अचूकता",
        "perf_f1": "मॅक्रो F1",
        "perf_loss": "चाचणी लॉस",
        "perf_classes": "वर्ग",
        "perf_mismatch": "लोड केलेला बॅकबोन ({loaded}, {hw}, {saved}) मेट्रिक्स ({metrics}) पेक्षा वेगळा आहे.",
        "perf_chart_title": "वर्गानुसार F1 स्कोअर",
        "perf_weak_note": "कमी F1 (< 0.50) असलेल्या वर्गांचा काळजीपूर्वक अर्थ लावा: {items}",
        "perf_table_exp": "संपूर्ण मेट्रिक्स तक्ता",
        "perf_missing": "metrics.json सापडले नाही.",
        "perf_plot_acc": "प्रशिक्षण आणि व्हॅलिडेशन अचूकता",
        "perf_plot_loss": "प्रशिक्षण आणि व्हॅलिडेशन लॉस",
        "perf_plot_cm": "कन्फ्यूजन मॅट्रिक्स",
        "perf_plots_title": "जतन केलेले आलेख",
        "perf_limits": "मेट्रिक्स ऑफलाइन चाचणी डेटावर आधारित आहेत.",
        "about_model_title": "मॉडेल माहिती",
        "about_model_body": (
            "- **मॉडेल नाव:** {name}\n"
            "- **बॅकबोन:** {backbone}\n"
            "- **इनपुट आकार:** {h}×{w}\n"
            "- **आकार:** {size:.1f} MB\n"
            "- **जतन केले:** {saved}\n"
            "- **Keras आवृत्ती:** {keras}\n"
            "- **वर्ग ({count}):** {classes}"
        ),
        "about_privacy_title": "गोपनीयता आणि मर्यादा",
        "about_privacy_body": (
            "- फोटो तुमच्या सत्रात विश्लेषणासाठी वापरला जातो.\n"
            "- कॉन्फिगर असल्यास नोंदी, ऑडिओ आणि प्रश्न Groq API कडे पाठवले जातात.\n"
            "- ओळखपत्रे किंवा संवेदनशील माहिती अपलोड करू नका."
        ),
    },
    "ta": {
        "lang_label": "மொழி",
        "llm_lang_instruction": (
            "Respond in clear, simple, reassuring Tamil (தமிழ்) using everyday "
            "words that a non-medical reader can easily understand. Keep medical "
            "terms simple and easy to skim with bullet points."
        ),
        "subtitle": "கல்வி நோக்கத்திற்கான தோல் பட பகுப்பாய்வு மற்றும் அறிகுறி வழிகாட்டி",
        "landing_how_title": "எவ்வாறு பயன்படுத்துவது",
        "landing_start_btn": "தோல் பரிசோதனையைத் தொடங்கு",
        "sidebar_caption": "பன்மொழி கல்வி முன்மாதிரி",
        "sidebar_settings": "கணிப்பு அமைப்புகள்",
        "top_k_label": "காட்ட வேண்டிய முதன்மை நிலைகள்",
        "threshold_label": "நம்பக வரம்பு (Threshold)",
        "threshold_help": "இதற்குக் குறைவான மதிப்புகள் குறைந்த நம்பிக்கையாகக் கருதப்படும்.",
        "tta_label": "டெஸ்ட்-டைம் ஆக்மென்டேஷன் (Flip TTA)",
        "tta_help": "அசல் மற்றும் திருப்பப்பட்ட படங்களின் கணிப்புகளை சராசரி செய்கிறது.",
        "gradcam_label": "Grad-CAM வெப்பப்படத்தைக் காட்டு",
        "gradcam_help": "முதன்மை கணிப்பை பாதித்த படப் பகுதிகளைக் காட்டுகிறது.",
        "disclaimer": (
            "இது ஒரு கல்வி முன்மாதிரி மட்டுமே — மருத்துவக் கருவி அல்ல; தோல் "
            "மருத்துவரின் ஆலோசனைக்கு மாற்றல்ல."
        ),
        "ai_ready": "AI வழிகாட்டி தயார் ({model})",
        "ai_offline": "AI வழிகாட்டி ஆஃப்லைன் (GROQ_API_KEY அமைக்கவும்)",
        "missing_model": "மாடல் அல்லது classes.json கோப்பு கிடைக்கவில்லை.",
        "class_count_warn": "மாடலில் {model_n} வகைகள் உள்ளன, ஆனால் classes.json-இல் {json_n}.",
        "tab_predict": "பரிசோதனை",
        "tab_perf": "மாடல் செயல்திறன்",
        "tab_about": "விவரம் மற்றும் தனியுரிமை",
        "tips_title": "தெளிவான புகைப்படத்திற்கான குறிப்புகள்",
        "tip_light_title": "நல்ல வெளிச்சம்",
        "tip_light_body": "இயற்கை வெளிச்சத்தில் எடுக்கவும்; கடுமையான ஃப்ளாஷ் தவிர்க்கவும்.",
        "tip_focus_title": "தெளிவான கவனம்",
        "tip_focus_body": "சுமார் 15–20 செ.மீ தொலைவிலிருந்து நிலையாக எடுக்கவும்.",
        "tip_bg_title": "தூய்மையான சட்டகம்",
        "tip_bg_body": "தோல் பகுதியை மையத்தில் வைக்கவும்.",
        "step1": "படி 1",
        "step1_title": "தெளிவான புகைப்படத்தை பதிவேற்றவும் அல்லது எடுக்கவும்",
        "src_label": "பட மூலம்",
        "src_upload": "கோப்பைப் பதிவேற்று",
        "src_camera": "கேமராவைப் பயன்படுத்து",
        "uploader_label": "படத்தைத் தேர்ந்தெடுக்கவும்",
        "uploader_help": "JPG, JPEG, PNG மற்றும் WEBP ஆதரிக்கப்படுகின்றன.",
        "camera_label": "புகைப்படம் எடுக்கவும்",
        "upload_prompt": "தொடங்க புகைப்படத்தை பதிவேற்றவும் அல்லது கேமராவைப் பயன்படுத்தவும்.",
        "photo_caption": "பதிவேற்றிய புகைப்படம் ({w}×{h} px)",
        "gradcam_spinner": "Grad-CAM வெப்பப்படம் உருவாக்கப்படுகிறது...",
        "gradcam_caption": "Grad-CAM கவனம்: {label}",
        "quality_title": "புகைப்பட தரச் சோதனை",
        "quality_ok": "படம் சரி (வெளிச்சம்: {brightness:.0f}, தெளிவு: {sharpness:.0f})",
        "photo_estimate": "புகைப்பட அடிப்படையிலான மதிப்பீடு",
        "badge_high": "அதிக பொருத்தம்",
        "badge_mid": "மிதமான பொருத்தம்",
        "badge_low": "குறைந்த பொருத்தம்",
        "metric_top_score": "முதன்மை மதிப்பு",
        "metric_gap": "#2 உடன் இடைவெளி",
        "below_threshold_warn": "முதன்மை நிகழ்தகவு {threshold:.0%}-க்குக் கீழே உள்ளது.",
        "uncertain_warn": "முதன்மை வகைகள் நெருக்கமாக உள்ளன; மருத்துவரை அணுகவும்.",
        "col_condition": "நிலை",
        "col_probability": "நிகழ்தகவு",
        "prob_caption": "இவை மாடல் மதிப்பீடுகள் மட்டுமே; மருத்துவ நோயறிதல் அல்ல.",
        "step2": "படி 2",
        "step2_title": "உங்கள் அறிகுறிகளைச் சேர்க்கவும் (விருப்பம்)",
        "step2_privacy": "குறிப்புகள், குரல் பதிவு மற்றும் அறிகுறிகள் Groq-க்கு அனுப்பப்படலாம்.",
        "symptom_text_label": "எப்படி உணர்கிறீர்கள் அல்லது எத்தனை நாட்களாக உள்ளது என எழுதுங்கள்",
        "symptom_text_ph": "உதா., 2 வாரங்களாக வட்டமான அரிப்புத் திட்டு...",
        "audio_label": "அல்லது சிறிய குரல் குறிப்பைப் பதிவு செய்யவும்",
        "transcribing": "ஒலி உரையாக மாற்றப்படுகிறது...",
        "heard_prefix": "கேட்டது:",
        "transcribe_err": "ஒலியை மாற்ற முடியவில்லை: {err}",
        "extract_btn": "உரை/குரலிலிருந்து அறிகுறிகளைக் கண்டறிக",
        "extract_spinner": "அறிகுறிகள் கண்டறியப்படுகின்றன...",
        "extract_ok": "{n} அறிகுறிகள் கண்டறியப்பட்டன: {items}",
        "extract_none": "குறிப்பில் பொருந்தும் அறிகுறிகள் எதுவும் இல்லை.",
        "extract_err": "அறிகுறி கண்டறிதல் தோல்வி: {err}",
        "extract_offline": "குரல் மற்றும் தானியங்கு கண்டறிதலுக்கு GROQ_API_KEY அமைக்கவும்.",
        "symptom_multi_label": "தேர்ந்தெடுத்த அறிகுறிகள்",
        "combined_heading": "அறிகுறி சார்ந்த வரிசை (அனுமானம்)",
        "col_photo_only": "படம் மட்டும்",
        "col_combined": "இணைந்தது",
        "col_matched": "பொருந்திய அறிகுறிகள்",
        "combined_caption": "புரிதலுக்காக மட்டுமே; மருத்துவ ஆலோசனைக்கு மாற்றல்ல.",
        "step3": "படி 3",
        "step3_title": "பாதுகாப்பான வழிகாட்டுதல் மற்றும் சுருக்கம்",
        "warn_multi_label": "எச்சரிக்கை அறிகுறிகள் ஏதேனும் உள்ளதா?",
        "warn_selected_alert": "எச்சரிக்கை அறிகுறிகள் தேர்ந்தெடுக்கப்பட்டுள்ளன. உடனே மருத்துவரை அணுகவும்.",
        "otc_expander": "பொதுவான வழிகாட்டுதல் சரிபார்ப்பு (விருப்பம்)",
        "otc_checkbox": "இந்த முன்மாதிரி மருந்து பரிந்துரைக்காது என்பதை அறிகிறேன்.",
        "otc_pack_caption": "பொதுவான பராமரிப்பு குறிப்புகள் மட்டுமே; மருத்துவரிடம் உறுதிப்படுத்தவும்.",
        "otc_need_symptom": "பொதுவான வழிகாட்டுதலைக் காண குறைந்தது ஒரு அறிகுறியைத் தேர்ந்தெடுக்கவும்.",
        "ai_heading": "எளிய தமிழில் AI விளக்கம்",
        "ai_need_key": "விளக்கத்திற்கு GROQ_API_KEY சேர்க்கவும்.",
        "ai_question_label": "விளக்கத்திற்கான உங்கள் கேள்வி",
        "ai_btn": "விளக்கத்தை உருவாக்கு",
        "ai_spinner": "எளிய விளக்கம் எழுதப்படுகிறது...",
        "ai_fail": "விளக்கம் தோல்வி: {err}",
        "ai_empty_reply": "தற்போது பதிலை உருவாக்க முடியவில்லை. மீண்டும் முயற்சிக்கவும்.",
        "summary_heading": "மருத்துவப் பரிசோதனை சுருக்கம்",
        "summary_btn": "சுருக்கத்தைத் தரவிறக்கு (.txt)",
        "perf_title": "மதிப்பீட்டு அளவீடுகள்",
        "perf_acc": "சோதனை துல்லியம்",
        "perf_f1": "மேக்ரோ F1",
        "perf_loss": "சோதனை இழப்பு",
        "perf_classes": "வகைகள்",
        "perf_mismatch": "ஏற்றப்பட்ட பேக்போன் ({loaded}, {hw}, {saved}) அளவீடுகளுடன் ({metrics}) மாறுபடுகிறது.",
        "perf_chart_title": "வகை வாரியான F1 மதிப்பு",
        "perf_weak_note": "குறைந்த F1 (< 0.50) வகைகளை கவனமாகப் பார்க்கவும்: {items}",
        "perf_table_exp": "முழு அளவீட்டு அட்டவணை",
        "perf_missing": "metrics.json கிடைக்கவில்லை.",
        "perf_plot_acc": "பயிற்சி மற்றும் சரிபார்ப்பு துல்லியம்",
        "perf_plot_loss": "பயிற்சி மற்றும் சரிபார்ப்பு இழப்பு",
        "perf_plot_cm": "குழப்ப அணி (Confusion Matrix)",
        "perf_plots_title": "சேமிக்கப்பட்ட வரைபடங்கள்",
        "perf_limits": "அளவுகள் ஆஃப்லைன் சோதனைத் தரவின் அடிப்படையில் அமைந்துள்ளன.",
        "about_model_title": "மாடல் விவரங்கள்",
        "about_model_body": (
            "- **மாடல் பெயர்:** {name}\n"
            "- **பேக்போன்:** {backbone}\n"
            "- **உள்ளீட்டு அளவு:** {h}×{w}\n"
            "- **அளவு:** {size:.1f} MB\n"
            "- **சேமிக்கப்பட்டது:** {saved}\n"
            "- **Keras பதிப்பு:** {keras}\n"
            "- **வகைகள் ({count}):** {classes}"
        ),
        "about_privacy_title": "தனியுரிமை மற்றும் வரம்புகள்",
        "about_privacy_body": (
            "- படங்கள் உங்கள் அமர்வில் பகுப்பாய்வுக்குப் பயன்படுத்தப்படுகின்றன.\n"
            "- அமைக்கப்பட்டால் குறிப்புகள், ஒலி மற்றும் கேள்விகள் Groq API-க்கு அனுப்பப்படும்.\n"
            "- அடையாள ஆவணங்கள் அல்லது தனிப்பட்ட விவரங்களைப் பதிவேற்ற வேண்டாம்."
        ),
    },
}

SYMPTOM_LABELS: dict[str, dict[str, str]] = {
    "itching": {"en": "Itching", "hi": "खुजली", "bn": "চুলকানি", "mr": "खाज", "ta": "அரிப்பு"},
    "ring_shaped_rash": {"en": "Ring-shaped rash", "hi": "गोल चकत्ता", "bn": "গোলাকার দাগ", "mr": "वर्तुळाकार पुरळ", "ta": "வட்டமான தடிப்பு"},
    "scaling": {"en": "Scaling / flaking", "hi": "पपड़ी उतरना", "bn": "খোসা ওঠা", "mr": "खवले पडणे", "ta": "செதில் உதிர்தல்"},
    "redness": {"en": "Redness", "hi": "लालिमा", "bn": "লালচে ভাব", "mr": "लालसरपणा", "ta": "சிவப்பு நிறம்"},
    "oozing_crusting": {"en": "Oozing / crusting", "hi": "रिसाव / पपड़ी जमना", "bn": "রস পড়া / জমাট", "mr": "स्राव / खपली", "ta": "கசிவு / மேலோடு"},
    "pain_tenderness": {"en": "Pain / tenderness", "hi": "दर्द / संवेदनशीलता", "bn": "ব্যথা / সংবেদনশীলতা", "mr": "वेदना / संवेदनशीलता", "ta": "வலி / மென்மை"},
    "sweat_aggravated": {"en": "Worse with sweat/heat", "hi": "पसीने/गर्मी से बढ़ना", "bn": "ঘাম/গরমে বাড়ে", "mr": "घामाने/उष्णतेने वाढते", "ta": "வியர்வை/வெப்பத்தால் அதிகரிப்பு"},
}

WARNING_LABELS: dict[str, dict[str, str]] = {
    "rapid_spread": {"en": "Rapidly spreading", "hi": "तेज़ी से फैलना", "bn": "দ্রুত ছড়িয়ে পড়া", "mr": "वेगाने पसरणे", "ta": "வேகமாகப் பரவுதல்"},
    "fever": {"en": "Fever or chills", "hi": "बुखार या कंपकंपी", "bn": "জ্বর বা কাঁপুনি", "mr": "ताप किंवा थंडी", "ta": "காய்ச்சல் அல்லது குளிர்"},
    "pus_drainage": {"en": "Pus or foul drainage", "hi": "मवाद या दुर्गंध", "bn": "পুঁজ বা দুর্গন্ধ", "mr": "पू किंवा दुर्गंधी", "ta": "சீழ் அல்லது துர்நாற்றம்"},
    "severe_pain": {"en": "Severe pain", "hi": "तेज़ दर्द", "bn": "তীব্র ব্যথা", "mr": "तीव्र वेदना", "ta": "கடுமையான வலி"},
    "eye_or_genital": {"en": "Near eyes, mouth, or genitals", "hi": "आँख, मुँह या जननांग के पास", "bn": "চোখ, মুখ বা যৌনাঙ্গের কাছে", "mr": "डोळे, तोंड किंवा जननेंद्रियाजवळ", "ta": "கண்கள், வாய் அல்லது பிறப்புறுப்பு அருகில்"},
}

CONDITION_NOTES: dict[str, dict[str, tuple[str, str]]] = {
    "unknown": {
        "en": ("info", "Uncertain/Normal estimate does not rule out a skin condition."),
        "hi": ("info", "अनिश्चित/सामान्य अनुमान का मतलब यह नहीं कि त्वचा की समस्या नहीं है।"),
        "bn": ("info", "অনিশ্চিত/স্বাভাবিক অনুমান মানেই ত্বকের সমস্যা নেই এমন নয়।"),
        "mr": ("info", "अनिश्चित/सामान्य अंदाज म्हणजे त्वचेची समस्या नाही असे नाही."),
        "ta": ("info", "உறுதியற்ற/இயல்பான மதிப்பீடு தோல் பிரச்சனை இல்லை என்று அர்த்தமல்ல."),
    },
}

QUICK_QUESTIONS: dict[str, list[str]] = {
    "en": [
        "What could these top matches generally mean?",
        "What gentle daily care is safe while waiting for a doctor?",
        "Which signs mean I should visit a clinic today?",
        "What questions should I ask a dermatologist?",
    ],
    "hi": [
        "इन संभावित स्थितियों का सामान्य अर्थ क्या है?",
        "डॉक्टर को दिखाने से पहले सामान्य देखभाल क्या हो सकती है?",
        "किन लक्षणों में आज ही डॉक्टर को दिखाना चाहिए?",
        "त्वचा विशेषज्ञ से मुझे क्या सवाल पूछने चाहिए?",
    ],
    "bn": [
        "এই সম্ভাব্য অবস্থাগুলোর সাধারণ অর্থ কী?",
        "চিকিৎসক দেখানোর আগে সাধারণ যত্ন কী হতে পারে?",
        "কোন লক্ষণগুলোতে আজই চিকিৎসক দেখানো উচিত?",
        "চর্মরোগ বিশেষজ্ঞকে কী প্রশ্ন করা উচিত?",
    ],
    "mr": [
        "या संभाव्य स्थितींचा सर्वसाधारण अर्थ काय आहे?",
        "डॉक्टरांना भेटण्यापूर्वी कोणती काळजी घेता येईल?",
        "कोणत्या लक्षणांमध्ये आजच दवाखान्यात जावे?",
        "त्वचारोग तज्ज्ञांना कोणते प्रश्न विचारावेत?",
    ],
    "ta": [
        "இந்த சாத்தியமான நிலைகளின் பொதுவான அர்த்தம் என்ன?",
        "மருத்துவரைப் பார்க்கும் முன் பொதுவான பராமரிப்பு என்ன?",
        "எந்த அறிகுறிகளில் இன்றே மருத்துவரைக் காண வேண்டும்?",
        "தோல் மருத்துவரிடம் நான் என்ன கேள்விகள் கேட்க வேண்டும்?",
    ],
}


def t(lang: str, key: str, **kwargs: Any) -> str:
    """Translate key with safe fallback to English and raw key."""
    template = (
        TRANSLATIONS.get(lang, {}).get(key)
        or TRANSLATIONS["en"].get(key)
        or key
    )
    if not kwargs:
        return template
    try:
        return template.format(**kwargs)
    except (KeyError, ValueError):
        return template


def symptom_label(symptom_id: str, lang: str) -> str:
    entry = SYMPTOM_LABELS.get(symptom_id, {})
    return entry.get(lang) or entry.get("en") or symptom_id.replace("_", " ").title()


def warning_label(warning_id: str, lang: str) -> str:
    entry = WARNING_LABELS.get(warning_id, {})
    return entry.get(lang) or entry.get("en") or warning_id.replace("_", " ").title()


def condition_note(class_id: str, lang: str) -> tuple[str, str] | None:
    entry = CONDITION_NOTES.get(class_id)
    if not entry:
        return None
    return entry.get(lang) or entry.get("en")


def quick_questions(lang: str) -> list[str]:
    return QUICK_QUESTIONS.get(lang) or QUICK_QUESTIONS["en"]
