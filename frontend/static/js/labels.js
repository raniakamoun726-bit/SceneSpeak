/* =========================================================
   labels.js
   How each object label is shown in the interface.
   Labels match ml/class_list.py and communication/phrases.py
   (lowercase with spaces). A label that is not listed here still
   works: it gets a default icon.
   ========================================================= */

const LABEL_ICONS = {
  "laptop": "💻",
  "chair": "🪑",
  "whiteboard": "📋",
  "desk": "🗄️",
  "book": "📚",
  "backpack": "🎒",
  "mobile phone": "📱",
  "bottle": "🧴",
  "coffee cup": "☕",
  "door": "🚪",
};

const CONTEXT_ICONS = {
  "general": "✨",
  "classroom": "🏫",
  "library": "📖",
  "cafeteria": "🍽️",
  "home": "🏠",
};

const Labels = {
  icon: label => LABEL_ICONS[label] || "🔎",
  contextIcon: ctx => CONTEXT_ICONS[ctx] || "📍",
  /* "mobile phone" -> "Mobile phone" */
  pretty: label => label ? label.charAt(0).toUpperCase() + label.slice(1) : "",
};
