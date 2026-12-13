/* =========================================================
   api.js
   Every call to the FastAPI backend lives in this one file, so the
   screens never need to know URLs. Endpoints are defined in
   backend/server.py and listed in frontend/README.md.
   ========================================================= */

const Api = (() => {
  // ngrok shows a warning page to browsers; this header skips it for API calls.
  const HEADERS = { "ngrok-skip-browser-warning": "1" };
  const speechRequests = new Map();

  async function request(method, url, body) {
    const options = { method, headers: { ...HEADERS } };
    if (body instanceof FormData) {
      options.body = body; // the browser sets the multipart header itself
    } else if (body !== undefined) {
      options.headers["Content-Type"] = "application/json";
      options.body = JSON.stringify(body);
    }
    const res = await fetch(url, options);
    if (!res.ok) {
      let detail = res.statusText;
      try { detail = (await res.json()).detail || detail; } catch (e) { /* not JSON */ }
      throw new Error(detail);
    }
    return res.json();
  }

  return {
    /* -> { labels: ["backpack", "book", ...] } */
    labels: () => request("GET", "api/labels"),

    /* -> { contexts: ["cafeteria", "classroom", ...], default: "general" } */
    contexts: () => request("GET", "api/contexts"),

    /* Send the cropped area to the model.
       -> { label: "laptop" | null, confidence: 0.91 | null, placeholder: true | false } */
    predict(imageBlob) {
      const form = new FormData();
      form.append("image", imageBlob, "crop.jpg");
      return request("POST", "api/predict", form);
    },

    /* -> { phrases: [...], custom: [...] }   custom = the user's own phrases for this label */
    phrases: (label, context = "general", limit = 6) => request("POST", "api/phrases", { label, context, limit }),

    /* The user's own phrases. label null = general "My phrases". */
    customList: (label = null) => request("GET", "api/custom-phrases" + (label ? "?label=" + encodeURIComponent(label) : "")),
    customAdd: (phrase, label = null) => request("POST", "api/custom-phrases", { phrase, label }),
    customRemove: (phrase, label = null) => request("POST", "api/custom-phrases/remove", { phrase, label }),

    /* Is server-side text-to-speech connected? -> { server: true, voices: ["Lumi", "Bodi"], default: "Lumi" } */
    speechStatus: () => request("GET", "api/speech/status"),

    /* Server-side speech: returns an audio Blob. Only used when speechStatus says server: true. */
    async speakAudio(text, voice = null) {
      // Prefetch and Play can overlap; share the in-flight request for the
      // same phrase and voice, then remove it so later retries can run.
      const key = JSON.stringify([text, voice]);
      if (speechRequests.has(key)) return speechRequests.get(key);
      const request = (async () => {
        const res = await fetch("api/speak", { method: "POST", headers: { ...HEADERS, "Content-Type": "application/json" }, body: JSON.stringify({ text, voice }) });
        if (!res.ok) {
          let detail = `Speech failed (${res.status}).`;
          try { detail = (await res.json()).detail || detail; } catch (e) { /* keep generic message */ }
          const error = new Error(detail);
          error.status = res.status;
          throw error;
        }
        return res.blob();
      })();
      speechRequests.set(key, request);
      try { return await request; }
      finally { speechRequests.delete(key); }
    },
  };
})();
