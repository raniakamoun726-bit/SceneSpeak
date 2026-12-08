"""
SceneSpeak - Phrase Module Testing

Responsible member: Rania

Purpose:
Test the phrase suggestion and custom phrase functions
before integrating them into the main application.

External reference:
https://docs.python.org/3/library/tempfile.html
"""

import tempfile
import os
from communication import phrases

passed = 0
failed = 0


# Display the result of each test and update the counters.
def check_result(test_name, condition):
    global passed, failed

    if condition:
        print("PASS:", test_name)
        passed += 1
    else:
        print("FAIL:", test_name)
        failed += 1


# Run all the phrase module tests.
def run_tests():

    # Test 1: Check the 10 supported object classes.
    expected_labels = [
        "laptop", "chair", "whiteboard", "desk",
        "book", "backpack", "mobile phone",
        "bottle", "coffee cup", "door"
    ]

    actual_labels = phrases.get_supported_labels()

    check_result(
        "Supported object classes",
        sorted(expected_labels) == sorted(actual_labels)
    )

    # Test 2: Check that every object has phrase suggestions.
    for label in expected_labels:
        suggestions = phrases.suggest_phrases(label)

        check_result(
            "Phrase suggestions for " + label,
            len(suggestions) > 0
        )

    # Test 3: Check the default context.
    default = phrases.suggest_phrases("laptop")
    general = phrases.suggest_phrases("laptop", "general")

    check_result("Default context", default == general)

    # Test 4: Check an unknown object.
    suggestions = phrases.suggest_phrases("unknown object")

    check_result("Unknown object", len(suggestions) > 0)

    # Test 5: Check an invalid context.
    invalid = phrases.suggest_phrases("chair", "invalid")
    general = phrases.suggest_phrases("chair", "general")

    check_result("Invalid context", invalid == general)

    # Test 6: Add a custom phrase.
    added = phrases.add_custom_phrase("I need a break.")

    check_result("Add custom phrase", added == True)

    # Test 7: Check that the phrase was saved.
    saved = phrases.get_custom_phrases()

    check_result("Retrieve saved phrase",
                 "I need a break." in saved)

    # Test 8: Check that duplicate phrases are rejected.
    duplicate = phrases.add_custom_phrase("I need a break.")

    check_result("Reject duplicate phrase", duplicate == False)

    # Test 9: Check that empty phrases are rejected.
    empty = phrases.add_custom_phrase("")

    check_result("Reject empty phrase", empty == False)

    # Test 10: Check the maximum phrase length.
    long_phrase = phrases.add_custom_phrase("a" * 201)

    check_result("Reject long phrase", long_phrase == False)

    # Test 11: Remove a saved phrase.
    removed = phrases.remove_custom_phrase("I need a break.")

    check_result("Remove custom phrase", removed == True)

    # Test 12: Check that the removed phrase is gone.
    saved = phrases.get_custom_phrases()

    check_result("Confirm phrase removal",
                 "I need a break." not in saved)

    # Test 13: Test an object-specific custom phrase.
    custom = "Please charge my laptop."

    phrases.add_custom_phrase(custom, label="laptop")

    suggestions = phrases.suggest_phrases("laptop")

    check_result(
        "Custom object phrase appears first",
        len(suggestions) > 0 and suggestions[0] == custom
    )

    # Test 14: Check label normalization.
    label = phrases.normalize_label("Mobile_Phone")

    check_result("Label normalization",
                 label == "mobile phone")


if __name__ == "__main__":

    # Remember the original user phrase file.
    original_file = phrases.CUSTOM_PHRASES_FILE

    # Create temporary storage to protect real user data.
    with tempfile.TemporaryDirectory() as folder:

        phrases.CUSTOM_PHRASES_FILE = os.path.join(
            folder, "test_phrases.json"
        )

        print("SCENESPEAK - PHRASE MODULE TESTING")
        print("---------------------------------")

        try:
            run_tests()
        finally:
            phrases.CUSTOM_PHRASES_FILE = original_file

    # Display the final testing results.
    print("---------------------------------")
    print("Total tests:", passed + failed)
    print("Passed:", passed)
    print("Failed:", failed)

    if failed == 0:
        print("All tests passed!")
    else:
        print("Some tests need attention.")

    # Return a failure status if any test failed.
    if failed > 0:
        raise SystemExit(1)
