/* =========================================================
   ui.js
   Small helpers shared by every screen: finding elements,
   switching screens with an animation, and toast messages.
   ========================================================= */

const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

const UI = (() => {
  const app = $("#app");
  const enterHooks = {}; // screen name -> function run each time the screen opens
  let current = null;

  function esc(str) {
    return String(str ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }

  function icon(name, cls = "") {
    return `<svg class="icon ${cls}"><use href="#i-${name}"/></svg>`;
  }

  function onEnter(name, fn) { enterHooks[name] = fn; }

  /* Show a screen. dir = "forward" or "back" (decides the slide direction). */
  function go(name, dir = "forward") {
    const next = $(`.screen[data-screen="${name}"]`);
    if (!next || next === current) return;
    app.dataset.dir = dir;
    const prev = current;
    if (prev) {
      prev.classList.remove("active");
      prev.classList.add("was-active");
      setTimeout(() => prev.classList.remove("was-active"), 600);
    }
    if (dir === "back") { next.classList.add("enter"); void next.offsetWidth; }
    next.classList.add("active");
    next.classList.remove("enter");
    current = next;
    const scroller = $(".scroll", next);
    if (scroller) scroller.scrollTop = 0;
    if (enterHooks[name]) enterHooks[name]();
    history.replaceState(null, "", "#" + name);
    const title = $(".topbar-title, .display", next);
    if (title) { title.setAttribute("tabindex", "-1"); title.focus({ preventScroll: true }); }
  }

  const currentScreen = () => (current ? current.dataset.screen : null);

  let toastTimer;
  function toast(message, ms = 2600) {
    const t = $("#toast");
    t.textContent = message;
    t.hidden = false;
    t.style.animation = "none"; void t.offsetWidth; t.style.animation = "";
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { t.hidden = true; }, ms);
  }

  return { esc, icon, go, onEnter, currentScreen, toast };
})();
