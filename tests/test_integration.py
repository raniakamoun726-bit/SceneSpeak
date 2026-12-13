# SceneSpeak: Integration Testing
# Responsible member: Rania

from PIL import Image
from ml.predict import predict_object, class_names
from communication import phrases

passed = 0
failed = 0


# Display and count each test result.
def check_result(test_name, condition):
    global passed, failed

    if condition:
        print("PASS:", test_name)
        passed += 1
    else:
        print("FAIL:", test_name)
        failed += 1


# Check compatibility between the model and phrase module.
def test_label_compatibility():

    supported_labels = phrases.get_supported_labels()

    check_result(
        "Model and phrase labels match",
        sorted(class_names) == sorted(supported_labels)
    )

# Test the connection between prediction and phrase suggestions.
def test_prediction_and_phrases():

    image = Image.open("tests/sample_images/Bottle.jpeg")
    image = image.convert("RGB")

    label, confidence = predict_object(image)

    suggestions = phrases.suggest_phrases(label)

    check_result(
        "Bottle recognised correctly",
        label == "bottle"
    )

    check_result(
        "Predicted label supported by phrase module",
        label in phrases.get_supported_labels()
    )

    check_result(
        "Prediction confidence is valid",
        confidence >= 0 and confidence <= 1
    )

    check_result(
        "Predicted object has phrase suggestions",
        len(suggestions) > 0
    )

# Test context-based phrase suggestions.
def test_context_integration():

    image = Image.open("tests/sample_images/Laptop.jpeg")
    image = image.convert("RGB")

    label, confidence = predict_object(image)

    general = phrases.suggest_phrases(label, "general")
    classroom = phrases.suggest_phrases(label, "classroom")
    unknown = phrases.suggest_phrases(label, "hospital")

    check_result(
        "General context returns suggestions",
        len(general) > 0
    )

    check_result(
        "Classroom context returns suggestions",
        len(classroom) > 0
    )

    check_result(
        "Context changes phrase suggestions",
        general != classroom
    )

    check_result(
        "Unknown context falls back to general",
        unknown == general
    )

# Test manual label correction and phrase updates.
def test_label_correction():

    original = phrases.suggest_phrases("laptop")
    corrected = phrases.suggest_phrases("bottle")

    check_result(
        "Corrected label returns suggestions",
        len(corrected) > 0
    )

    check_result(
        "Phrase suggestions change after correction",
        original != corrected
    )


# Test prediction and phrase integration for all sample images.
def test_multiple_images():

    filenames = [
        "Laptop.jpeg",
        "Bottle.jpeg",
        "Book.jpeg",
        "Chair.jpeg",
        "Mobile_phone.jpeg"
    ]

    for filename in filenames:

        image = Image.open("tests/sample_images/" + filename)
        image = image.convert("RGB")

        label, confidence = predict_object(image)

        suggestions = phrases.suggest_phrases(label)

        check_result(
            "Supported prediction for " + filename,
            label in class_names
        )

        check_result(
            "Valid confidence for " + filename,
            confidence >= 0 and confidence <= 1
        )

        check_result(
            "Phrase suggestions for " + filename,
            len(suggestions) > 0
        )


# Test phrase suggestions in all supported contexts.
def test_all_contexts():

    contexts = phrases.get_supported_contexts()

    for context in contexts:

        suggestions = phrases.suggest_phrases(
            "laptop", context
        )

        check_result(
            "Suggestions available in " + context,
            len(suggestions) > 0
        )
# Run integration tests.
# Run all integration tests.
def run_tests():

    print("SCENESPEAK: INTEGRATION TESTING")

    test_label_compatibility()
    test_prediction_and_phrases()
    test_context_integration()
    test_label_correction()
    test_multiple_images()
    test_all_contexts()

    print("Total checks:", passed + failed)
    print("Passed:", passed)
    print("Failed:", failed)

    if failed == 0:
        print("All integration checks passed!")
    else:
        print("Some integration checks failed.")


if __name__ == "__main__":
    run_tests()