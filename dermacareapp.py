"""
DermaCare AI - Streamlit app
============================
Skin-condition classifier (EfficientNetB0 transfer learning, 16 classes).

Run:
    pip install -r requirements.txt
    streamlit run app.py

Put the trained files next to this script (created by the notebook):
    skin.keras            (final model)  - or best_skin_model.keras
    classes.json          (class names in training order)

EDUCATIONAL PROTOTYPE - NOT A MEDICAL DEVICE. Do not use for diagnosis.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from PIL import Image, ImageOps

# --------------------------------------------------------------------------
# Config
# --------------------------------------------------------------------------
IMG_SIZE = (224, 224)                       # same as the notebook
BASE_DIR = Path(__file__).resolve().parent
MODEL_CANDIDATES = ["skin.keras", "best_skin_model.keras"]
CLASSES_FILE = "classes.json"

# Fallback if classes.json is missing (alphabetical = order used by Keras)
DEFAULT_CLASSES = ['Acne', 'Actinic_Keratosis', 'Benign_tumors', 'Candidiasis', 'DrugEruption', 'Eczema', 'Infestations_Bites', 'Lichen', 'Lupus', 'Moles', 'Psoriasis', 'Sun_Sunlight_Damage', 'Tinea', 'Unknown_Normal', 'Vasculitis', 'Vitiligo']

st.set_page_config(page_title="DermaCare AI", page_icon="🩺", layout="wide")


def pretty(name: str) -> str:
    return name.replace("_", " ")


# --------------------------------------------------------------------------
# Model + inference helpers
# --------------------------------------------------------------------------
@st.cache_resource(show_spinner="Loading model...")
def load_model_and_classes(model_override: str = ""):
    """Load the Keras model and class names once per session."""
    import tensorflow as tf  # imported here so the page renders quickly

    candidates = [model_override] if model_override else MODEL_CANDIDATES
    model_path = None
    for c in candidates:
        p = Path(c)
        p = p if p.is_absolute() else BASE_DIR / p
        if p.exists():
            model_path = p
            break
    if model_path is None:
        return None, None, None

    model = tf.keras.models.load_model(model_path)

    cls_path = BASE_DIR / CLASSES_FILE
    classes = json.loads(cls_path.read_text()) if cls_path.exists() else DEFAULT_CLASSES
    return model, classes, model_path.name


def preprocess(img: Image.Image) -> np.ndarray:
    """PIL image -> (1, 224, 224, 3) float32, 0-255 range.

    EfficientNetB0 in Keras has its own input normalisation, so pixels are NOT
    divided by 255. Resizing uses tf.image.resize (bilinear), the same method
    image_dataset_from_directory used when the model was trained.
    """
    import tensorflow as tf

    img = ImageOps.exif_transpose(img).convert("RGB")     # fix phone rotation, drop alpha
    arr = np.asarray(img, dtype="float32")
    arr = tf.image.resize(arr, IMG_SIZE, method="bilinear").numpy()
    return np.expand_dims(arr, axis=0)


def predict(model, classes, img: Image.Image, top_k: int = 3) -> pd.DataFrame:
    probs = model.predict(preprocess(img), verbose=0)[0]
    order = np.argsort(probs)[::-1][:top_k]
    return pd.DataFrame(
        {"Condition": [pretty(classes[i]) for i in order],
         "Probability": [float(probs[i]) for i in order]}
    )


# --------------------------------------------------------------------------
# Results from the notebook (test set: 1,211 images)
# --------------------------------------------------------------------------
CLASS_ORDER = ['Acne', 'Actinic_Keratosis', 'Benign_tumors', 'Candidiasis', 'DrugEruption', 'Eczema', 'Infestations_Bites', 'Lichen', 'Lupus', 'Moles', 'Psoriasis', 'Sun_Sunlight_Damage', 'Tinea', 'Unknown_Normal', 'Vasculitis', 'Vitiligo']
# precision, recall, f1, support  (classification_report on the test set)
REPORT = {'Acne': [0.75, 0.7846, 0.7669, 65], 'Actinic_Keratosis': [0.7143, 0.4819, 0.5755, 83], 'Benign_tumors': [0.4634, 0.6281, 0.5333, 121], 'Candidiasis': [0.5455, 0.4444, 0.4898, 27], 'DrugEruption': [0.7674, 0.541, 0.6346, 61], 'Eczema': [0.5738, 0.625, 0.5983, 112], 'Infestations_Bites': [0.4324, 0.2667, 0.3299, 60], 'Lichen': [0.5227, 0.377, 0.4381, 61], 'Lupus': [0.2683, 0.3235, 0.2933, 34], 'Moles': [0.4561, 0.65, 0.5361, 40], 'Psoriasis': [0.5269, 0.5568, 0.5414, 88], 'Sun_Sunlight_Damage': [0.4, 0.3529, 0.375, 34], 'Tinea': [0.4425, 0.4902, 0.4651, 102], 'Unknown_Normal': [0.9891, 0.9577, 0.9731, 189], 'Vasculitis': [0.4394, 0.5577, 0.4915, 52], 'Vitiligo': [0.875, 0.7683, 0.8182, 82]}
CONFUSION = np.array([[51, 1, 7, 0, 0, 1, 1, 0, 2, 1, 0, 0, 1, 0, 0, 0], [7, 40, 6, 0, 5, 3, 1, 1, 7, 0, 2, 6, 2, 0, 2, 1], [1, 2, 76, 0, 0, 4, 3, 3, 1, 12, 5, 3, 8, 0, 3, 0], [0, 0, 2, 12, 0, 1, 1, 2, 0, 0, 2, 0, 7, 0, 0, 0], [0, 4, 3, 0, 33, 1, 1, 1, 2, 1, 1, 2, 6, 0, 3, 3], [3, 0, 7, 0, 0, 70, 1, 3, 2, 1, 12, 0, 8, 0, 5, 0], [0, 0, 15, 0, 1, 8, 16, 1, 5, 4, 1, 0, 7, 0, 2, 0], [0, 1, 7, 2, 1, 3, 6, 23, 2, 2, 3, 0, 6, 0, 5, 0], [2, 2, 3, 1, 0, 0, 0, 4, 11, 2, 5, 1, 3, 0, 0, 0], [0, 0, 10, 0, 0, 1, 0, 1, 0, 26, 1, 1, 0, 0, 0, 0], [1, 2, 4, 2, 0, 10, 1, 0, 1, 1, 49, 1, 8, 0, 8, 0], [1, 2, 5, 0, 0, 3, 0, 2, 0, 4, 1, 12, 1, 0, 3, 0], [1, 1, 9, 5, 0, 12, 5, 1, 2, 2, 7, 4, 50, 0, 3, 0], [0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 181, 0, 5], [0, 0, 7, 0, 1, 4, 0, 0, 1, 1, 3, 0, 6, 0, 29, 0], [1, 1, 3, 0, 1, 1, 1, 1, 4, 0, 1, 0, 0, 2, 3, 63]])               # rows = true, cols = predicted
HISTORY = {                                 # 30 epochs: 15 frozen + 15 fine-tuning
    "Training accuracy": [0.3964, 0.5103, 0.5475, 0.5784, 0.5984, 0.6171, 0.6283, 0.6396, 0.6455, 0.6535, 0.6601, 0.6612, 0.677, 0.6817, 0.7004, 0.7053, 0.7175, 0.7271, 0.7315, 0.7453, 0.7539, 0.7597, 0.7728, 0.773, 0.7874, 0.783, 0.8005, 0.8036, 0.8077, 0.815],
    "Validation accuracy": [0.7566, 0.7745, 0.7777, 0.798, 0.804, 0.8104, 0.8297, 0.827, 0.8325, 0.8297, 0.827, 0.8532, 0.8242, 0.8426, 0.8293, 0.8417, 0.8463, 0.8445, 0.8491, 0.8569, 0.8532, 0.8569, 0.8615, 0.8601, 0.8707, 0.8702, 0.8725, 0.873, 0.8725, 0.8776],
    "Training loss": [1.9998, 1.6228, 1.4905, 1.4006, 1.3338, 1.2678, 1.2336, 1.1816, 1.1614, 1.14, 1.1026, 1.0905, 1.0541, 1.0327, 0.9754, 0.9383, 0.8933, 0.8606, 0.8298, 0.8022, 0.769, 0.7492, 0.7167, 0.6974, 0.6686, 0.6575, 0.6253, 0.6036, 0.5902, 0.572],
    "Validation loss": [1.0114, 0.8897, 0.8072, 0.7277, 0.6931, 0.6607, 0.6254, 0.6021, 0.5793, 0.5759, 0.5847, 0.5203, 0.5865, 0.555, 0.5777, 0.5569, 0.5477, 0.545, 0.5268, 0.5044, 0.4984, 0.4934, 0.4771, 0.48, 0.4495, 0.4486, 0.4308, 0.4299, 0.437, 0.4307],
}
TEST_ACC, TEST_LOSS, MACRO_F1, VAL_ACC = 0.6127, 1.4784, 0.5538, 0.8776

DISCLAIMER = (
    "**Educational prototype - not a medical device.** This tool cannot diagnose "
    "any condition. Please see a qualified dermatologist for any skin concern."
)


# --------------------------------------------------------------------------
# Sidebar
# --------------------------------------------------------------------------
with st.sidebar:
    st.title("🩺 DermaCare AI")
    st.caption("Skin-condition classifier - EfficientNetB0, 16 classes")
    st.divider()
    top_k = st.slider("Predictions to show", 1, 5, 3)
    threshold = st.slider("Low-confidence warning below", 0.0, 1.0, 0.50, 0.05,
                          format="%.2f")
    model_override = st.text_input("Model file (optional)", value="",
                                   placeholder="skin.keras",
                                   help="Leave empty to auto-detect skin.keras / best_skin_model.keras")
    st.divider()
    st.warning(DISCLAIMER)

model, classes, model_name = load_model_and_classes(model_override.strip())

tab_predict, tab_perf, tab_about = st.tabs(["🔍 Predict", "📊 Model performance", "ℹ️ About"])

# --------------------------------------------------------------------------
# Tab 1 - Predict
# --------------------------------------------------------------------------
with tab_predict:
    st.header("Classify a skin photo")
    if model is None:
        st.error(
            "Model file not found. Copy **skin.keras** (or **best_skin_model.keras**) "
            "and **classes.json** from the notebook into the same folder as `app.py`, "
            "then refresh."
        )
        st.stop()
    st.caption(f"Loaded `{model_name}` - {len(classes)} classes")

    source = st.radio("Image source", ["Upload a file", "Use camera"], horizontal=True)
    if source == "Upload a file":
        file = st.file_uploader("Choose a JPG / PNG / WEBP image", type=["jpg", "jpeg", "png", "webp"])
    else:
        file = st.camera_input("Take a photo")

    if file is None:
        st.info("Add an image to get a prediction. A clear, well-lit close-up of the affected area works best.")
    else:
        try:
            image = Image.open(file)
            image.load()
        except Exception:
            st.error("That file could not be read as an image. Please try another one.")
            st.stop()

        left, right = st.columns([1, 1], gap="large")
        with left:
            st.image(image, caption="Your image", width="stretch")
        with right:
            with st.spinner("Analysing..."):
                result = predict(model, classes, image, top_k)
            best = result.iloc[0]
            st.subheader(best["Condition"])
            st.metric("Confidence", f"{best['Probability'] * 100:.1f}%")
            if best["Probability"] < threshold:
                st.warning("Low confidence - the model is unsure about this image. "
                           "Treat the result with extra caution.")
            chart_df = result.set_index("Condition")
            st.bar_chart(chart_df, horizontal=True)
            show = result.copy()
            show["Probability"] = (show["Probability"] * 100).round(2).astype(str) + "%"
            st.dataframe(show, hide_index=True)
        st.info(DISCLAIMER)

# --------------------------------------------------------------------------
# Tab 2 - Model performance
# --------------------------------------------------------------------------
with tab_perf:
    st.header("How well does the model work?")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Test accuracy", f"{TEST_ACC * 100:.2f}%")
    c2.metric("Macro F1", f"{MACRO_F1:.3f}")
    c3.metric("Validation accuracy", f"{VAL_ACC * 100:.2f}%")
    c4.metric("Test loss", f"{TEST_LOSS:.3f}")
    st.caption("Test set: 1,211 unseen images, 16 classes. Random guessing would give 6.25%. "
               "Validation accuracy is about 26 points higher than test accuracy - a sign the "
               "validation score is optimistic (possible near-duplicate images between the "
               "training and validation splits).")

    st.subheader("Training history")
    epochs = list(range(1, 31))
    a, b = st.columns(2)
    a.caption("Accuracy (fine-tuning starts at epoch 16)")
    a.line_chart(pd.DataFrame({k: HISTORY[k] for k in ("Training accuracy", "Validation accuracy")}, index=epochs))
    b.caption("Loss")
    b.line_chart(pd.DataFrame({k: HISTORY[k] for k in ("Training loss", "Validation loss")}, index=epochs))

    st.subheader("Per-class results (test set)")
    rep = pd.DataFrame(
        [(pretty(c), *REPORT[c]) for c in CLASS_ORDER],
        columns=["Class", "Precision", "Recall", "F1-score", "Support"],
    ).sort_values("F1-score", ascending=False)
    st.dataframe(
        rep, hide_index=True,
        column_config={
            "Precision": st.column_config.ProgressColumn(format="%.3f", min_value=0.0, max_value=1.0),
            "Recall": st.column_config.ProgressColumn(format="%.3f", min_value=0.0, max_value=1.0),
            "F1-score": st.column_config.ProgressColumn(format="%.3f", min_value=0.0, max_value=1.0),
        },
    )

    st.subheader("Confusion matrix")
    normalise = st.toggle("Show row-normalised (recall per true class)", value=False)
    cm = CONFUSION / CONFUSION.sum(axis=1, keepdims=True) if normalise else CONFUSION
    fig, ax = plt.subplots(figsize=(9, 7.5))
    im = ax.imshow(cm, cmap="Blues")
    labels = [pretty(c) for c in CLASS_ORDER]
    ax.set_xticks(range(len(labels)), labels, rotation=90, fontsize=8)
    ax.set_yticks(range(len(labels)), labels, fontsize=8)
    ax.set_xlabel("Predicted label")
    ax.set_ylabel("True label")
    thresh = cm.max() * 0.55
    for i in range(cm.shape[0]):
        for j in range(cm.shape[1]):
            txt = f"{cm[i, j]:.2f}" if normalise else f"{int(cm[i, j])}"
            ax.text(j, i, txt, ha="center", va="center", fontsize=6.5,
                    color="white" if cm[i, j] > thresh else "black")
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

# --------------------------------------------------------------------------
# Tab 3 - About
# --------------------------------------------------------------------------
with tab_about:
    st.header("About DermaCare AI")
    st.markdown(
        """
**What it does** - classifies a skin photograph into one of 16 categories:
""" + ", ".join(pretty(c) for c in CLASS_ORDER) + """.

**How it was built** (see the training notebook)
1. Data: 10,869 training-folder images (80% train / 20% validation) and 1,211 held-out test images, resized to 224 x 224.
2. Class weights (0.41 to 2.63) to handle class imbalance.
3. Augmentation: horizontal flip, rotation, zoom, translation, contrast (training only).
4. Model: EfficientNetB0 (ImageNet) + global average pooling + batch norm + dropout 0.40 + softmax.
5. Training: stage 1 with a frozen backbone (lr 1e-3, 15 epochs), stage 2 fine-tuning the last 40 layers (lr 1e-5, 15 epochs), with checkpointing, early stopping and LR reduction.
6. Evaluation on the held-out test set: **61.27% accuracy, macro F1 0.554**.

**Known limitations** - look-alike classes (Eczema / Psoriasis / Tinea, Benign tumors / Moles) are often confused;
rare classes such as Lupus have few examples; and image sources and skin-tone diversity of the dataset are not documented.
"""
    )
    st.error(DISCLAIMER)
