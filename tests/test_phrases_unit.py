"""
SceneSpeak - Phrase Module Unit Tests

Responsible member: Zeng Xuan

Purpose:
Detailed unit tests for communication/phrases.py: suggestions, contexts,
label normalisation, custom phrases and damaged storage files.
These are in addition to the team checks in tests/test_phrases.py.

Run from the project root folder with:
    python -m tests.test_phrases_unit
(also works with pytest if installed)

Every test uses a temporary file, so the real custom_phrases.json
is never touched.
"""

import os
import tempfile

from communication import phrases
from communication.phrases import (
    suggest_phrases,
    normalize_label,
    get_supported_labels,
    get_supported_contexts,
    add_custom_phrase,
    remove_custom_phrase,
    get_custom_phrases,
)

# Remember the real storage file so it can be restored after the tests.
ORIGINAL_FILE = phrases.CUSTOM_PHRASES_FILE


def use_temp_file():
    """Point the module at a fresh temporary file for the current test."""
    phrases.CUSTOM_PHRASES_FILE = os.path.join(tempfile.mkdtemp(), "test.json")


use_temp_file()   # protect real user data from the very start


def teardown_module(module):
    """Restore the real storage file (pytest calls this automatically)."""
    phrases.CUSTOM_PHRASES_FILE = ORIGINAL_FILE


# ---------- built-in suggestions ----------

def test_known_label_returns_phrases():
    use_temp_file()
    result = suggest_phrases("laptop")
    assert len(result) > 0
    assert "My laptop is not working." in result


def test_label_is_case_and_space_insensitive():
    use_temp_file()
    assert suggest_phrases("Whiteboard") == suggest_phrases("  whiteboard ")


def test_unknown_label_falls_back_to_generic():
    use_temp_file()
    result = suggest_phrases("banana")
    assert len(result) > 0
    assert "Excuse me, I need help." in result


def test_limit_is_respected():
    use_temp_file()
    assert len(suggest_phrases("laptop", limit=2)) == 2


def test_empty_and_none_labels_do_not_crash():
    use_temp_file()
    assert len(suggest_phrases("")) > 0
    assert len(suggest_phrases(None)) > 0


def test_no_duplicate_phrases_for_any_label_or_context():
    use_temp_file()
    for label in get_supported_labels() + ["banana"]:
        for context in get_supported_contexts():
            result = suggest_phrases(label, context, limit=20)
            lowered = [p.lower() for p in result]
            assert len(lowered) == len(set(lowered)), (label, context)


def test_normalize_label():
    assert normalize_label("Computer_Monitor") == "computer monitor"
    assert normalize_label(" computer-monitor ") == "computer monitor"


# ---------- dataset class list (version 1, from the dataset report) ----------

DATASET_CLASSES_V1 = [
    "laptop", "chair", "whiteboard", "desk", "book",
    "backpack", "mobile phone", "bottle", "coffee cup", "door",
]


def test_every_dataset_class_has_phrases():
    supported = get_supported_labels()
    missing = [c for c in DATASET_CLASSES_V1 if normalize_label(c) not in supported]
    assert missing == [], f"No phrases yet for: {missing}"


def test_no_extra_labels_outside_dataset_class_list():
    # Catches typos such as "mobile_phone" or "coffee-cup" being added as new keys
    extra = [l for l in get_supported_labels() if l not in DATASET_CLASSES_V1]
    assert extra == [], f"Labels not in the class list: {extra}"


def test_library_keys_are_already_normalized():
    for label in phrases.PHRASE_LIBRARY:
        assert label == normalize_label(label), label


def test_every_dataset_class_has_at_least_three_general_phrases():
    for label in DATASET_CLASSES_V1:
        assert len(phrases.PHRASE_LIBRARY[label]["general"]) >= 3, label


def test_multi_word_labels_work_in_different_spellings():
    use_temp_file()
    expected = suggest_phrases("mobile phone")
    assert suggest_phrases("Mobile_Phone") == expected
    assert suggest_phrases("mobile-phone") == expected
    assert suggest_phrases("coffee cup") == suggest_phrases("COFFEE  CUP")


def test_built_in_phrases_are_clean():
    # Not empty, not too long, no leading/trailing spaces, no repeats per object
    for label, contexts in phrases.PHRASE_LIBRARY.items():
        seen = set()
        for context, items in contexts.items():
            assert context in phrases.GENERIC_PHRASES, (label, context)
            for phrase in items:
                assert phrase == phrase.strip() and phrase, (label, phrase)
                assert len(phrase) <= phrases.MAX_PHRASE_LENGTH, (label, phrase)
                assert phrase.lower() not in seen, f"Repeated: {label}: {phrase}"
                seen.add(phrase.lower())


# ---------- contexts: default and optional ----------

def test_default_context_is_general():
    assert phrases.DEFAULT_CONTEXT == "general"


def test_supported_contexts():
    contexts = get_supported_contexts()
    for name in ["general", "classroom", "library", "cafeteria", "home"]:
        assert name in contexts


def test_context_is_not_required():
    use_temp_file()
    # No context given, None, and empty string all behave like "general"
    default = suggest_phrases("laptop")
    assert suggest_phrases("laptop", None) == default
    assert suggest_phrases("laptop", "") == default
    assert suggest_phrases("laptop", "general") == default


def test_every_label_has_general_phrases():
    # Required by the team: general object-specific phrases must always exist
    for label, contexts in phrases.PHRASE_LIBRARY.items():
        assert contexts.get("general"), f"{label} has no general phrases"


def test_general_phrases_do_not_mention_a_specific_place():
    place_words = ["classroom", "library", "cafeteria", "at home", "lecture"]
    for label, contexts in phrases.PHRASE_LIBRARY.items():
        for phrase in contexts["general"]:
            for word in place_words:
                assert word not in phrase.lower(), (label, phrase)
    for phrase in phrases.GENERIC_PHRASES["general"]:
        for word in place_words:
            assert word not in phrase.lower(), phrase


def test_specific_context_puts_specific_phrases_first():
    use_temp_file()
    result = suggest_phrases("laptop", "library")
    assert result[0] == "May I use my laptop here?"


def test_specific_context_still_includes_general_object_phrases():
    use_temp_file()
    result = suggest_phrases("laptop", "library", limit=20)
    for general_phrase in phrases.PHRASE_LIBRARY["laptop"]["general"]:
        assert general_phrase in result


def test_context_without_object_phrases_falls_back_to_general():
    use_temp_file()
    # whiteboard has no library phrases, so the result is its general phrases
    assert suggest_phrases("whiteboard", "library") == suggest_phrases("whiteboard")
    result = suggest_phrases("whiteboard", "home", limit=20)
    for general_phrase in phrases.PHRASE_LIBRARY["whiteboard"]["general"]:
        assert general_phrase in result


def test_every_context_returns_phrases_for_every_label():
    use_temp_file()
    for label in get_supported_labels() + ["banana"]:
        for context in get_supported_contexts():
            assert len(suggest_phrases(label, context)) > 0, (label, context)


def test_unknown_context_uses_general():
    use_temp_file()
    assert suggest_phrases("chair", "unknown place") == suggest_phrases("chair")


def test_context_is_case_insensitive():
    use_temp_file()
    assert suggest_phrases("laptop", "Library") == suggest_phrases("laptop", "library")


def test_unknown_label_with_context_uses_context_generic_first():
    use_temp_file()
    result = suggest_phrases("banana", "cafeteria")
    assert result[0] == "May I order this, please?"
    assert "Excuse me, I need help." in suggest_phrases("banana", "cafeteria", limit=20)


# ---------- general custom phrases (no object needed) ----------

def test_add_and_get_general_phrase():
    use_temp_file()
    assert add_custom_phrase("I need to go to the toilet.") is True
    assert get_custom_phrases() == ["I need to go to the toilet."]


def test_general_phrase_survives_restart():
    use_temp_file()
    add_custom_phrase("Please call my mother.")
    # A new call reads the file again, like restarting the program
    assert "Please call my mother." in get_custom_phrases()
    assert os.path.exists(phrases.CUSTOM_PHRASES_FILE)


def test_general_phrases_not_mixed_into_suggestions():
    use_temp_file()
    add_custom_phrase("I need to go to the toilet.")
    assert "I need to go to the toilet." not in suggest_phrases("laptop")


# ---------- object-linked custom phrases ----------

def test_object_phrase_comes_first_in_suggestions():
    use_temp_file()
    add_custom_phrase("My laptop is called Bob.", label="laptop")
    result = suggest_phrases("laptop")
    assert result[0] == "My laptop is called Bob."
    assert "My laptop is not working." in result


def test_object_phrase_is_shown_in_every_context():
    use_temp_file()
    add_custom_phrase("My laptop is called Bob.", label="laptop")
    for context in get_supported_contexts():
        assert suggest_phrases("laptop", context)[0] == "My laptop is called Bob."


def test_object_phrase_only_for_that_object():
    use_temp_file()
    add_custom_phrase("My laptop is called Bob.", label="laptop")
    assert "My laptop is called Bob." not in suggest_phrases("chair")
    assert get_custom_phrases("laptop") == ["My laptop is called Bob."]
    assert get_custom_phrases("chair") == []


def test_object_phrase_label_is_normalized():
    use_temp_file()
    add_custom_phrase("My laptop is called Bob.", label="  LAPTOP ")
    assert get_custom_phrases("laptop") == ["My laptop is called Bob."]


def test_custom_phrases_are_never_cut_by_limit():
    use_temp_file()
    for i in range(6):
        add_custom_phrase(f"Custom phrase {i}", label="laptop")
    result = suggest_phrases("laptop", limit=5)
    assert len(result) == 6
    assert all(f"Custom phrase {i}" in result for i in range(6))


def test_unknown_object_still_shows_its_custom_phrases():
    use_temp_file()
    add_custom_phrase("This is my lunch box.", label="lunch box")
    result = suggest_phrases("lunch box")
    assert result[0] == "This is my lunch box."


# ---------- add / remove rules ----------

def test_empty_and_whitespace_phrases_rejected():
    use_temp_file()
    assert add_custom_phrase("") is False
    assert add_custom_phrase("    ") is False
    assert add_custom_phrase(None) is False
    assert get_custom_phrases() == []


def test_too_long_phrase_rejected():
    use_temp_file()
    assert add_custom_phrase("a" * (phrases.MAX_PHRASE_LENGTH + 1)) is False


def test_duplicate_phrase_rejected_ignoring_case_and_spaces():
    use_temp_file()
    assert add_custom_phrase("Please wait.") is True
    assert add_custom_phrase("  please   WAIT. ") is False
    assert len(get_custom_phrases()) == 1


def test_remove_phrase():
    use_temp_file()
    add_custom_phrase("Please wait.")
    add_custom_phrase("My laptop is called Bob.", label="laptop")
    assert remove_custom_phrase("please wait.") is True
    assert get_custom_phrases() == []
    assert remove_custom_phrase("My laptop is called Bob.", label="laptop") is True
    assert get_custom_phrases("laptop") == []


def test_remove_missing_phrase_returns_false():
    use_temp_file()
    assert remove_custom_phrase("I was never added.") is False


# ---------- damaged or missing files ----------

def test_missing_file_does_not_crash():
    use_temp_file()
    assert get_custom_phrases() == []
    assert len(suggest_phrases("laptop")) > 0


def test_corrupted_file_does_not_crash():
    use_temp_file()
    with open(phrases.CUSTOM_PHRASES_FILE, "w", encoding="utf-8") as f:
        f.write("{ this is not valid json")
    assert get_custom_phrases() == []
    assert len(suggest_phrases("laptop")) > 0
    # And the app can recover by saving a new phrase
    assert add_custom_phrase("Hello.") is True
    assert get_custom_phrases() == ["Hello."]


def test_wrong_structure_does_not_crash():
    use_temp_file()
    with open(phrases.CUSTOM_PHRASES_FILE, "w", encoding="utf-8") as f:
        f.write('["just", "a", "list"]')
    assert get_custom_phrases() == []


def test_non_english_phrase_is_saved_correctly():
    use_temp_file()
    add_custom_phrase("我需要帮助。")
    assert get_custom_phrases() == ["我需要帮助。"]


if __name__ == "__main__":
    tests = [v for k, v in list(globals().items()) if k.startswith("test_")]
    try:
        for t in tests:
            t()
            print("PASS", t.__name__)
    finally:
        phrases.CUSTOM_PHRASES_FILE = ORIGINAL_FILE
    print(f"\nAll {len(tests)} tests passed.")
