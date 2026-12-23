"""Pure helper utilities for DermaCare AI.

Kept free of heavy runtime imports (TensorFlow, Streamlit, Groq) so core
logic can be unit-tested quickly in any environment.
"""
from __future__ import annotations

import io
import json
import math
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable, Sequence

from PIL import Image, ImageOps

# Friendly display labels keyed by canonical classes.json IDs.
DISPLAY_NAMES: dict[str, str] = {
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
}


def format_class_name(class_id: str) -> str:
    """Convert a canonical class ID from classes.json into a readable label."""
    if class_id in DISPLAY_NAMES:
        return DISPLAY_NAMES[class_id]
    return class_id.replace("_", " ").strip()


def load_image_from_bytes(raw_bytes: bytes) -> Image.Image:
    """Open uploaded image bytes, apply EXIF orientation, and convert to RGB."""
    image = Image.open(io.BytesIO(raw_bytes))
    return ImageOps.exif_transpose(image).convert("RGB")


def assess_image_quality(
    image: Image.Image,
    min_side: int = 160,
    dark_threshold: float = 45.0,
    bright_threshold: float = 220.0,
    blur_threshold: float = 40.0,
) -> dict:
    """Check basic photo quality heuristics before classification.

    Returns a dictionary with computed stats and a list of user-friendly
    warnings (empty when photo quality looks reasonable).
    """
    import numpy as np

    width, height = image.size
    gray = np.asarray(image.convert("L"), dtype=np.float32)

    # Resize large images solely for consistent sharpness estimation.
    max_dim = max(width, height)
    if max_dim > 512:
        scale = 512.0 / max_dim
        small = image.convert("L").resize(
            (max(int(width * scale), 1), max(int(height * scale), 1))
        )
        gray_lap = np.asarray(small, dtype=np.float32)
    else:
        gray_lap = gray

    brightness = float(gray.mean())
    contrast = float(gray.std())

    # 2D discrete Laplacian variance as a fast blur proxy (no OpenCV required).
    if gray_lap.shape[0] >= 3 and gray_lap.shape[1] >= 3:
        lap = (
            -4.0 * gray_lap[1:-1, 1:-1]
            + gray_lap[:-2, 1:-1]
            + gray_lap[2:, 1:-1]
            + gray_lap[1:-1, :-2]
            + gray_lap[1:-1, 2:]
        )
        sharpness = float(lap.var())
    else:
        sharpness = 0.0

    warnings: list[str] = []
    if min(width, height) < min_side:
        warnings.append(
            f"Low resolution ({width}×{height}px). Try taking a closer, clearer photo."
        )
    if brightness < dark_threshold:
        warnings.append(
            "Photo looks quite dark. Move into bright, indirect natural light."
        )
    elif brightness > bright_threshold:
        warnings.append(
            "Photo looks overexposed or washed out. Avoid direct flash glare."
        )
    if contrast < 18.0:
        warnings.append(
            "Very low contrast detected. Ensure the skin area is clearly visible against lighting."
        )
    if sharpness < blur_threshold:
        warnings.append(
            "Photo may be blurry or out of focus. Hold steady and tap to focus before capturing."
        )

    return {
        "width": width,
        "height": height,
        "brightness": round(brightness, 1),
        "contrast": round(contrast, 1),
        "sharpness": round(sharpness, 1),
        "warnings": warnings,
    }


def prediction_uncertainty(probs: Sequence[float]) -> dict:
    """Compute normalized Shannon entropy and top-2 margin for OOD/ambiguity checks."""
    values = [max(float(v), 0.0) for v in probs]
    total = sum(values)
    if total <= 0.0 or len(values) < 2:
        return {"entropy_ratio": 1.0, "top_margin": 0.0, "is_uncertain": True}

    normed = [max(v / total, 1e-12) for v in values]
    entropy = -sum(p * math.log(p) for p in normed)
    max_entropy = math.log(len(normed))
    entropy_ratio = entropy / max_entropy if max_entropy > 0 else 1.0

    sorted_p = sorted(normed, reverse=True)
    top_margin = sorted_p[0] - sorted_p[1]
    is_uncertain = entropy_ratio > 0.65 or top_margin < 0.15

    return {
        "entropy_ratio": round(entropy_ratio, 3),
        "top_margin": round(top_margin, 3),
        "is_uncertain": is_uncertain,
    }


def inspect_keras_archive(model_path: str | Path) -> dict:
    """Read metadata and layer architecture from a .keras zip archive without TF."""
    path = Path(model_path)
    info: dict = {
        "exists": path.exists(),
        "size_mb": round(path.stat().st_size / (1024 * 1024), 2) if path.exists() else 0.0,
        "keras_version": "unknown",
        "date_saved": "unknown",
        "model_name": "unknown",
        "backbone": "unknown",
        "input_shape": None,
        "num_classes": None,
    }
    if not path.exists():
        return info

    try:
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            if "metadata.json" in names:
                meta = json.loads(z.read("metadata.json").decode("utf-8"))
                info["keras_version"] = meta.get("keras_version", "unknown")
                info["date_saved"] = meta.get("date_saved", "unknown")
            if "config.json" in names:
                cfg = json.loads(z.read("config.json").decode("utf-8"))
                top_cfg = cfg.get("config", {})
                info["model_name"] = top_cfg.get("name", "unknown")
                for layer in top_cfg.get("layers", []):
                    cls = layer.get("class_name")
                    lc = layer.get("config", {})
                    if cls == "InputLayer":
                        shape = lc.get("batch_shape") or lc.get("batch_input_shape")
                        if shape and len(shape) == 4:
                            info["input_shape"] = tuple(shape[1:3])
                    elif cls == "Functional":
                        info["backbone"] = lc.get("name", "unknown")
                    elif cls == "Dense" and lc.get("name") == "predictions":
                        info["num_classes"] = lc.get("units")
    except (zipfile.BadZipFile, json.JSONDecodeError, KeyError, OSError):
        pass

    return info


def build_summary_text(
    photo_results: Sequence[tuple[str, float]],
    combined_results: Sequence[tuple[str, float]] | None,
    symptoms: Iterable[str],
    warning_signs: Iterable[str],
    notes: str = "",
    ai_explanation: str = "",
    disclaimer: str = "",
) -> str:
    """Create a plain-text summary suitable for downloading and sharing with a doctor."""
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "DermaCare AI — Educational Visit Summary",
        f"Generated: {timestamp}",
        "=" * 48,
    ]
    if disclaimer:
        lines.extend(["", f"NOTE: {disclaimer}"])

    lines.extend(["", "Photo-Only Top Estimates:"])
    for cid, prob in photo_results:
        lines.append(f"  - {format_class_name(cid)}: {prob:.1%}")

    sym_list = list(symptoms)
    if sym_list:
        lines.extend(["", "Reported Symptoms:", f"  {', '.join(sym_list)}"])

    if combined_results:
        lines.extend(["", "Combined Photo + Symptom Ranking (heuristic estimate):"])
        for cid, score in combined_results:
            lines.append(f"  - {format_class_name(cid)}: {score:.1%}")

    warn_list = list(warning_signs)
    if warn_list:
        lines.extend(["", "Reported Warning Signs:", f"  {', '.join(warn_list)}"])

    if notes.strip():
        lines.extend(["", "Personal Notes / Timeline:", f"  {notes.strip()}"])

    if ai_explanation.strip():
        lines.extend(["", "AI Educational Explanation:", ai_explanation.strip()])

    lines.extend([
        "",
        "Questions you may want to ask a dermatologist:",
        "  1. Could this be something other than the conditions listed above?",
        "  2. What tests or close-up checks (such as dermoscopy) are recommended?",
        "  3. What skin care or treatments are safe for my skin type and history?",
        "  4. What changes should prompt an earlier follow-up?",
    ])
    return "\n".join(lines) + "\n"
