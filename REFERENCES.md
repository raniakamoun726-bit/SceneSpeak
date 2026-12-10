# SceneSpeak — External References

This document records external resources used during the development of SceneSpeak.

Resources may include:

- Official programming documentation.
- Tutorials.
- Datasets.
- Research papers.
- Existing projects.
- External code examples.
- Third-party libraries.

## Reference Log

| Resource | URL | Used By | Purpose | Modifications |
|---|---|---|---|---|
| Google Gemini TTS Documentation | https://ai.google.dev/gemini-api/docs/speech-generation | Anis | Reference for Gemini text-to-speech integration, voice configuration, and audio generation. | Worked on integrating speech generation into SceneSpeak, including audio processing, caching, and error handling. |
| Google AI Studio | https://aistudio.google.com/ | Anis | Used to manage Gemini API access, monitor API usage limits, and investigate speech generation errors. | Investigated API quota errors and tested browser speech fallback when Gemini was unavailable. |
| FastAPI Documentation | https://fastapi.tiangolo.com/advanced/custom-response/ | Anis | Reference for connecting Python speech functionality to the backend and returning audio responses. | Worked on integrating the speech module with the FastAPI backend and tested the speech endpoints. |
| MDN Web Speech API | https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis | Anis | Reference for browser-based speech synthesis, including starting and stopping speech. | Worked on browser speech fallback functionality and tested playback controls when Gemini was unavailable. |
| MDN SpeechSynthesisUtterance | https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/rate | Anis | Reference for controlling the speaking speed of browser-generated speech. | Tested the Slow, Normal, and Fast speed controls and verified their JavaScript settings using Chrome Developer Tools. |
| pyttsx3 Documentation | https://pyttsx3.readthedocs.io/en/latest/ | Anis | Reference for the initial offline Python text-to-speech implementation. | Worked on developing and testing the initial Python speech prototype before integrating the Gemini-based implementation. |

## Requirements

All borrowed or adapted code must include the relevant source URL in the source code comments.

Only resources actually used by the team should be recorded.