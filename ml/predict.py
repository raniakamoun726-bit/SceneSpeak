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

# Load the trained model once instead of loading it
# every time the user selects an object.
model = tf.keras.models.load_model(
    MODEL_PATH, compile=False
)

# Load the labels in the exact order used during training.
with open(CLASS_NAMES_PATH, "r", encoding="utf-8") as file:
    class_names = json.load(file)

def predict_object(cropped_image):
    # Convert the image into a NumPy array.
    image_array = np.asarray(cropped_image, dtype="float32")

    # Add a batch dimension for TensorFlow.
    image_array = np.expand_dims(image_array, axis=0)

    # Get prediction scores from the trained model.
    predictions = model.predict(image_array, verbose=0)[0]

    # Find the class with the highest prediction score.
    class_index = np.argmax(predictions)

    label = class_names[class_index]
    confidence = float(predictions[class_index])

    return label, confidence