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
  let voices = [];
  let audio = null;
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

  function stop() {
    if (audio) { audio.pause(); audio.onended && audio.onended(); audio = null; }
    if ("speechSynthesis" in window) speechSynthesis.cancel();
  }

  async function speak(text, handlers = {}) {
    const { onStart = () => {}, onEnd = () => {} } = handlers;
    stop();
    if (!text) return;
    await ready;

    if (useServer) {
      try {
        const blob = await Api.speakAudio(text, settings.voice);
        audio = new Audio(URL.createObjectURL(blob));
        audio.playbackRate = settings.rate / 0.92; // "Normal" plays at the recorded speed
        audio.volume = settings.volume;
        audio.onended = audio.onerror = () => { onEnd(); };
        onStart();
        await audio.play();
        return;
      } catch (e) {
        // fall back to the device voice below
      }
    }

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
    await ready;
    if (useServer && text) Api.speakAudio(text, settings.voice).catch(() => {});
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
    source: () => (useServer ? "server" : "device"),
    ready,
  };
})();
