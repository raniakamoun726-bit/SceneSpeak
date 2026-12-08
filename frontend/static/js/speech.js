/* =========================================================
   speech.js
   Reads a phrase aloud. The whole app uses only:
     Speech.speak(text, { onStart, onEnd })
     Speech.stop()
     Speech.settings   { rate, volume }   (set by the speech controls)
     Speech.source()   "server" or "device"

   Text-to-speech is Anis's part. When his module is connected on the
   server (speech/tts.py, see backend/speech_adapter.py), the audio comes
   from POST /api/speak. Until then the device's built-in voice is used,
   so the controls already work. Speed and volume apply to both.
   ========================================================= */

const Speech = (() => {
  let useServer = false;
  let audio = null;
  const KEY = "scenespeak-speech";
  const settings = { rate: 0.92, volume: 1 };
  try { Object.assign(settings, JSON.parse(localStorage.getItem(KEY)) || {}); } catch (e) { /* defaults */ }

  // Ask the server once whether its speech module is connected.
  const ready = Api.speechStatus().then(s => { useServer = !!s.server; }).catch(() => { useServer = false; });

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
        const blob = await Api.speakAudio(text);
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

  return {
    speak,
    stop,
    settings,
    setRate(rate) { settings.rate = rate; saveSettings(); },
    setVolume(volume) { settings.volume = volume; saveSettings(); },
    source: () => (useServer ? "server" : "device"),
    ready,
  };
})();
