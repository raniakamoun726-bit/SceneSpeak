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

for filename, expected in test_images.items():
    image = Image.open("tests/sample_images/" + filename)
    image = image.convert("RGB")

    label, confidence = predict_object(image)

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

print("\n--- Test Summary ---")
print("Total tests:", len(test_images))
print("Passed:", passed)
print("Failed:", failed)