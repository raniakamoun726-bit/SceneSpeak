/* =========================================================
   speech.js
   Reads a phrase aloud. The whole app uses only:
     Speech.speak(text, { onStart, onEnd })
     Speech.stop()
     Speech.settings   { rate, volume, voice }   (set by the speech controls)
     Speech.source()   "server" or "device"

   When the server's speech module is ready (speech/tts.py with Gemini
   TTS and an API key in .env), the audio comes from POST /api/speak in
   the chosen voice (Lumi or Bodi). Otherwise, or if the server call
   fails, the device's built-in voice is used. Speed and volume apply to both.
     Speech.prefetch(text)   starts making the audio early (it is cached)
   ========================================================= */

const Speech = (() => {
  let useServer = false;
  let fallbackMessage = "";
  let voices = [];
  let audio = null;
  let audioUrl = null;
  let generation = 0;
  const KEY = "scenespeak-speech";
  const settings = { rate: 0.92, volume: 1, voice: null };
  try { Object.assign(settings, JSON.parse(localStorage.getItem(KEY)) || {}); } catch (e) { /* defaults */ }

  // Ask the server once whether its speech module is connected.
  const ready = Api.speechStatus().then(s => {
    useServer = !!s.server;
    voices = s.voices || [];
    if (!voices.includes(settings.voice)) settings.voice = s.default || voices[0] || null;
  }).catch(() => { useServer = false; });

  function saveSettings() {
    try { localStorage.setItem(KEY, JSON.stringify(settings)); } catch (e) { /* not important */ }
  }

  function useDeviceFallback(error) {
    // A status failure or failed Gemini request switches the source for this
    // session; the message distinguishes quota limits from other outages.
    fallbackMessage = /quota|429|resource_exhausted/i.test(error.message)
      ? "Gemini quota reached; using this device's voice."
      : "Gemini speech unavailable; using this device's voice.";
    useServer = false;
    window.dispatchEvent(new CustomEvent("scenespeak:speech-source-change"));
  }

  function stop() {
    // Invalidate pending requests as well as stopping current playback, so a
    // late audio response cannot start after the user presses Stop/new phrase.
    generation++;
    if (audio) { audio.pause(); audio.onended && audio.onended(); audio = null; }
    if (audioUrl) { URL.revokeObjectURL(audioUrl); audioUrl = null; }
    if ("speechSynthesis" in window) speechSynthesis.cancel();
  }

  async function speak(text, handlers = {}) {
    // Play cancels the previous phrase first, then prefers server audio and
    // falls back to the browser voice if that request is unavailable.
    const { onStart = () => {}, onEnd = () => {} } = handlers;
    stop();
    if (!text) return;
    const thisGeneration = generation;
    await ready;

    if (useServer) {
      try {
        const blob = await Api.speakAudio(text, settings.voice);
        if (thisGeneration !== generation) return;
        audioUrl = URL.createObjectURL(blob);
        audio = new Audio(audioUrl);
        audio.playbackRate = settings.rate / 0.92; // "Normal" plays at the recorded speed
        audio.volume = settings.volume;
        audio.onended = audio.onerror = () => {
          onEnd();
          if (audioUrl) { URL.revokeObjectURL(audioUrl); audioUrl = null; }
          audio = null;
        };
        await audio.play();
        if (thisGeneration !== generation) return;
        fallbackMessage = "";
        onStart();
        return;
      } catch (error) {
        if (thisGeneration !== generation) return;
        if (audio) { audio.onended = audio.onerror = null; audio.pause(); audio = null; }
        if (audioUrl) { URL.revokeObjectURL(audioUrl); audioUrl = null; }
        useDeviceFallback(error);
      }
    }

    if (thisGeneration !== generation) return;
    // Browser fallback uses the device's installed voice through the Web
    // Speech API. Rate and volume settings are applied to the utterance here.
    // https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis
    // https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance
    if (!("speechSynthesis" in window)) { onEnd(); throw new Error("Reading aloud is not available on this device."); }
    const u = new SpeechSynthesisUtterance(text);
    u.rate = settings.rate;
    u.volume = settings.volume;
    u.onstart = onStart;
    u.onend = u.onerror = onEnd;
    speechSynthesis.speak(u);
  }

  /* Ask the server to make the audio now, so play starts at once later */
  async function prefetch(text) {
    // This starts generation while the Say screen is open; Api shares the
    // same in-flight request if Play is pressed before prefetch finishes.
    await ready;
    if (useServer && text) Api.speakAudio(text, settings.voice).catch(useDeviceFallback);
  }

  return {
    speak,
    prefetch,
    stop,
    settings,
    setRate(rate) { settings.rate = rate; saveSettings(); },
    setVolume(volume) { settings.volume = volume; saveSettings(); },
    setVoice(voice) { settings.voice = voice; saveSettings(); },
    voices: () => (useServer ? voices : []),
    source: () => (useServer ? "Voice: Gemini text-to-speech" : `Voice: this device${fallbackMessage ? ` (${fallbackMessage})` : ""}`),
    ready,
  };
})();
