/* =========================================================
   app.js
   The SceneSpeak flow:
   home -> select (circle it) -> result (what is it?) -> phrases -> say
   plus "My phrases" from the home screen.
   ========================================================= */

(() => {
  const state = {
    context: "general",   // optional place; "general" = anywhere
    labels: [],           // object labels the phrase module knows
    crop: null,           // { blob, url } of the circled area
    label: null,          // the object the user confirmed
    phrase: "",           // the phrase being said
    sayFrom: "phrases",   // where "back" goes from the say screen
  };

  // Where each back button leads
  const BACK = { select: "home", result: "select", phrases: "result", myphrases: "home" };

  // Remove the splash after its animation
  setTimeout(() => $("#splash")?.remove(), 1700);

  /* =================== HOME =================== */
  async function loadContexts() {
    let contexts = ["general"];
    try {
      const data = await Api.contexts();
      contexts = [data.default, ...data.contexts.filter(c => c !== data.default)];
    } catch (e) { /* server not reachable: "general" only */ }
    $("#contexts").innerHTML = contexts.map(c => `
      <button type="button" class="chip" data-ctx="${UI.esc(c)}" aria-pressed="${c === state.context}">
        <span class="emoji">${Labels.contextIcon(c)}</span>${UI.esc(Labels.pretty(c))}
      </button>`).join("");
  }
  $("#contexts").addEventListener("click", e => {
    const b = e.target.closest(".chip"); if (!b) return;
    state.context = b.dataset.ctx;
    $$("#contexts .chip").forEach(x => x.setAttribute("aria-pressed", x === b));
  });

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
  const lasso = new Lasso($("#photo"), $("#lasso"), status => {
    $("#use-area").disabled = status !== "done";
    $("#draw-hint").classList.toggle("gone", status === "drawing" || status === "done");
    if (status === "too-small") UI.toast("Draw a bigger circle around the object.");
  });
  UI.onEnter("select", () => { lasso.clear(); lasso.fit(); });
  $("#redraw").addEventListener("click", () => lasso.clear());
  $("#whole-photo").addEventListener("click", () => lasso.selectAll());
  $("#use-area").addEventListener("click", async () => {
    state.crop = await lasso.crop();
    UI.go("result");
    recognise();
  });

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

  async function recognise() {
    $("#crop-img").src = state.crop.url;
    $("#scan").classList.add("on");
    $("#guess").innerHTML = `<p class="guess-status">Looking at your photo…</p>`;
    $("#label-group").hidden = true;
    $("#result-bar").hidden = true;
    state.label = null;

    const wait = new Promise(r => setTimeout(r, 900)); // let the scan animation play
    let result = null, failed = false;
    try { [result] = await Promise.all([Api.predict(state.crop.blob), wait, loadLabels()]); }
    catch (e) { failed = true; await wait; await loadLabels(); }
    $("#scan").classList.remove("on");

    if (result && result.label) {
      state.label = result.label;
      // placeholder = temporary answer from the server until the TensorFlow model is ready
      const conf = result.placeholder
        ? `<span class="pill amber">Temporary prediction</span>`
        : (result.confidence != null ? `<span class="pill blue">${Math.round(result.confidence * 100)}% sure</span>` : "");
      $("#guess").innerHTML = `<p class="guess-status">This looks like</p>
        <p class="guess-label">${Labels.icon(result.label)} ${UI.esc(Labels.pretty(result.label))}</p>
        <div class="guess-meta">${conf}</div>`;
      $("#label-title").textContent = "Not right? Choose what it is";
    } else {
      $("#guess").innerHTML = `<p class="guess-status">${failed ? "Could not reach the app server." : "What did you circle?"}</p>
        <div class="guess-meta"><span class="pill amber">${failed ? "Offline" : "No prediction"}</span></div>`;
      $("#label-title").textContent = "Choose what it is";
    }
    renderLabelGrid(state.label);
    $("#label-group").hidden = false;
    $("#result-bar").hidden = false;
    $("#confirm-label").disabled = state.label === null;
  }

  $("#labels").addEventListener("click", e => {
    const b = e.target.closest(".label-btn"); if (!b) return;
    state.label = b.dataset.label;
    $$("#labels .label-btn").forEach(x => x.setAttribute("aria-pressed", x === b));
    $("#confirm-label").disabled = false;
  });
  $("#confirm-label").addEventListener("click", () => UI.go("phrases"));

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
    const label = state.label || "";
    $("#object-thumb").src = state.crop ? state.crop.url : "static/img/logo.svg";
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
  $("#object-chip").addEventListener("click", () => UI.go("result", "back"));

  // Tap a phrase to open it big; tap the speaker to hear it right away
  function bindPhraseList(listSel, from) {
    $(listSel).addEventListener("click", async e => {
      const say = e.target.closest("[data-say]"), speak = e.target.closest("[data-speak]"), del = e.target.closest("[data-remove]");
      if (say) { state.phrase = say.dataset.say; state.sayFrom = from; UI.go("say"); }
      if (speak) speakWith(speak.dataset.speak, speak);
      if (del) {
        const label = from === "phrases" ? (state.label || null) : null;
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
      try { await Api.customAdd(text, state.label || null); } catch (err) { UI.toast("Could not save, but you can still use it."); }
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
    $$("#rate-group button").forEach(b => b.setAttribute("aria-checked", Math.abs(+b.dataset.rate - Speech.settings.rate) < 0.01));
    $("#volume").value = Speech.settings.volume;
    Speech.ready.then(() => {
      $("#speech-source").textContent = Speech.source() === "server" ? "Voice: SceneSpeak speech module" : "Voice: this device";
    });
  }
  $("#rate-group").addEventListener("click", e => {
    const b = e.target.closest("[data-rate]"); if (!b) return;
    Speech.setRate(+b.dataset.rate);
    renderSpeechControls();
  });
  $("#volume").addEventListener("input", e => Speech.setVolume(+e.target.value));
  $("#stop-btn").addEventListener("click", () => Speech.stop());
  UI.onEnter("say", () => {
    $("#say-text").textContent = state.phrase;
    const fromMine = state.sayFrom === "myphrases";
    $("#say-object").textContent = fromMine ? "⭐ My phrase" : `${Labels.icon(state.label)} ${state.label ? Labels.pretty(state.label) : "Something else"}`;
    const card = $("#say-card"); card.style.animation = "none"; void card.offsetWidth; card.style.animation = "";
    renderSpeechControls();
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

  // A tiny vibration when a choice is tapped (Android)
  document.addEventListener("click", e => {
    if (e.isTrusted && navigator.vibrate && e.target.closest(".chip, .label-btn, .phrase-main, .phrase-say, .speak-btn")) {
      try { navigator.vibrate(8); } catch (err) { /* not supported */ }
    }
  });

  loadContexts();
  loadLabels();
  UI.go("home");
})();
