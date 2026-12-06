"""
phrases.py - Phrase module for SceneSpeak.

Two kinds of phrases:

1. Object-based suggestions  -> suggest_phrases(label)
   Shown after the app recognises the selected object. User-added phrases
   linked to that object come first, then the built-in ones.

2. Custom phrases the user writes themselves
   - Linked to an object:  add_custom_phrase("text", label="laptop")
   - General (any time, no object needed):  add_custom_phrase("text")
     and read them with get_custom_phrases()

Custom phrases are saved in custom_phrases.json (next to this file), so
they are still there after the program is closed. Do NOT commit that file
to GitHub (add it to .gitignore).

The built-in labels (laptop, chair, whiteboard) are PLACEHOLDERS. Once the
final class list is ready, add or rename keys in PHRASE_LIBRARY.
"""

import json
import os

DEFAULT_CONTEXT = "classroom"
MAX_PHRASE_LENGTH = 200

# Where custom phrases are saved. Tests can change this variable.
CUSTOM_PHRASES_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "custom_phrases.json"
)

# ---------------------------------------------------------------------------
# Built-in phrases
# ---------------------------------------------------------------------------

# label -> context -> list of phrases
# To add a new object, copy one entry and change the label and phrases.
PHRASE_LIBRARY = {
    "laptop": {
        "classroom": [
            "My laptop is not working.",
            "Can you help me with my laptop, please?",
            "May I borrow a charger, please?",
            "Please wait, I am typing my answer.",
            "Can I use my laptop to answer?",
        ],
    },
    "chair": {
        "classroom": [
            "May I have a chair, please?",
            "Can I sit here?",
            "Could you move the chair for me, please?",
            "I need a chair closer to the front.",
        ],
    },
    "whiteboard": {
        "classroom": [
            "I cannot see the whiteboard.",
            "Could you write that on the whiteboard, please?",
            "Can you repeat what is on the whiteboard?",
            "Could you write it larger, please?",
            "May I take a photo of the whiteboard?",
        ],
    },
}

# Used when the label is unknown, or to fill up the list if there are
# fewer phrases than `limit`.
GENERIC_PHRASES = {
    "classroom": [
        "Excuse me, I need help.",
        "Can you repeat that, please?",
        "I have a question.",
        "Please wait a moment.",
        "Thank you.",
    ],
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def normalize_label(label):
    """Make labels comparable: lowercase, trimmed, '_' and '-' become spaces.

    "Computer_Monitor", " computer monitor " and "computer-monitor"
    all become "computer monitor".
    """
    if not label:
        return ""
    label = str(label).strip().lower().replace("_", " ").replace("-", " ")
    return " ".join(label.split())


def _clean_phrase(phrase):
    """Trim and collapse whitespace. Returns "" if the phrase is not usable."""
    if not isinstance(phrase, str):
        return ""
    phrase = " ".join(phrase.split())
    if len(phrase) > MAX_PHRASE_LENGTH:
        return ""
    return phrase


def _empty_store():
    return {"global": [], "objects": {}}


def _load_store():
    """Load custom phrases from disk.

    A missing, empty or damaged file never crashes the app: we simply
    start from an empty store.
    """
    try:
        with open(CUSTOM_PHRASES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        return _empty_store()

    if not isinstance(data, dict):
        return _empty_store()

    store = _empty_store()
    if isinstance(data.get("global"), list):
        store["global"] = [p for p in data["global"] if isinstance(p, str)]
    if isinstance(data.get("objects"), dict):
        for label, phrases in data["objects"].items():
            if isinstance(phrases, list):
                store["objects"][label] = [p for p in phrases if isinstance(p, str)]
    return store


def _save_store(store):
    """Save custom phrases. Returns True on success, False on failure.

    Writes to a temporary file first, so a crash in the middle of saving
    cannot destroy the existing data.
    """
    tmp_path = CUSTOM_PHRASES_FILE + ".tmp"
    try:
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(store, f, ensure_ascii=False, indent=2)
        os.replace(tmp_path, CUSTOM_PHRASES_FILE)
        return True
    except OSError as e:
        print(f"[phrases] Could not save custom phrases: {e}")
        return False


def _bucket(store, label):
    """Return the list for this label, or the general list if no label."""
    label = normalize_label(label)
    if not label:
        return store["global"]
    return store["objects"].setdefault(label, [])


# ---------------------------------------------------------------------------
# Custom phrases (written by the user)
# ---------------------------------------------------------------------------

def add_custom_phrase(phrase, label=None):
    """Save a phrase typed by the user.

    label=None  -> general phrase, available any time (no object needed)
    label="laptop" -> only suggested when a laptop is recognised

    Returns True if the phrase was added, False if it was empty, too long,
    already saved, or could not be written to disk.
    """
    phrase = _clean_phrase(phrase)
    if not phrase:
        return False

    store = _load_store()
    bucket = _bucket(store, label)
    if phrase.lower() in (p.lower() for p in bucket):
        return False

    bucket.append(phrase)
    return _save_store(store)


def remove_custom_phrase(phrase, label=None):
    """Delete a saved custom phrase. Returns True if something was removed."""
    phrase = _clean_phrase(phrase)
    if not phrase:
        return False

    store = _load_store()
    bucket = _bucket(store, label)
    kept = [p for p in bucket if p.lower() != phrase.lower()]
    if len(kept) == len(bucket):
        return False

    bucket[:] = kept
    # Tidy up: drop empty object entries
    store["objects"] = {k: v for k, v in store["objects"].items() if v}
    return _save_store(store)


def get_custom_phrases(label=None):
    """Return the user's saved phrases.

    label=None  -> the general phrases (the "My phrases" list)
    label="laptop" -> only the phrases linked to that object
    """
    store = _load_store()
    label = normalize_label(label)
    if not label:
        return list(store["global"])
    return list(store["objects"].get(label, []))


# ---------------------------------------------------------------------------
# Object-based suggestions
# ---------------------------------------------------------------------------

def suggest_phrases(label, context=DEFAULT_CONTEXT, limit=5):
    """Return phrases for the recognised object `label`.

    Order: the user's own phrases for this object first (they are always
    included), then built-in phrases, then generic phrases, up to `limit`.
    General custom phrases are NOT mixed in here; show them separately
    with get_custom_phrases().

    Always returns a non-empty list, so the UI never has to handle an
    empty result.
    """
    label = normalize_label(label)
    context = normalize_label(context)
    if context not in GENERIC_PHRASES:
        context = DEFAULT_CONTEXT

    result = get_custom_phrases(label) if label else []
    seen = {p.lower() for p in result}

    built_in = PHRASE_LIBRARY.get(label, {}).get(context, [])
    for phrase in list(built_in) + GENERIC_PHRASES[context]:
        if len(result) >= limit:
            break
        if phrase.lower() not in seen:
            result.append(phrase)
            seen.add(phrase.lower())

    return result


def get_supported_labels():
    """Return the labels that have their own built-in phrases (useful for
    checking that the classifier's class names match this library)."""
    return sorted(PHRASE_LIBRARY.keys())


if __name__ == "__main__":
    # Quick manual test (uses a temporary file, so nothing is left behind)
    import tempfile

    CUSTOM_PHRASES_FILE = os.path.join(tempfile.mkdtemp(), "demo.json")

    print("Supported labels:", get_supported_labels())
    add_custom_phrase("My laptop is called Bob.", label="laptop")
    add_custom_phrase("I need to go to the toilet.")

    print("\nSuggestions for 'laptop':")
    for p in suggest_phrases("laptop"):
        print("  -", p)

    print("\nSuggestions for 'banana' (unknown object):")
    for p in suggest_phrases("banana"):
        print("  -", p)

    print("\nMy phrases (no object needed):")
    for p in get_custom_phrases():
        print("  -", p)