# Machine Learning Module

Responsible members: Diyor and Yassin.

## Responsibilities

- Dataset acquisition and preparation.
- Image preprocessing.
- TensorFlow model development.
- Model training and evaluation.
- Object prediction from cropped images.
- Saving and loading the trained model.

## Integration

Input: Cropped image.

Output: Recognised object label and prediction confidence, if available.

The final object labels must be communicated to Zeng Xuan and the coordinator.

## Documentation

All external resources, AI-assisted code and independent personal contributions must be clearly identified.

## Sample dataset, version 1 (Diyor, 7 Dec 2026)

This is a small test sample. It is here to prove that the approach works before we commit to it. It is not the final training set.

### Class list

Dataset: Open Images V7, training split. The label on the right is the one the model should return. It matches the keys in `communication/phrases.py` (lowercase, with spaces).

| Open Images class | Label in our app | Usable boxes in the whole training split | Photos in the sample | Crops in the sample |
|---|---|---|---|---|
| Laptop | laptop | 7,503 | 100 | 133 |
| Chair | chair | 63,708 | 100 | 249 |
| Whiteboard | whiteboard | 971 | 100 | 108 |
| Desk | desk | 10,755 | 100 | 107 |
| Book | book | 8,013 | 100 | 95 |
| Backpack | backpack | 936 | 100 | 157 |
| Mobile phone | mobile phone | 4,826 | 100 | 104 |
| Bottle | bottle | 16,478 | 100 | 149 |
| Coffee cup | coffee cup | 4,240 | 100 | 108 |
| Door | door | 12,957 | 100 | 85 |

Total: 1,000 downloads (957 different photos, about 273 MB) and 1,295 crops (about 50 MB).

"Usable" means: the box is around one real object (not a group, not a drawing, not a photo taken from inside the object) and the box is at least 10% of the photo wide and tall.

Classes we checked and left out for now because Open Images has too few usable boxes: pencil case (130), calculator (191), printer (248), light switch (88). Reserve classes with enough boxes if we want 12: pen (1,110), headphones (1,138), computer keyboard (3,434), food (30,957).

### How to get the same sample

You need Python 3.10 or newer.

1. Install FiftyOne: `pip install fiftyone`
2. Download the sample: `python ml/download_sample.py`
3. Cut out the objects: `python ml/crop_sample.py`

Step 2 downloads about 3.1 GB in total. Most of it is two index files from Open Images (0.6 GB and 2.26 GB). The photos are only about 273 MB. Everything goes to the folder `fiftyone` in your home folder. The seed is fixed, so everyone gets the same photos.

Step 3 writes the crops to `ml/data/sample_crops/`, one folder per label, plus `crops.csv` with one line per crop. Keras can read this folder layout directly with `image_dataset_from_directory`.

To see the box counts for all 45 classes we looked at, run `python ml/count_boxes.py` after step 2. It takes a few minutes.

The folder `ml/data/` is in `.gitignore`. Please do not upload photos or model files to GitHub.

### What the check showed

- The crops are big enough. Only 2 of 1,295 crops are under 64 pixels on the short side. The middle crop size is between about 170 and 780 pixels wide, depending on the class.
- Looking at the crops by eye, the object is clear in almost all of them. The boxes are suitable for cropping and classification.
- Many objects are partly hidden or cut by the photo edge (for example 80% of chair crops and 88% of backpack crops are marked as partly hidden). This is realistic, because the user will also circle objects that are partly hidden.
- Desk crops often contain a laptop, a monitor or a keyboard. The model may mix up desk and laptop. We should watch this pair in the first test.
- Book and bottle lose many boxes, because most of their boxes are groups (a shelf of books) or very small.
- Door photos are mostly outside doors of houses, not classroom doors.
- 39 photos are in the sample of more than one class. When we split into training and test data, we should split by `image_id` (a column in `crops.csv`), so the same photo is not in both parts.
- FiftyOne reuses photos it already downloaded. So the sample is not fully random, and the order of the classes in `class_list.py` changes which photos you get.

### Not done yet

No model has been trained. The next step is a small test with a pretrained MobileNetV2 on these crops, to see if the approach works.

## First model: MobileNetV2 (Diyor, 8 Dec 2026)

Transfer learning: MobileNetV2 trained on ImageNet, frozen, with a new last layer for our 10 classes.

### How to run

You need Python 3.10 or newer and TensorFlow (we use Python 3.12.10 and TensorFlow 2.22.0, on CPU). Put the crops in `ml/data/sample_crops/` first (run `crop_sample.py`, or unzip `SceneSpeak_sample_crops_v1.zip` into `ml/data/`).

1. `pip install tensorflow pillow`
2. Split the crops: `python ml/split_dataset.py`
3. Train and save the model: `python ml/train_model.py`
4. Test the model: `python ml/evaluate_model.py`

Step 3 downloads the MobileNetV2 ImageNet weights (about 9 MB) the first time.

### Split

70% train, 15% validation, 15% test, by photo (`image_id`), seed 51. All crops of one photo go to the same part, so the test result is not too optimistic. On the version 1 sample this gives 890 train, 209 validation and 196 test crops. Book has only 5 validation and 8 test crops, because many book crops come from a few shelf photos, so the book result is not very reliable.

### Model

| Part | Choice |
|---|---|
| Input | One RGB picture, any size, pixel values 0 to 255 |
| Inside the model | Resize to 224 x 224, random flip, rotation and zoom (training only), scale pixels to -1 to 1, MobileNetV2 (frozen), dropout 0.2 |
| Output | Dense layer with 10 units and softmax |
| Training | Adam, learning rate 0.001, sparse categorical cross-entropy, up to 15 epochs, early stopping on validation loss (patience 3) |

Resizing and scaling are inside the model, so `ml/predict.py` only needs to turn the Pillow picture into an array: `np.expand_dims(np.asarray(picture, dtype="float32"), 0)`.

### Files it makes

| File | On GitHub? | What it is |
|---|---|---|
| `ml/model/model.keras` | No (too big, send it to the team directly) | The trained model |
| `ml/model/class_names.json` | Yes | The 10 labels in the order of the model output, with spaces (`mobile phone`), so they match `communication/phrases.py` |
| `ml/results/history.csv` | Yes | Loss and accuracy for every epoch |
| `ml/results/evaluation.txt` | Yes | Test accuracy, accuracy per class, confusion matrix, most common mistakes |

### Results (first run, 8 Dec 2026, PC with CPU only)

- Training stopped after 14 of 15 epochs (early stopping). The best epoch was 11; its weights are kept. One epoch took about 15 seconds, the whole run about 4 minutes.
- At the best epoch: training accuracy 0.944, validation accuracy 0.943. The two are close, so the model is not overfitting much.
- **Test accuracy: 180 / 196 = 0.918** (photos the model never saw).

| Label | Correct on test | Accuracy |
|---|---|---|
| backpack | 21 / 22 | 0.955 |
| book | 8 / 8 | 1.0 |
| bottle | 21 / 24 | 0.875 |
| chair | 45 / 49 | 0.918 |
| coffee cup | 16 / 17 | 0.941 |
| desk | 11 / 13 | 0.846 |
| door | 11 / 13 | 0.846 |
| laptop | 20 / 20 | 1.0 |
| mobile phone | 18 / 20 | 0.9 |
| whiteboard | 9 / 10 | 0.9 |

Most common mistakes: chair predicted as backpack (2), bottle as chair (2), and single mistakes for whiteboard as door, mobile phone as whiteboard and mobile phone as coffee cup. The desk and laptop pair we were worried about gave only 1 mistake.

One picture check: a 163 x 237 backpack crop, passed at its original size like the app does, was predicted as backpack with confidence 0.835. So resizing inside the model works.

What to keep in mind:
- The test part is small (196 crops). One mistake changes a class result by 5 to 12 points, and book has only 8 test crops.
- The test crops come from Open Images boxes. Crops circled by a user in the app may be less tidy, so real accuracy can be lower. Rania's end-to-end test will show this.
- The approach works. Possible next steps if we need more: more photos per class, or fine-tuning the top layers of MobileNetV2.

Full output: `ml/results/evaluation.txt` and `ml/results/history.csv`.

### Testing on our own photos

`ml/test_own_photos.py` tests the model on photos we take with our phones, to see how it works on real pictures and not only on Open Images crops.

1. Put the photos in `ml/data/my_photos/<label>/`, one folder per label, with `_` instead of a space. For example `ml/data/my_photos/laptop/` and `ml/data/my_photos/mobile_phone/`. You do not need all 10 labels.
2. Use JPG or PNG. HEIC photos (the iPhone default) are skipped, so set the camera to "Most Compatible" or send the photos as JPG.
3. Frame the object closely, so it fills most of the photo. The model was trained on crops like that.
4. Run `python ml/test_own_photos.py` from the project folder.

The script fixes the phone rotation (EXIF), passes every photo at full size like the app does, prints the real label, the predicted label and the confidence for every photo, and prints the accuracy. The results are saved to `ml/results/own_photos.csv`. The photos stay in `ml/data/`, which is not uploaded to GitHub.

The script can also test another folder with the same layout: `python ml/test_own_photos.py ml/data/web_photos`. The CSV is named after the folder (`own_photos.csv` for `my_photos`, `web_photos.csv` for `web_photos`).

Results on our own photos will be added here after Diyor takes his photos.

### Quick test on photos from Wikimedia Commons (9 Dec 2026)

Before taking our own photos, we tested the model on 30 photos from Wikimedia Commons (3 per class, preview size, about 800 px wide, free licences, one clear object per photo). The photos are in `ml/data/web_photos/` and not on GitHub. The file name, the Commons page and the licence of every photo are in `ml/results/web_photos_sources.txt`.

**Accuracy: 27 / 30 = 0.9.** The first try was 25 / 30 = 0.833; then 4 weak photos were replaced (3 antique desks and 1 wide classroom shot), see below. All other classes 3 / 3, book 2 / 3, desk 1 / 3.

| Photo | Real | Predicted | Confidence |
|---|---|---|---|
| book_1 (decorated old book cover, tall and narrow) | book | door | 0.555 |
| desk_1 (doctor working at a desk with a computer) | desk | whiteboard | 0.503 |
| desk_2 (standing desk with a monitor and a stool) | desk | chair | 0.523 |

What we learned:
- Desk is the weakest class. In a first try with 3 antique writing desks, all 3 were wrong (2 as chair, 1 as door), so we changed them to modern desks. With modern desks it is 1 / 3, and the two wrong ones have low confidence (about 0.5).
- Book is unsure even when it is right (0.557 and 0.656).
- In the first try, a wide classroom photo with the whiteboard small in the back was predicted as desk (0.915). With a photo where the whiteboard fills the picture it was right. So the object should fill most of the picture, like the crops in training.
- Only 3 photos per class, so one photo changes a class result by 33 points. This is a quick check, not a real test.

Full output: `ml/results/web_photos.csv`.
