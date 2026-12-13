# AI-assisted: written with the help of an AI assistant (Claude). See CONTRIBUTIONS.md.
#
# Downloads a SMALL sample of Open Images V7 for the SceneSpeak classes.
#
# It does NOT download the whole dataset. For each class in class_list.py it
# takes IMAGES_PER_CLASS photos from the training split, with their boxes.
#
# How to run (from the project folder):
#     python ml/download_sample.py
#
# The photos are saved by FiftyOne in the folder  ~/fiftyone/open-images-v7
#
# Source for the FiftyOne calls used here (adapted to loop over our classes):
# https://docs.voxel51.com/dataset_zoo/datasets/open_images_v7.html

import fiftyone as fo
import fiftyone.zoo as foz

from class_list import CLASSES, IMAGES_PER_CLASS, SEED, dataset_name


def download_one_class(open_images_name, app_label):
    """Download the sample of one class and return how many photos we got."""
    name = dataset_name(app_label)

    # If we already downloaded this class before, do not do it again.
    if name in fo.list_datasets():
        dataset = fo.load_dataset(name)
        print(app_label, "is already downloaded:", len(dataset), "photos")
        return len(dataset)

    dataset = foz.load_zoo_dataset(
        "open-images-v7",
        split="train",
        label_types=["detections"],      # we only need the boxes
        classes=[open_images_name],      # only photos that show this class
        only_matching=True,              # keep only the boxes of this class
        max_samples=IMAGES_PER_CLASS,
        shuffle=True,
        seed=SEED,
        dataset_name=name,
    )
    dataset.persistent = True            # keep it after the program closes
    print(app_label, "downloaded:", len(dataset), "photos")
    return len(dataset)


def main():
    totals = {}
    for open_images_name in CLASSES:
        app_label = CLASSES[open_images_name]
        totals[app_label] = download_one_class(open_images_name, app_label)

    print()
    print("Summary")
    for app_label in totals:
        print(" ", app_label, ":", totals[app_label], "photos")


if __name__ == "__main__":
    main()
