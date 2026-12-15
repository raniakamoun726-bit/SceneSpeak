# Tests the trained model on our own phone photos.
#
# Put the photos in ml/data/my_photos/<label>/, one folder per label, for
# example ml/data/my_photos/laptop/ and ml/data/my_photos/mobile_phone/.
# The folder name is the real label, with _ instead of a space.
#
# Run train_model.py first, then from the project folder:
#     python ml/test_own_photos.py
#
# You can also give another folder with the same layout, for example:
#     python ml/test_own_photos.py ml/data/web_photos
#
# For every photo it prints the real label, the predicted label and the
# confidence. At the end it prints the accuracy and saves all results to
# ml/results/<folder name>.csv. For the default folder my_photos the file
# is ml/results/own_photos.csv, for web_photos it is ml/results/web_photos.csv.
#
# Each photo is passed at its full size, the same way the app does it.
# Resizing to 224 x 224 happens inside the model.

import csv
import json
import os
import sys

import numpy as np
import tensorflow as tf
from PIL import Image, ImageOps

ML_FOLDER = os.path.dirname(os.path.abspath(__file__))
DEFAULT_FOLDER = os.path.join(ML_FOLDER, "data", "my_photos")
MODEL_FOLDER = os.path.join(ML_FOLDER, "model")
RESULTS_FOLDER = os.path.join(ML_FOLDER, "results")
PHOTO_ENDINGS = (".jpg", ".jpeg", ".png")


def load_photo(path):
    """Open a photo, turn it the right way up and return it as RGB."""
    picture = Image.open(path)
    # Phones often save the photo sideways and only write the rotation in
    # the EXIF data. exif_transpose turns the pixels the way the phone shows it.
    picture = ImageOps.exif_transpose(picture)
    return picture.convert("RGB")


def predict_photo(model, picture):
    """Return the class number and the confidence for one picture."""
    array = np.asarray(picture, dtype="float32")   # height x width x 3, 0 to 255
    batch = np.expand_dims(array, 0)                 # 1 x height x width x 3
    scores = model.predict(batch, verbose=0)[0]
    best = int(np.argmax(scores))
    return best, float(scores[best])


def csv_name(photos_folder):
    """Return the CSV file name for a photo folder."""
    name = os.path.basename(os.path.normpath(photos_folder))
    if name == "my_photos":
        return "own_photos.csv"
    return name + ".csv"


def main():
    # The photo folder can be given on the command line. Default: my_photos.
    if len(sys.argv) > 1:
        photos_folder = os.path.abspath(sys.argv[1])
    else:
        photos_folder = DEFAULT_FOLDER

    model = tf.keras.models.load_model(os.path.join(MODEL_FOLDER, "model.keras"))
    with open(os.path.join(MODEL_FOLDER, "class_names.json"), encoding="utf-8") as f:
        labels = json.load(f)

    if not os.path.isdir(photos_folder):
        print("Folder not found:", photos_folder)
        print("Make it and put your photos in one folder per label.")
        return

    rows = []
    for folder in sorted(os.listdir(photos_folder)):
        folder_path = os.path.join(photos_folder, folder)
        if not os.path.isdir(folder_path):
            continue
        real = folder.replace("_", " ")
        if real not in labels:
            print("Skipping folder", folder, "because", real, "is not one of our labels")
            continue

        for file in sorted(os.listdir(folder_path)):
            if not file.lower().endswith(PHOTO_ENDINGS):
                print("Skipping", folder + "/" + file, "(not a jpg or png)")
                continue
            picture = load_photo(os.path.join(folder_path, file))
            best, confidence = predict_photo(model, picture)
            predicted = labels[best]
            correct = predicted == real
            rows.append([folder + "/" + file, real, predicted,
                         round(confidence, 3), correct])
            print(folder + "/" + file, "| real:", real, "| predicted:", predicted,
                  "| confidence:", round(confidence, 3),
                  "| OK" if correct else "| WRONG")

    if len(rows) == 0:
        print("No photos found in", photos_folder)
        return

    right = sum(1 for row in rows if row[4])
    print()
    print("Accuracy: " + str(right) + " / " + str(len(rows)) + " = "
          + str(round(right / len(rows), 3)))

    os.makedirs(RESULTS_FOLDER, exist_ok=True)
    csv_path = os.path.join(RESULTS_FOLDER, csv_name(photos_folder))
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["file", "real", "predicted", "confidence", "correct"])
        writer.writerows(rows)
    print("Saved to", csv_path)


if __name__ == "__main__":
    main()
