"""
model_adapter.py - connects the server to the TensorFlow model.

The model is built by Diyor and Yassin (see ml/README.md). The agreed
interface in INTEGRATION.md is:

    predict_object(cropped_image)  ->  label   or   (label, confidence)

When a file ml/predict.py with that function exists, it is used
automatically. Until then, predict() returns a temporary prediction
(TEMPORARY_LABEL, "laptop") marked placeholder=True, so the rest of the app
can be tested. The user can always change the label on screen.

If the team decides on a different input format, change only
_to_model_input() below.
"""

import io

from communication.phrases import normalize_label

try:
    from ml.predict import predict_object  # added by the ML team later
except ImportError:
    predict_object = None

# Answer used until the TensorFlow model is ready
TEMPORARY_LABEL = "laptop"


def is_connected():
    """True when the real model is available."""
    return predict_object is not None


def _to_model_input(image_bytes):
    """Turn the uploaded JPEG bytes into what the model expects.

    Current choice: a Pillow RGB image (easy to resize and convert to a
    NumPy array for TensorFlow). Change this one function if needed.
    """
    from PIL import Image  # imported here so Pillow is only needed with the model

    return Image.open(io.BytesIO(image_bytes)).convert("RGB")


def predict(image_bytes):
    """Return {"label": str | None, "confidence": float | None, "placeholder": bool}."""
    if predict_object is None:
        return {"label": TEMPORARY_LABEL, "confidence": None, "placeholder": True}

    result = predict_object(_to_model_input(image_bytes))

    # Accept "laptop", ("laptop", 0.91) or {"label": "laptop", "confidence": 0.91}
    if isinstance(result, dict):
        label, confidence = result.get("label"), result.get("confidence")
    elif isinstance(result, (tuple, list)):
        label = result[0]
        confidence = result[1] if len(result) > 1 else None
    else:
        label, confidence = result, None

    return {
        "label": normalize_label(label) or None,
        "confidence": float(confidence) if confidence is not None else None,
        "placeholder": False,
    }
