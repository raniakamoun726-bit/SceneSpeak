# SceneSpeak - Object Prediction Testing
# Responsible member: Rania

from PIL import Image
from ml.predict import predict_object

# Test images and their expected labels.
test_images = {
    "Laptop.jpeg": "laptop",
    "Bottle.jpeg": "bottle",
    "Book.jpeg": "book",
    "Chair.jpeg": "chair",
    "Mobile_phone.jpeg": "mobile phone"
}

passed = 0
failed = 0
total_confidence = 0
incorrect_predictions = []

for filename, expected in test_images.items():
    image = Image.open("tests/sample_images/" + filename)
    image = image.convert("RGB")

    label, confidence = predict_object(image)
    total_confidence += confidence

    print("\nImage:", filename)
    print("Expected:", expected)
    print("Predicted:", label)
    print("Confidence:", round(confidence * 100, 2), "%")

    if label == expected:
        print("Test PASSED")
        passed += 1
    else:
        print("Test FAILED")
        failed += 1
        incorrect_predictions.append(filename)

print("\n--- Test Summary ---")
print("Total tests:", len(test_images))
print("Passed:", passed)
print("Failed:", failed)
# Calculate the percentage of correct predictions.
total_tests = len(test_images)

if total_tests > 0:
    accuracy = (passed / total_tests) * 100
    print("Accuracy:", round(accuracy, 2), "%")
else:
    print("No images were tested.")

# Calculate average prediction confidence.
if total_tests > 0:
    average_confidence = (total_confidence / total_tests) * 100
    print("Average confidence:", round(average_confidence, 2), "%")

# Display incorrectly classified images.
print("\nIncorrectly classified images:")

if failed == 0:
    print("None")
else:
    for filename in incorrect_predictions:
        print("-", filename)