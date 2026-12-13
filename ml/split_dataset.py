# AI-assisted: written with the help of an AI assistant (Claude). See CONTRIBUTIONS.md.
#
# Splits the sample crops into train, validation and test folders.
#
# Some photos have more than one object (two chairs, or a laptop and a desk).
# Crops from the same photo look alike, so if one goes to train and another
# to test, the test result looks better than it really is. That is why we
# split by photo (image_id), not by crop: all crops of one photo go to the
# same part.
#
# Run crop_sample.py first (or unzip SceneSpeak_sample_crops_v1.zip into
# ml/data/), then from the project folder:
#     python ml/split_dataset.py
#
# Result:
#     ml/data/split/train/<label>/*.jpg     about 70% of the photos
#     ml/data/split/val/<label>/*.jpg       about 15%
#     ml/data/split/test/<label>/*.jpg      about 15%
#
# Running it again deletes the old split and makes the same split again
# (the seed is fixed).

import csv
import os
import random
import shutil

DATA_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
CROPS_FOLDER = os.path.join(DATA_FOLDER, "sample_crops")
SPLIT_FOLDER = os.path.join(DATA_FOLDER, "split")

TRAIN_PART = 0.70
VAL_PART = 0.15     # the rest (0.15) is the test part
SEED = 51


def read_crops():
    """Read crops.csv. Return a list of (folder name, file name, image id)."""
    crops = []
    with open(os.path.join(CROPS_FOLDER, "crops.csv"), encoding="utf-8") as f:
        for row in csv.DictReader(f):
            folder = row["label"].replace(" ", "_")
            crops.append((folder, row["file"], row["image_id"]))
    return crops


def split_photos(crops):
    """Give every photo one part: "train", "val" or "test"."""
    photo_ids = []
    for folder, file, image_id in crops:
        if image_id not in photo_ids:
            photo_ids.append(image_id)
    photo_ids.sort()
    random.seed(SEED)
    random.shuffle(photo_ids)

    train_end = int(len(photo_ids) * TRAIN_PART)
    val_end = int(len(photo_ids) * (TRAIN_PART + VAL_PART))

    part_of = {}
    for i in range(len(photo_ids)):
        if i < train_end:
            part_of[photo_ids[i]] = "train"
        elif i < val_end:
            part_of[photo_ids[i]] = "val"
        else:
            part_of[photo_ids[i]] = "test"
    return part_of


def main():
    crops = read_crops()
    part_of = split_photos(crops)

    if os.path.exists(SPLIT_FOLDER):
        shutil.rmtree(SPLIT_FOLDER)

    # counts["train"]["laptop"] = number of laptop crops in train
    counts = {"train": {}, "val": {}, "test": {}}

    for folder, file, image_id in crops:
        part = part_of[image_id]
        target = os.path.join(SPLIT_FOLDER, part, folder)
        os.makedirs(target, exist_ok=True)
        shutil.copy(os.path.join(CROPS_FOLDER, folder, file), target)
        counts[part][folder] = counts[part].get(folder, 0) + 1

    print("label, train, val, test")
    for folder in sorted(counts["train"]):
        print(folder, counts["train"].get(folder, 0), counts["val"].get(folder, 0),
              counts["test"].get(folder, 0), sep=", ")
    totals = []
    for part in ["train", "val", "test"]:
        total = 0
        for folder in counts[part]:
            total += counts[part][folder]
        totals.append(total)
    print("total", totals[0], totals[1], totals[2], sep=", ")
    print("Saved to", SPLIT_FOLDER)


if __name__ == "__main__":
    main()
