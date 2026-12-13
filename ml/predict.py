# SceneSpeak - Object Prediction Module
# Responsible member: Rania

import json
from pathlib import Path

import numpy as np
import tensorflow as tf

# Locate the model folder relative to this Python file.
MODEL_DIR = Path(__file__).resolve().parent / "model"

MODEL_PATH = MODEL_DIR / "model.keras"
CLASS_NAMES_PATH = MODEL_DIR / "class_names.json"

# Check that the required model files exist.
if not MODEL_PATH.is_file():
    raise FileNotFoundError("The trained model file is missing.")

if not CLASS_NAMES_PATH.is_file():
    raise FileNotFoundError("The class names file is missing.")

# Load the trained model once instead of loading it
# every time the user selects an object.
model = tf.keras.models.load_model(
    MODEL_PATH, compile=False
)

# Load the labels in the exact order used during training.
with open(CLASS_NAMES_PATH, "r", encoding="utf-8") as file:
    class_names = json.load(file)

# Check that the model outputs match the number of class names.
number_of_outputs = model.output_shape[-1]

if number_of_outputs != len(class_names):
    raise ValueError("Model outputs and class names do not match.")

# Validate and prepare the image for TensorFlow.
def prepare_image(cropped_image):

    if cropped_image is None:
        raise ValueError("No image was provided.")

    image_array = np.asarray(cropped_image, dtype="float32")

    if image_array.size == 0:
        raise ValueError("The image is empty.")

    if image_array.ndim != 3:
        raise ValueError("Invalid image dimensions.")

    if image_array.shape[2] != 3:
        raise ValueError("The image must contain three RGB channels.")

    return np.expand_dims(image_array, axis=0)


# Predict the selected object.
def predict_object(cropped_image):

    image_array = prepare_image(cropped_image)

    # Get prediction scores from the trained model.
    predictions = model.predict(image_array, verbose=0)[0]

    # Find the class with the highest prediction score.
    class_index = np.argmax(predictions)

    label = class_names[class_index]
    confidence = float(predictions[class_index])

    return label, confidence