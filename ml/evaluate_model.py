# AI-assisted: written with the help of an AI assistant (Claude). See CONTRIBUTIONS.md.
#
# Tests the trained model on the test part (photos it never saw in training).
#
# Run train_model.py first, then from the project folder:
#     python ml/evaluate_model.py
#
# Prints and saves to ml/results/evaluation.txt:
#   - test accuracy
#   - accuracy for every class
#   - confusion matrix (row = real class, column = predicted class)
#   - the pairs of classes the model mixes up most
# At the end it also checks one test picture at its original size, the same
# way the app will send it (Pillow RGB picture, not resized).

import json
import os

import numpy as np
import tensorflow as tf
from PIL import Image

ML_FOLDER = os.path.dirname(os.path.abspath(__file__))
TEST_FOLDER = os.path.join(ML_FOLDER, "data", "split", "test")
MODEL_FOLDER = os.path.join(ML_FOLDER, "model")
RESULTS_FOLDER = os.path.join(ML_FOLDER, "results")
IMAGE_SIZE = 224


def predict_all(model, test_data):
    """Return two lists: the real class numbers and the predicted ones."""
    real = []
    predicted = []
    for images, labels in test_data:
        scores = model.predict(images, verbose=0)
        real.extend(labels.numpy().tolist())
        predicted.extend(np.argmax(scores, axis=1).tolist())
    return real, predicted


def make_report(labels, real, predicted):
    """Return the report as a list of text lines."""
    n = len(labels)
    matrix = np.zeros((n, n), dtype=int)
    for i in range(len(real)):
        matrix[real[i]][predicted[i]] += 1

    lines = []
    correct = int(np.trace(matrix))
    lines.append("Test accuracy: " + str(correct) + " / " + str(len(real))
                 + " = " + str(round(correct / len(real), 3)))
    lines.append("")

    lines.append("Accuracy for every class:")
    for i in range(n):
        total = int(matrix[i].sum())
        right = int(matrix[i][i])
        lines.append("  " + labels[i].ljust(14) + str(right) + " / " + str(total)
                     + " = " + str(round(right / total, 3)))
    lines.append("")

    lines.append("Confusion matrix (row = real, column = predicted):")
    header = " " * 14
    for label in labels:
        header += label[:6].rjust(7)
    lines.append(header)
    for i in range(n):
        row = labels[i].ljust(14)
        for j in range(n):
            row += str(matrix[i][j]).rjust(7)
        lines.append(row)
    lines.append("")

    lines.append("Most common mistakes (real -> predicted):")
    mistakes = []
    for i in range(n):
        for j in range(n):
            if i != j and matrix[i][j] > 0:
                mistakes.append((int(matrix[i][j]), labels[i], labels[j]))
    mistakes.sort(reverse=True)
    for count, real_label, predicted_label in mistakes[:5]:
        lines.append("  " + real_label + " -> " + predicted_label + ": " + str(count))
    return lines


def check_one_picture(model, labels):
    """Predict one test picture at its original size, like the app does."""
    folder = os.path.join(TEST_FOLDER, labels[0].replace(" ", "_"))
    file = sorted(os.listdir(folder))[0]
    picture = Image.open(os.path.join(folder, file)).convert("RGB")

    array = np.asarray(picture, dtype="float32")   # height x width x 3, 0 to 255
    batch = np.expand_dims(array, axis=0)            # 1 x height x width x 3
    scores = model.predict(batch, verbose=0)[0]
    best = int(np.argmax(scores))
    return ("One picture check: " + file + " (" + str(picture.size[0]) + " x "
            + str(picture.size[1]) + "), real " + labels[0] + ", predicted "
            + labels[best] + " with confidence " + str(round(float(scores[best]), 3)))


def main():
    model = tf.keras.models.load_model(os.path.join(MODEL_FOLDER, "model.keras"))
    with open(os.path.join(MODEL_FOLDER, "class_names.json"), encoding="utf-8") as f:
        labels = json.load(f)

    test_data = tf.keras.utils.image_dataset_from_directory(
        TEST_FOLDER,
        image_size=(IMAGE_SIZE, IMAGE_SIZE),
        batch_size=32,
        label_mode="int",
        shuffle=False,
    )
    folder_labels = []
    for name in test_data.class_names:
        folder_labels.append(name.replace("_", " "))
    if folder_labels != labels:
        raise ValueError("test folders do not match class_names.json")

    real, predicted = predict_all(model, test_data)
    lines = make_report(labels, real, predicted)
    lines.append("")
    lines.append(check_one_picture(model, labels))

    os.makedirs(RESULTS_FOLDER, exist_ok=True)
    with open(os.path.join(RESULTS_FOLDER, "evaluation.txt"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print("\n".join(lines))
    print("Saved to", os.path.join(RESULTS_FOLDER, "evaluation.txt"))


if __name__ == "__main__":
    main()
