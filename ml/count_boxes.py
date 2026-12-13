# AI-assisted: written with the help of an AI assistant (Claude). See CONTRIBUTIONS.md.
#
# Counts how many boxes each candidate class has in Open Images.
#
# We used this to choose the first class list. It reads the box file that
# download_sample.py already saved, so run download_sample.py first.
#
# How to run (from the project folder):
#     python ml/count_boxes.py
#
# Columns of the box file are explained here:
# https://storage.googleapis.com/openimages/web/download_v7.html

import csv
import os

FOLDER = os.path.join(os.path.expanduser("~"), "fiftyone", "open-images-v7", "train")
CLASS_FILE = os.path.join(FOLDER, "metadata", "classes.csv")
BOX_FILE = os.path.join(FOLDER, "labels", "detections.csv")

# Classes we looked at. Not all of them are in the final list.
CANDIDATES = [
    "Laptop", "Chair", "Whiteboard", "Desk", "Table", "Book", "Backpack", "Pen",
    "Mobile phone", "Computer monitor", "Computer keyboard", "Computer mouse",
    "Tablet computer", "Headphones", "Bottle", "Coffee cup", "Mug", "Door",
    "Window", "Clock", "Wall clock", "Glasses", "Calculator", "Pencil case",
    "Waste container", "Stairs", "Fork", "Spoon", "Plate", "Sandwich", "Drink",
    "Light switch", "Printer", "Bookcase", "Toilet", "Sink", "Bed", "Television",
    "Umbrella", "Bicycle", "Bench", "Food", "Tap", "Door handle", "Lamp",
]

MIN_BOX_SIZE = 0.10   # same rule as in crop_sample.py


def read_class_codes():
    """Open Images uses codes like /m/01c648. Return a dictionary code -> name."""
    codes = {}
    with open(CLASS_FILE, encoding="utf-8") as f:
        for row in csv.reader(f):
            if len(row) >= 2 and row[1] in CANDIDATES:
                codes[row[0]] = row[1]
    return codes


def count_boxes(codes):
    """Go through the box file once and count boxes for every candidate."""
    counts = {}
    for name in CANDIDATES:
        counts[name] = {"boxes": 0, "usable": 0, "images": set()}

    with open(BOX_FILE, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            name = codes.get(row["LabelName"])
            if name is None:
                continue

            counts[name]["boxes"] += 1
            width = float(row["XMax"]) - float(row["XMin"])
            height = float(row["YMax"]) - float(row["YMin"])

            usable = (row["IsGroupOf"] != "1" and row["IsDepiction"] != "1"
                      and row["IsInside"] != "1"
                      and width >= MIN_BOX_SIZE and height >= MIN_BOX_SIZE)
            if usable:
                counts[name]["usable"] += 1
                counts[name]["images"].add(row["ImageID"])
    return counts


def main():
    counts = count_boxes(read_class_codes())

    # Make pairs (usable boxes, name) so sorting puts the most usable first.
    pairs = []
    for name in CANDIDATES:
        pairs.append((counts[name]["usable"], name))
    pairs.sort(reverse=True)

    print("class, all boxes, usable boxes, photos with a usable box")
    for usable, name in pairs:
        c = counts[name]
        print(name, c["boxes"], c["usable"], len(c["images"]), sep=", ")


if __name__ == "__main__":
    main()
