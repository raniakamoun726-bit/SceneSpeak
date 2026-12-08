"""
phrases.py - Phrase module for SceneSpeak.

Two kinds of phrases:

1. Object-based suggestions  -> suggest_phrases(label, context="general")
   Shown after the app recognises the selected object. Order:
     1. the user's own phrases linked to that object
     2. built-in phrases for that object in the chosen context
        (only if a specific context such as "library" was chosen)
     3. built-in "general" phrases for that object (useful anywhere)
     4. generic phrases for the chosen context
     5. generic "general" phrases

   The context is OPTIONAL. The default is "general", whose phrases are
   useful regardless of where the user is. If a context has no phrases for
   an object, the object's general phrases are still returned.

2. Custom phrases the user writes themselves
   - Linked to an object:  add_custom_phrase("text", label="laptop")
   - General (any time, no object needed):  add_custom_phrase("text")
     and read them with get_custom_phrases()

Custom phrases are saved in custom_phrases.json (next to this file), so
they are still there after the program is closed. Do NOT commit that file
to GitHub (add it to .gitignore). Custom phrases do not depend on context:
they are always shown.

The built-in labels follow the dataset class list, version 1 (10 classes):
laptop, chair, whiteboard, desk, book, backpack, mobile phone, bottle,
coffee cup, door. Labels are lowercase with spaces. If the class list
changes, add, rename or remove keys in PHRASE_LIBRARY.
"""

import json
import os

DEFAULT_CONTEXT = "general"
MAX_PHRASE_LENGTH = 200

# Where custom phrases are saved. Tests can change this variable.
CUSTOM_PHRASES_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "custom_phrases.json"
)

# ---------------------------------------------------------------------------
# Built-in phrases
# ---------------------------------------------------------------------------

# label -> context -> list of phrases
#
# Rules for adding an object:
#   - ALWAYS give it a "general" list (phrases that make sense anywhere).
#   - Add the other contexts only where there is something more specific
#     to say. A missing context is fine: the general phrases are used.
PHRASE_LIBRARY = {
    "laptop": {
        "general": [
            "My laptop is not working.",
            "Can you help me with my laptop, please?",
            "May I borrow a charger, please?",
            "Please wait, I am typing my answer.",
            "May I use my laptop to type what I want to say?",
        ],
        "classroom": [
            "Can I use my laptop to answer?",
            "Could you share the slides with me, please?",
        ],
        "library": [
            "May I use my laptop here?",
            "Is there a power socket nearby?",
            "Where is the quiet study area?",
        ],
        "cafeteria": [
            "Is there a power socket near this table?",
            "Could you watch my laptop for a moment, please?",
        ],
        "home": [
            "Could you pass me my laptop, please?",
            "Can you help me connect to the Wi-Fi?",
        ],
    },
    "chair": {
        "general": [
            "May I have a chair, please?",
            "Can I sit here?",
            "Could you move the chair for me, please?",
            "I would like to sit down.",
        ],
        "classroom": [
            "I need a chair closer to the front.",
        ],
        "library": [
            "Is this seat free?",
            "May I sit at this table?",
        ],
        "cafeteria": [
            "Is this seat taken?",
            "May I sit with you?",
        ],
        "home": [
            "Could you bring me a chair, please?",
            "Please move the chair closer to the table.",
        ],
    },
    "whiteboard": {
        "general": [
            "I cannot see the whiteboard.",
            "Could you write that down for me, please?",
            "Can you repeat what is on the whiteboard?",
            "Could you write it larger, please?",
            "May I take a photo of the whiteboard?",
        ],
        "classroom": [
            "Could you write that on the whiteboard, please?",
            "Could you leave it up a little longer, please?",
        ],
        # No library / cafeteria / home phrases on purpose: the general
        # phrases above are used instead.
    },
    "desk": {
        "general": [
            "Is this desk free?",
            "May I put my things on this desk?",
            "Could you clear some space on the desk, please?",
            "Could you bring that to my desk, please?",
            "I need more space to work.",
        ],
        "classroom": [
            "May I sit at this desk?",
            "Could you move my desk closer to the front, please?",
        ],
        "library": [
            "May I use this desk to study?",
            "Is this desk reserved?",
        ],
        "home": [
            "Please do not move the things on my desk.",
            "Could you tidy my desk, please?",
        ],
    },
    "book": {
        "general": [
            "May I borrow this book, please?",
            "Could you read this page to me, please?",
            "Could you find this page for me, please?",
            "Please pass me that book.",
            "What is this book about?",
        ],
        "classroom": [
            "Which page are we on?",
            "Could you show me the page number, please?",
        ],
        "library": [
            "Is this book available to borrow?",
            "How long can I keep this book?",
            "Where do I return this book?",
        ],
        "home": [
            "Could you read this book to me?",
            "Please put the book back on the shelf.",
        ],
    },
    "backpack": {
        "general": [
            "That is my backpack.",
            "Could you pass me my backpack, please?",
            "Could you help me with my backpack, please?",
            "I need something from my backpack.",
            "Could you look after my backpack for a moment?",
        ],
        "classroom": [
            "May I put my backpack here?",
            "Could you help me find my bag?",
        ],
        "library": [
            "Is there a locker for my backpack?",
            "May I bring my backpack in?",
        ],
        "cafeteria": [
            "Could you watch my backpack while I order?",
            "May I put my backpack on this chair?",
        ],
        "home": [
            "Could you pack my backpack, please?",
            "Please put my backpack by the door.",
        ],
    },
    "mobile phone": {
        "general": [
            "May I use my phone, please?",
            "Could you pass me my phone, please?",
            "Can you call someone for me, please?",
            "My phone is not working.",
            "May I borrow a phone charger, please?",
        ],
        "classroom": [
            "May I use my phone to type my answer?",
            "May I take a photo of the board?",
        ],
        "library": [
            "Could you tell me the Wi-Fi password, please?",
            "May I take a quick call outside?",
        ],
        "cafeteria": [
            "May I show you my order on my phone?",
            "Could you scan this code for me, please?",
        ],
        "home": [
            "Could you help me call my family?",
            "Please charge my phone for me.",
        ],
    },
    "bottle": {
        "general": [
            "May I have some water, please?",
            "Could you open this bottle for me, please?",
            "Could you pass me that bottle, please?",
            "I am thirsty.",
            "Could you refill my bottle, please?",
        ],
        "classroom": [
            "May I go and refill my bottle?",
        ],
        "library": [
            "May I drink water here?",
        ],
        "cafeteria": [
            "Could I have a bottle of water, please?",
            "Where can I refill my bottle?",
        ],
        "home": [
            "Please put my bottle in the fridge.",
        ],
    },
    "coffee cup": {
        "general": [
            "May I have a hot drink, please?",
            "Could you refill my cup, please?",
            "Could you pass me my cup, please?",
            "Be careful, it is hot.",
            "Could you hold my cup for a moment, please?",
        ],
        "classroom": [
            "May I bring my drink into the room?",
        ],
        "library": [
            "Are drinks allowed in here?",
        ],
        "cafeteria": [
            "Could I have a coffee, please?",
            "No sugar, please.",
            "How much is a coffee?",
        ],
        "home": [
            "Could you make me a coffee, please?",
            "My cup is empty.",
        ],
    },
    "door": {
        "general": [
            "Could you open the door for me, please?",
            "Could you close the door, please?",
            "I would like to go out.",
            "Please hold the door.",
            "Is this the way out?",
        ],
        "classroom": [
            "May I go out, please?",
            "Could you leave the door open, please?",
            "Is this the right room?",
        ],
        "library": [
            "Where is the exit?",
            "Please close the door quietly.",
        ],
        "cafeteria": [
            "Where is the entrance?",
        ],
        "home": [
            "Someone is at the door.",
            "Please lock the door.",
            "Please leave the door open.",
        ],
    },
}

# Phrases that do not depend on any object. Used when the label is unknown,
# or to fill up the list when there are fewer phrases than `limit`.
GENERIC_PHRASES = {
    "general": [
        "Excuse me, I need help.",
        "Can you repeat that, please?",
        "I have a question.",
        "Please wait a moment.",
        "Thank you.",
    ],
    "classroom": [
        "May I ask a question?",
        "Could you explain that again, please?",
    ],
    "library": [
        "Where can I find this book?",
        "Could you help me find something, please?",
    ],
    "cafeteria": [
        "May I order this, please?",
        "What is in this dish, please?",
        "Where do I pay?",
    ],
    "home": [
        "Could you help me, please?",
        "I am hungry.",
        "I would like some water, please.",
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


def _resolve_context(context):
    """Return a known context name. Missing or unknown -> "general"."""
    context = normalize_label(context)
    if context in GENERIC_PHRASES:
        return context
    return DEFAULT_CONTEXT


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

    `context` is optional. The default, "general", gives phrases that are
    useful anywhere. A specific context ("classroom", "library",
    "cafeteria", "home") puts more specific phrases first, followed by the
    object's general phrases, so nothing is lost if that context has no
    phrases for the object. An unknown context is treated as "general".

    Order: the user's own phrases for this object (always included, never
    cut by `limit`), then built-in phrases up to `limit`.

    Always returns a non-empty list, so the UI never has to handle an
    empty result.
    """
    label = normalize_label(label)
    context = _resolve_context(context)

    result = get_custom_phrases(label) if label else []
    seen = {p.lower() for p in result}

    object_phrases = PHRASE_LIBRARY.get(label, {})
    candidates = []
    if context != DEFAULT_CONTEXT:
        candidates += object_phrases.get(context, [])
    candidates += object_phrases.get(DEFAULT_CONTEXT, [])
    if context != DEFAULT_CONTEXT:
        candidates += GENERIC_PHRASES[context]
    candidates += GENERIC_PHRASES[DEFAULT_CONTEXT]

    for phrase in candidates:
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


def get_supported_contexts():
    """Return the contexts that can be passed to suggest_phrases()."""
    return sorted(GENERIC_PHRASES.keys())


if __name__ == "__main__":
    # Quick manual test (uses a temporary file, so nothing is left behind)
    import tempfile

    CUSTOM_PHRASES_FILE = os.path.join(tempfile.mkdtemp(), "demo.json")

    print("Supported labels:  ", get_supported_labels())
    print("Supported contexts:", get_supported_contexts())

    add_custom_phrase("My laptop is called Bob.", label="laptop")
    add_custom_phrase("I need to go to the toilet.")

    for lbl, ctx in [("laptop", "general"), ("laptop", "library"),
                     ("whiteboard", "cafeteria"), ("banana", "home")]:
        print(f"\n{lbl} / {ctx}:")
        for p in suggest_phrases(lbl, ctx):
            print("  -", p)

    print("\nMy phrases (no object needed):")
    for p in get_custom_phrases():
        print("  -", p)