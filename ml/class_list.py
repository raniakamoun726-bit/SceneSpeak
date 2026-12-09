# AI-assisted: written with the help of an AI assistant (Claude). See CONTRIBUTIONS.md.
#
# First class list for SceneSpeak (version 1).
#
# Left side:  the class name used by the Open Images dataset.
# Right side: the label our app uses. It is lowercase with spaces, so it
#             matches the keys in communication/phrases.py.
#
# Class names were checked against the official Open Images class file:
# https://storage.googleapis.com/openimages/v5/class-descriptions-boxable.csv

CLASSES = {
    "Laptop": "laptop",
    "Chair": "chair",
    "Whiteboard": "whiteboard",
    "Desk": "desk",
    "Book": "book",
    "Backpack": "backpack",
    "Mobile phone": "mobile phone",
    "Bottle": "bottle",
    "Coffee cup": "coffee cup",
    "Door": "door",
}

# How many photos to download for each class in the small sample.
IMAGES_PER_CLASS = 100

# The same seed gives every team member the same photos.
SEED = 51


def dataset_name(app_label):
    """Name of the FiftyOne dataset that holds the sample of one class."""
    return "scenespeak_sample_" + app_label.replace(" ", "_")
