# AI-assisted: written with the help of an AI assistant (Claude). See CONTRIBUTIONS.md.
#
# Cuts the object boxes out of the downloaded sample photos.
#
# In the app the user circles an object and we classify the cropped picture.
# So for training we need the same thing: small pictures that show one object.
# This script makes them from the Open Images boxes.
#
# Run download_sample.py first, then (from the project folder):
#     python ml/crop_sample.py
#
# Result:
#     ml/data/sample_crops/<label>/<image id>_<number>.jpg
#     ml/data/sample_crops/crops.csv     (one line for every saved crop)
#
# The folder ml/data is in .gitignore. Do not upload the pictures to GitHub.

import csv
import os

import fiftyone as fo
from PIL import Image

from class_list import CLASSES, dataset_name

OUTPUT_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "data", "sample_crops")

# The sample field where FiftyOne stores the Open Images boxes.
BOX_FIELD = "ground_truth"

# A box must be at least this part of the photo, wide and tall.
# Smaller boxes give crops of only a few pixels.
MIN_BOX_SIZE = 0.10


def why_skip(box):
    """Return the reason to skip this box, or "" if the box is usable."""
    if box["IsGroupOf"]:
        return "group"        # one box around many objects
    if box["IsDepiction"]:
        return "drawing"      # a drawing or a toy, not the real object
    if box["IsInside"]:
        return "inside"       # photo taken from inside the object
    width = box.bounding_box[2]
    height = box.bounding_box[3]
    if width < MIN_BOX_SIZE or height < MIN_BOX_SIZE:
        return "too small"
    return ""


def crop_one_class(app_label, writer):
    """Save all usable crops of one class. Returns a dictionary of counts."""
    counts = {"photos": 0, "boxes": 0, "saved": 0, "group": 0,
              "drawing": 0, "inside": 0, "too small": 0}

    folder = os.path.join(OUTPUT_FOLDER, app_label.replace(" ", "_"))
    os.makedirs(folder, exist_ok=True)

    dataset = fo.load_dataset(dataset_name(app_label))
    for sample in dataset:
        counts["photos"] += 1
        if sample[BOX_FIELD] is None:
            continue

        photo = Image.open(sample.filepath).convert("RGB")
        photo_width, photo_height = photo.size
        image_id = os.path.splitext(os.path.basename(sample.filepath))[0]

        number = 0
        for box in sample[BOX_FIELD].detections:
            counts["boxes"] += 1
            reason = why_skip(box)
            if reason != "":
                counts[reason] += 1
                continue

            # FiftyOne boxes are [left, top, width, height] from 0 to 1.
            # Pillow needs pixels: (left, top, right, bottom).
            x, y, w, h = box.bounding_box
            left = int(x * photo_width)
            top = int(y * photo_height)
            right = int((x + w) * photo_width)
            bottom = int((y + h) * photo_height)

            crop = photo.crop((left, top, right, bottom))
            number += 1
            file_name = image_id + "_" + str(number) + ".jpg"
            crop.save(os.path.join(folder, file_name), quality=90)

            writer.writerow([app_label, file_name, image_id,
                             right - left, bottom - top,
                             int(box["IsOccluded"]), int(box["IsTruncated"])])
            counts["saved"] += 1

    return counts


def main():
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    csv_file = open(os.path.join(OUTPUT_FOLDER, "crops.csv"), "w",
                    newline="", encoding="utf-8")
    writer = csv.writer(csv_file)
    writer.writerow(["label", "file", "image_id", "width_px", "height_px",
                     "occluded", "truncated"])

    print("label, photos, boxes, saved, group, drawing, inside, too small")
    for open_images_name in CLASSES:
        app_label = CLASSES[open_images_name]
        c = crop_one_class(app_label, writer)
        print(app_label, c["photos"], c["boxes"], c["saved"], c["group"],
              c["drawing"], c["inside"], c["too small"], sep=", ")

    csv_file.close()
    print("Crops saved in", OUTPUT_FOLDER)


if __name__ == "__main__":
    main()
