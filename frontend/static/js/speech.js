/* =========================================================
   speech.js
   Reads a phrase aloud. One function for the whole app: Speech.speak().

   If the speech module (Anis) is connected on the server, the audio
   comes from POST /api/speak. Until then, the browser's built-in voice
   is used, so the app can already be tested.
   ========================================================= */

const Speech = (() => {
  let useServer = false;
  let audio = null;

  // Ask the server once whether its speech module is connected.
  Api.speechStatus().then(s => { useServer = !!s.server; }).catch(() => { useServer = false; });

  function stop() {
    if (audio) { audio.pause(); audio = null; }
    if ("speechSynthesis" in window) speechSynthesis.cancel();
  }

  /* speak(text, { onStart, onEnd }) */
  async function speak(text, handlers = {}) {
    const { onStart = () => {}, onEnd = () => {} } = handlers;
    stop();
    if (!text) return;

    if (useServer) {
      try {
        const blob = await Api.speakAudio(text);
        audio = new Audio(URL.createObjectURL(blob));
        audio.onended = audio.onerror = () => onEnd();
        onStart();
        await audio.play();
        return;
      } catch (e) {
        // fall back to the browser voice below
      }
    }

    if (!("speechSynthesis" in window)) { onEnd(); throw new Error("Reading aloud is not available on this device."); }
    const u = new SpeechSynthesisUtterance(text);
    u.rate = 0.92; // a little slower, easier to follow
    u.onstart = onStart;
    u.onend = u.onerror = onEnd;
    speechSynthesis.speak(u);
  }

  return { speak, stop };
})();
