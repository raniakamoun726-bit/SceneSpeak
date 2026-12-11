"""
phrases.py - Phrase module for SceneSpeak.

What it does:
1. suggest_phrases(label) gives phrases for the recognised object.
2. Users can save their own phrases with add_custom_phrase().
   They are saved in custom_phrases.json (do not upload it to GitHub).

Context is optional. The default is "general".
Labels are lowercase with spaces, for example "mobile phone".
"""

import json
import os

DEFAULT_CONTEXT = "general"
MAX_PHRASE_LENGTH = 200

# File where the user's phrases are saved (the tests change this).
CUSTOM_PHRASES_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "custom_phrases.json"
)

# ---------------------------------------------------------------------------
# Built-in phrases
# ---------------------------------------------------------------------------

# Built-in phrases: label -> context -> list of phrases.
# Every object needs a "general" list. The other contexts are optional.

PHRASE_LIBRARY = {
    "laptop": {
        "general": [
            "My laptop is not working.",
            "Can you help me with my laptop, please?",
            "May I borrow a charger, please?",
            "May I use my laptop to type what I want to say?",
            "My laptop battery is running low.",
            "Can you help me connect to the Wi-Fi?",
        ],
        "classroom": [
            "Can I use my laptop to answer?",
            "Could you share the slides with me, please?",
            "Could you open the presentation, please?",
        ],
        "library": [
            "May I use my laptop here?",
            "Is there a power socket nearby?",
            "Where is the quiet study area?",
        ],
        "cafeteria": [
            "Is there a power socket near this table?",
            "Could you keep an eye on my laptop for a moment?",
        ],
        "home": [
            "Could you pass me my laptop, please?",
            "Could you turn on the Wi-Fi, please?",
        ],
    },

    "chair": {
        "general": [
            "May I have a chair, please?",
            "Can I sit here?",
            "Could you move the chair for me, please?",
            "Could you adjust this chair for me?",
            "Is there a more comfortable chair available?",
        ],
        "classroom": [
            "I need a chair closer to the front.",
            "Could I have a chair near the door?",
            "Could you move this chair closer to me?",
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
            "Could you write that on the board for me, please?",
            "Can you repeat what is on the whiteboard?",
            "Could you write it in larger letters, please?",
            "May I take a photo of the whiteboard?",
            "Could you explain what is written on the board?",
        ],
        "classroom": [
            "Could you leave it up a little longer, please?",
            "Could you erase the board, please?",
        ],
    },

    "desk": {
        "general": [
            "Is this desk free?",
            "May I put my things on this desk?",
            "Could you clear some space on the desk, please?",
            "Could you put that on my desk, please?",
            "I need more space to work.",
            "Could you help me organise my desk?",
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
            "Could you pass me that book, please?",
            "What is this book about?",
            "I cannot find my book.",
        ],
        "classroom": [
            "Which page are we on?",
            "Could you show me the page number, please?",
            "Could you tell me which chapter we are studying?",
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
            "Could you pass me my backpack, please?",
            "Could you help me carry my backpack, please?",
            "I need something from my backpack.",
            "Could you look after my backpack for a moment?",
            "I cannot find my backpack.",
            "My backpack is too heavy.",
        ],
        "classroom": [
            "May I put my backpack here?",
            "Where should I put my backpack?",
            "May I put my backpack under the desk?",
        ],
        "library": [
            "Is there a locker for my backpack?",
            "May I bring my backpack in?",
            "Where can I store my backpack?",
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
            "My phone is not working.",
            "My phone battery is low.",
            "I cannot find my phone.",
            "Could you turn up the volume on my phone, please?",
        ],
        "classroom": [
            "May I use my phone to type my answer?",
            "May I take a photo of the board?",
            "Could I use my phone to look up something?",
        ],
        "library": [
            "Could you tell me the Wi-Fi password, please?",
            "May I take a quick call outside?",
            "Where can I charge my phone?",
        ],
        "cafeteria": [
            "May I show you my order on my phone?",
            "Could you help me scan this QR code?",
            "Can I pay using my phone?",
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
            "Is there any drinking water available?",
        ],
        "classroom": [
            "May I go and refill my bottle?",
            "May I leave my bottle here?",
        ],
        "library": [
            "May I drink water here?",
        ],
        "cafeteria": [
            "Could I have a bottle of cold water, please?",
            "Where can I refill my bottle?",
            "Is this water free?",
        ],
        "home": [
            "Please put my bottle in the fridge.",
        ],
    },

    "coffee cup": {
        "general": [
            "Could you fill my cup, please?",
            "Could you pass me my coffee cup, please?",
            "My coffee is too hot.",
            "Could you hold my cup for a moment, please?",
            "My cup is empty.",
        ],
        "classroom": [
            "May I bring my drink into the room?",
        ],
        "library": [
            "Are drinks allowed in here?",
        ],
        "cafeteria": [
            "Could I have a cup of coffee, please?",
            "Could I have coffee without sugar?",
            "Could I have less ice in my drink?",
        ],
        "home": [
            "Could you make me a cup of coffee, please?",
            "Could you wash my cup, please?",
        ],
    },

    "door": {
        "general": [
            "Could you open the door for me, please?",
            "Could you close the door, please?",
            "May I go outside, please?",
            "Please hold the door.",
            "Is this the way out?",
        ],
        "classroom": [
            "May I leave the classroom, please?",
            "Could you leave the door open, please?",
            "Is this the right room?",
        ],
        "library": [
            "Where is the nearest exit?",
            "Could you close the door quietly, please?",
        ],
        "cafeteria": [
            "Where is the entrance?",
        ],
        "home": [
            "Someone is knocking at the door.",
            "Could you lock the door, please?",
            "Please leave the door open.",
        ],
    },
}


GENERIC_PHRASES = {
    "general": [
        "Excuse me, I need help.",
        "Can you repeat that, please?",
        "I have a question.",
        "I do not understand.",
        "Could you speak more slowly, please?",
        "Thank you.",
        "Please wait a moment.",
    ],
    "classroom": [
        "May I ask a question?",
        "Could you explain that again, please?",
        "I do not understand this topic.",
        "Could you give me an example, please?",
    ],
    "library": [
        "Where can I find this book?",
        "Could you help me find something, please?",
        "Where can I study quietly?",
        "Is there a computer I can use?",
    ],
    "cafeteria": [
        "May I order this, please?",
        "What is in this dish, please?",
        "Where do I pay?",
        "Could I see the menu, please?",
    ],
    "home": [
        "Could you help me, please?",
        "I am hungry.",
        "I would like some water, please.",
        "I am tired.",
    ],
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def normalize_label(label):
    #Normalize the label, return same format of laber

    if not label:
        return ""
    
    label = str(label).strip().lower().replace("_", " ").replace("-", " ")
    
    return " ".join(label.split())


def _clean_phrase(phrase):
    #Remove extra space and ensure phrase under limited length

    if not isinstance(phrase, str):
        return ""
    
    phrase = " ".join(phrase.split())

    if len(phrase) > MAX_PHRASE_LENGTH:
        return ""
    return phrase


def _resolve_context(context):
    #Check if the context is recorded list, else return general

    context = normalize_label(context)

    if context in GENERIC_PHRASES:
        return context
    return DEFAULT_CONTEXT


def _empty_store():
    return {"global": [], "objects": {}}


def _load_store():
    #Read the json file to get phrases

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
    #Save the phrases into json file using temp file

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
    #Return the list for this object or the general list if no label
    label = normalize_label(label)

    if not label:
        return store["global"]
    
    if label not in store["objects"]:
        store["objects"][label] = []

    return store["objects"][label]


# ---------------------------------------------------------------------------
# Custom phrases (written by the user)
# ---------------------------------------------------------------------------

def add_custom_phrase(phrase, label=None):
    #Add customer enterphrases into json file
    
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
    #Deleted specific phrase, delete object if it has no phrases left

    phrase = _clean_phrase(phrase)
    if not phrase:
        return False

    store = _load_store()
    bucket = _bucket(store, label)
    kept = [p for p in bucket if p.lower() != phrase.lower()]

    if len(kept) == len(bucket):
        return False

    #Change entire bucket list into kept
    bucket[:] = kept

    # Remove objects that have no phrases left
    store["objects"] = {k: v for k, v in store["objects"].items() if v}
    return _save_store(store)


def get_custom_phrases(label=None):
    #Return user saved phrases by label

    store = _load_store()
    label = normalize_label(label)
    if not label:
        return list(store["global"])
    return list(store["objects"].get(label, []))


# ---------------------------------------------------------------------------
# Object-based suggestions
# ---------------------------------------------------------------------------

def suggest_phrases(label, context=DEFAULT_CONTEXT, limit=5):
    """Return phrases for the recognised object.

    Priority:
    1. User's custom phrases
    2. Object-specific context phrases
    3. Object's general phrases
    4. Generic phrases

    Defaults to "general" for unknown contexts.
    Custom phrases are always included; limit applies to other phrases.
    """

    # Step 1: clean the inputs
    label = normalize_label(label)
    context = _resolve_context(context)

    # Step 2: start with the user's own phrases for this object
    result = get_custom_phrases(label) if label else []
    #Using set to store seen phrases
    seen = {p.lower() for p in result}   

    # Step 3: make a list of candidates, best first
    object_phrases = PHRASE_LIBRARY.get(label, {})
    candidates = []

    if context != DEFAULT_CONTEXT:
        candidates += object_phrases.get(context, [])
    candidates += object_phrases.get(DEFAULT_CONTEXT, [])

    if context != DEFAULT_CONTEXT:
        candidates += GENERIC_PHRASES[context]
    candidates += GENERIC_PHRASES[DEFAULT_CONTEXT]

    # Step 4: add candidates until we reach the limit
    for phrase in candidates:
        if len(result) >= limit:
            break
        if phrase.lower() not in seen:
            result.append(phrase)
            seen.add(phrase.lower())

    return result


def get_supported_labels():
    return sorted(PHRASE_LIBRARY.keys())


def get_supported_contexts():
    return sorted(GENERIC_PHRASES.keys())


if __name__ == "__main__":
    # Quick demo using a temporary file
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