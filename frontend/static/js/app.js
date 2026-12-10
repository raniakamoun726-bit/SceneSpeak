/* =========================================================
   app.js
   The SceneSpeak flow:
   home -> select (circle it) -> result (what is it?) -> phrases -> say
   plus "My phrases" from the home screen.

   The user can circle up to 3 things. Each one becomes an "object":
   { crop: { blob, url }, label, result }. The tabs on "What is it?"
   and "What to say" switch between them (state.active).
   ========================================================= */

(() => {
  const MAX_OBJECTS = 3;
  const PLACES_KEY = "scenespeak-places";

  const state = {
    context: "general",   // optional place; "general" = anywhere, or a place the user typed
    knownContexts: ["general"],
    customPlaces: [],     // places the user typed before (kept on this device)
    labels: [],           // object labels the phrase module knows
    objects: [],          // the circled things
    active: 0,            // which object the screens show
    phrase: "",           // the phrase being said
    sayFrom: "phrases",   // where "back" goes from the say screen
  };
  try { state.customPlaces = JSON.parse(localStorage.getItem(PLACES_KEY)) || []; } catch (e) { /* none yet */ }

  const activeObject = () => state.objects[state.active] || { label: null, crop: null };

  // Where each back button leads
  const BACK = { select: "home", result: "select", phrases: "result", myphrases: "home" };

  // Remove the splash after its animation
  setTimeout(() => $("#splash")?.remove(), 1700);

  /* =================== HOME: place (optional) =================== */
  function placeName(ctx) { return ctx === "general" ? "General" : Labels.pretty(ctx); }

  function renderContexts() {
    const builtIn = state.knownContexts;
    const typed = state.customPlaces.filter(p => !builtIn.includes(p));
    const chip = (ctx, icon) => `
      <button type="button" class="chip" data-ctx="${UI.esc(ctx)}" aria-pressed="${ctx === state.context}">
        <span class="emoji">${icon}</span>${UI.esc(placeName(ctx))}
      </button>`;
    $("#contexts").innerHTML =
      builtIn.map(c => chip(c, Labels.contextIcon(c))).join("") +
      typed.map(c => chip(c, "📍")).join("") +
      `<button type="button" class="chip" data-other aria-pressed="false" aria-expanded="${!$("#place-form").hidden}">
        <span class="emoji">✏️</span>Somewhere else
      </button>`;
    // Be honest: phrases.py only has phrases for its own places
    const note = $("#place-note");
    const isTyped = !builtIn.includes(state.context);
    note.hidden = !isTyped;
    if (isTyped) note.textContent = `Phrases for "${placeName(state.context)}" use the General list for now.`;
  }

  async function loadContexts() {
    try {
      const data = await Api.contexts();
      state.knownContexts = [data.default, ...data.contexts.filter(c => c !== data.default)];
    } catch (e) { /* server not reachable: "general" only */ }
    renderContexts();
  }

  $("#contexts").addEventListener("click", e => {
    const b = e.target.closest(".chip"); if (!b) return;
    if (b.hasAttribute("data-other")) {
      const form = $("#place-form");
      form.hidden = !form.hidden;
      renderContexts();
      if (!form.hidden) $("#place-input").focus();
      return;
    }
    state.context = b.dataset.ctx;
    $("#place-form").hidden = true;
    renderContexts();
  });

  $("#place-form").addEventListener("submit", e => {
    e.preventDefault();
    const typed = $("#place-input").value.trim().replace(/\s+/g, " ").toLowerCase();
    if (!typed) { $("#place-input").focus(); return; }
    state.context = typed;
    if (!state.knownContexts.includes(typed)) {
      state.customPlaces = [typed, ...state.customPlaces.filter(p => p !== typed)].slice(0, 3);
      try { localStorage.setItem(PLACES_KEY, JSON.stringify(state.customPlaces)); } catch (err) { /* not important */ }
    }
    $("#place-input").value = "";
    $("#place-form").hidden = true;
    renderContexts();
  });

  /* =================== HOME: photo =================== */
  function openPhoto(src) {
    const img = $("#photo");
    img.onload = () => { UI.go("select"); };
    img.onerror = () => UI.toast("That photo could not be opened. Try another one.");
    img.src = src;
  }
  ["#photo-camera", "#photo-gallery"].forEach(sel => $(sel).addEventListener("change", e => {
    const file = e.target.files[0];
    if (file) openPhoto(URL.createObjectURL(file));
    e.target.value = "";
  }));
  $("#try-sample").addEventListener("click", () => openPhoto("static/img/sample-desk.svg"));
  $("#open-myphrases").addEventListener("click", () => UI.go("myphrases"));

  /* =================== SELECT (circle it) =================== */
  function updateSelectButtons() {
    const n = lasso.count;
    $("#use-area").disabled = n === 0;
    $("#use-area").textContent = n > 1 ? `Use these ${n} areas` : "Use this area";
    $("#undo-area").disabled = n === 0;
  }
  const lasso = new Lasso($("#photo"), $("#lasso"), status => {
    updateSelectButtons();
    $("#draw-hint").classList.toggle("gone", lasso.count > 0 || status === "drawing");
    if (status === "too-small") UI.toast("Draw a bigger circle around the object.");
    if (status === "limit") UI.toast(`You can circle up to ${MAX_OBJECTS} things. Undo one to change it.`);
  }, MAX_OBJECTS);
  UI.onEnter("select", () => { lasso.clear(); lasso.fit(); });
  $("#undo-area").addEventListener("click", () => lasso.undo());
  $("#whole-photo").addEventListener("click", () => lasso.selectAll());
  $("#use-area").addEventListener("click", async () => {
    const crops = await lasso.crops();
    state.objects = crops.map(crop => ({ crop, label: null, result: null }));
    state.active = 0;
    UI.go("result");
    recognise();
  });

  /* =================== Object tabs (shared by two screens) =================== */
  function renderTabs(containerSel) {
    const box = $(containerSel);
    box.hidden = state.objects.length < 2;
    box.innerHTML = state.objects.map((o, i) => `
      <button type="button" class="object-tab" role="tab" data-i="${i}" aria-selected="${i === state.active}">
        <span class="num">${i + 1}</span><img src="${o.crop.url}" alt="">
        ${o.label === null ? "Choose" : UI.esc(o.label ? Labels.pretty(o.label) : "Something else")}
      </button>`).join("");
  }
  function onTab(containerSel, render) {
    $(containerSel).addEventListener("click", e => {
      const b = e.target.closest(".object-tab"); if (!b) return;
      state.active = +b.dataset.i;
      render();
    });
  }

  /* =================== RESULT (what is it?) =================== */
  async function loadLabels() {
    if (state.labels.length) return state.labels;
    try { state.labels = (await Api.labels()).labels; } catch (e) { state.labels = Object.keys(LABEL_ICONS); }
    return state.labels;
  }

  function renderLabelGrid(selected) {
    const items = [...state.labels, ""]; // "" = something else
    $("#labels").innerHTML = items.map(l => `
      <button type="button" class="label-btn" data-label="${UI.esc(l)}" aria-pressed="${l === selected}">
        <span class="emoji">${l ? Labels.icon(l) : "❔"}</span>${l ? UI.esc(Labels.pretty(l)) : "Something else"}
      </button>`).join("");
  }

  function renderResult() {
    const o = activeObject();
    renderTabs("#result-tabs");
    $("#crop-img").src = o.crop ? o.crop.url : "";
    const r = o.result;
    if (o.label !== null && (!r || r.label !== o.label)) {
      // the user picked something other than the prediction
      $("#guess").innerHTML = `<p class="guess-status">You chose</p>
        <p class="guess-label">${o.label ? Labels.icon(o.label) + " " + UI.esc(Labels.pretty(o.label)) : "❔ Something else"}</p>`;
      $("#label-title").textContent = "Change what it is";
    } else if (r && r.label) {
      const conf = r.placeholder
        ? `<span class="pill amber">Temporary prediction</span>` // until the TensorFlow model is ready
        : (r.confidence != null ? `<span class="pill blue">${Math.round(r.confidence * 100)}% sure</span>` : "");
      $("#guess").innerHTML = `<p class="guess-status">This looks like</p>
        <p class="guess-label">${Labels.icon(r.label)} ${UI.esc(Labels.pretty(r.label))}</p>
        <div class="guess-meta">${conf}</div>`;
      $("#label-title").textContent = "Not right? Choose what it is";
    } else {
      $("#guess").innerHTML = `<p class="guess-status">${r && r.failed ? "Could not reach the app server." : "What did you circle?"}</p>
        <div class="guess-meta"><span class="pill amber">${r && r.failed ? "Offline" : "No prediction"}</span></div>`;
      $("#label-title").textContent = "Choose what it is";
    }
    renderLabelGrid(o.label);
    const missing = state.objects.filter(x => x.label === null).length;
    $("#confirm-label").disabled = missing > 0;
    $("#confirm-label").textContent = missing > 0 && state.objects.length > 1 ? `Choose what number ${state.objects.findIndex(x => x.label === null) + 1} is` : "Yes, show phrases";
  }

  async function recognise() {
    const o0 = activeObject();
    $("#crop-img").src = o0.crop.url;
    renderTabs("#result-tabs");
    $("#scan").classList.add("on");
    $("#guess").innerHTML = `<p class="guess-status">Looking at your photo…</p>`;
    $("#label-group").hidden = true;
    $("#result-bar").hidden = true;

    const wait = new Promise(r => setTimeout(r, 900)); // let the scan animation play
    await Promise.all([wait, loadLabels(), ...state.objects.map(async o => {
      try { o.result = await Api.predict(o.crop.blob); o.label = o.result.label || null; }
      catch (e) { o.result = { label: null, failed: true }; o.label = null; }
    })]);
    $("#scan").classList.remove("on");
    $("#label-group").hidden = false;
    $("#result-bar").hidden = false;
    renderResult();
  }

  onTab("#result-tabs", renderResult);
  $("#labels").addEventListener("click", e => {
    const b = e.target.closest(".label-btn"); if (!b) return;
    activeObject().label = b.dataset.label;
    renderResult();
  });
  $("#confirm-label").addEventListener("click", () => { state.active = 0; UI.go("phrases"); });

  /* =================== PHRASES =================== */
  function phraseItem(text, opts = {}) {
    return `<li class="phrase-item">
      <button type="button" class="phrase-main" data-say="${UI.esc(text)}">
        ${opts.mine ? '<span class="phrase-tag">Mine</span>' : ""}${UI.esc(text)}
      </button>
      <button type="button" class="phrase-say" data-speak="${UI.esc(text)}" aria-label="Read aloud: ${UI.esc(text)}">${UI.icon("speak")}</button>
      ${opts.removable ? `<button type="button" class="phrase-del" data-remove="${UI.esc(text)}" aria-label="Delete: ${UI.esc(text)}">${UI.icon("trash", "sm")}</button>` : ""}
    </li>`;
  }

  async function renderPhrases() {
    const o = activeObject();
    const label = o.label || "";
    renderTabs("#phrase-tabs");
    $("#object-thumb").src = o.crop ? o.crop.url : "static/img/logo.svg";
    $("#object-name").textContent = label ? Labels.pretty(label) : "Something else";
    $("#write-save-label").textContent = label ? `Save it for "${Labels.pretty(label)}" next time` : "Save it to My phrases";
    const list = $("#phrase-list");
    list.innerHTML = `<li class="empty-note">Finding phrases…</li>`;
    try {
      const { phrases, custom } = await Api.phrases(label, state.context);
      const mine = new Set(custom.map(p => p.toLowerCase()));
      list.innerHTML = phrases.map(p => phraseItem(p, { mine: mine.has(p.toLowerCase()), removable: mine.has(p.toLowerCase()) })).join("");
    } catch (e) {
      list.innerHTML = `<li class="empty-note">Phrases could not be loaded. Check that the app server is running.</li>`;
    }
  }
  UI.onEnter("phrases", renderPhrases);
  onTab("#phrase-tabs", renderPhrases);
  $("#object-chip").addEventListener("click", () => UI.go("result", "back"));

  // Tap a phrase to open it big; tap the speaker to hear it right away
  function bindPhraseList(listSel, from) {
    $(listSel).addEventListener("click", async e => {
      const say = e.target.closest("[data-say]"), speak = e.target.closest("[data-speak]"), del = e.target.closest("[data-remove]");
      if (say) { state.phrase = say.dataset.say; state.sayFrom = from; UI.go("say"); }
      if (speak) speakWith(speak.dataset.speak, speak);
      if (del) {
        const label = from === "phrases" ? (activeObject().label || null) : null;
        try { await Api.customRemove(del.dataset.remove, label); UI.toast("Phrase deleted."); } catch (err) { UI.toast("Could not delete. Try again."); }
        from === "phrases" ? renderPhrases() : renderMyPhrases();
      }
    });
  }
  bindPhraseList("#phrase-list", "phrases");

  $("#write-input").addEventListener("input", e => { $("#write-use").disabled = !e.target.value.trim(); });
  $("#write-form").addEventListener("submit", async e => {
    e.preventDefault();
    const text = $("#write-input").value.trim();
    if (!text) return;
    if ($("#write-save").checked) {
      try { await Api.customAdd(text, activeObject().label || null); } catch (err) { UI.toast("Could not save, but you can still use it."); }
    }
    $("#write-input").value = ""; $("#write-use").disabled = true;
    state.phrase = text; state.sayFrom = "phrases";
    UI.go("say");
  });

  /* =================== SAY IT =================== */
  function speakWith(text, button) {
    const stopBtn = $("#stop-btn");
    Speech.speak(text, {
      onStart: () => { button.classList.add("speaking"); stopBtn.disabled = false; },
      onEnd: () => { button.classList.remove("speaking"); stopBtn.disabled = true; },
    }).catch(err => UI.toast(err.message));
  }

  // Speech controls: speed and volume are remembered on this device
  function renderSpeechControls() {
    // The voice picker is only useful for server voices. Speed and volume
    // remain available with either Gemini audio or the browser voice.
    $$("#rate-group button").forEach(b => b.setAttribute("aria-checked", Math.abs(+b.dataset.rate - Speech.settings.rate) < 0.01));
    $("#volume").value = Speech.settings.volume;
    Speech.ready.then(() => {
      const voices = Speech.voices();
      $("#voice-row").hidden = voices.length < 2;
      $("#voice-group").innerHTML = voices.map(v =>
        `<button role="radio" tabindex="${v === Speech.settings.voice ? "0" : "-1"}" data-voice="${UI.esc(v)}" aria-checked="${v === Speech.settings.voice}">${UI.esc(v)}</button>`).join("");
      $("#speech-source").textContent = Speech.source();
    });
  }
  window.addEventListener("scenespeak:speech-source-change", () => {
    $("#speech-source").textContent = Speech.source();
    $("#voice-row").hidden = true;
  });
  $("#voice-group").addEventListener("click", e => {
    const b = e.target.closest("[data-voice]"); if (!b) return;
    Speech.setVoice(b.dataset.voice);
    renderSpeechControls();
    speakWith(state.phrase, $("#speak-btn")); // let the user hear the new voice right away
  });
  $("#voice-group").addEventListener("keydown", e => {
    if (!["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"].includes(e.key)) return;
    const radios = [...$("#voice-group").querySelectorAll('[role="radio"]')];
    const current = radios.indexOf(document.activeElement);
    if (current < 0 || radios.length < 2) return;
    e.preventDefault();
    radios[(current + (e.key === "ArrowLeft" || e.key === "ArrowUp" ? -1 : 1) + radios.length) % radios.length].click();
  });
  $("#rate-group").addEventListener("click", e => {
    const b = e.target.closest("[data-rate]"); if (!b) return;
    Speech.setRate(+b.dataset.rate);
    renderSpeechControls();
  });
  $("#volume").addEventListener("input", e => Speech.setVolume(+e.target.value));
  $("#stop-btn").addEventListener("click", () => Speech.stop());

  UI.onEnter("say", () => {
    $("#say-text").textContent = state.phrase;
    const label = activeObject().label;
    $("#say-object").textContent = state.sayFrom === "myphrases" ? "⭐ My phrase" : `${Labels.icon(label)} ${label ? Labels.pretty(label) : "Something else"}`;
    const card = $("#say-card"); card.style.animation = "none"; void card.offsetWidth; card.style.animation = "";
    renderSpeechControls();
    Speech.prefetch(state.phrase);
  });
  $("#speak-btn").addEventListener("click", e => speakWith(state.phrase, e.currentTarget));
  $("#say-other").addEventListener("click", () => UI.go(state.sayFrom, "back"));
  $("#say-new").addEventListener("click", () => { Speech.stop(); UI.go("home", "back"); });

  /* =================== MY PHRASES =================== */
  async function renderMyPhrases() {
    const list = $("#my-list");
    try {
      const { phrases } = await Api.customList();
      list.innerHTML = phrases.map(p => phraseItem(p, { removable: true })).join("")
        || `<li class="empty-note">No phrases yet. Add one below.</li>`;
    } catch (e) {
      list.innerHTML = `<li class="empty-note">Could not load your phrases. Check that the app server is running.</li>`;
    }
  }
  UI.onEnter("myphrases", renderMyPhrases);
  bindPhraseList("#my-list", "myphrases");
  $("#my-form").addEventListener("submit", async e => {
    e.preventDefault();
    const input = $("#my-input"), text = input.value.trim();
    if (!text) return;
    try {
      const { added } = await Api.customAdd(text);
      UI.toast(added ? "Saved to My phrases." : "That phrase is already saved.");
    } catch (err) { UI.toast("Could not save. Try again."); }
    input.value = "";
    renderMyPhrases();
  });

  /* =================== Navigation =================== */
  $$("[data-back]").forEach(b => b.addEventListener("click", () => {
    const from = UI.currentScreen();
    Speech.stop();
    UI.go(from === "say" ? state.sayFrom : (BACK[from] || "home"), "back");
  }));
  UI.onEnter("result", () => { if (state.objects.length && !$("#scan").classList.contains("on")) renderResult(); });

  // A tiny vibration when a choice is tapped (Android)
  document.addEventListener("click", e => {
    if (e.isTrusted && navigator.vibrate && e.target.closest(".chip, .label-btn, .object-tab, .phrase-main, .phrase-say, .speak-btn")) {
      try { navigator.vibrate(8); } catch (err) { /* not supported */ }
    }
  });

  loadContexts();
  loadLabels();
  UI.go("home");
})();
