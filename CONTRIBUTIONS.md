 SceneSpeak — Individual Contributions

Each team member must document their actual contributions throughout the project.

 Rania — Project Coordinator

Assigned responsibilities:
- Main application.
- Module integration.
- Repository management.
- Error handling.
- Integration and end-to-end testing.
- Project coordination.

Completed contributions:
- Reviewed the team's GitHub repository and development branches.
- Reviewed and merged Zeng Xuan's pull request.
- Verified compatibility between the 10 dataset classes and the phrase module.
- Implemented and executed functional tests for the phrase suggestion module.
- Successfully validated phrase suggestions, context handling, label normalization and custom phrase management.
- Achieved 23/23 passing checks during local testing.

Independent contributions without AI:

AI-assisted contributions:

Diyor — Dataset and Machine Learning

Assigned responsibilities:
- Dataset research.
- Dataset acquisition.
- Image preprocessing.
- TensorFlow development with Yassin.

Completed contributions:

Independent contributions without AI:

AI-assisted contributions:

Yassin — Machine Learning

Assigned responsibilities:
- TensorFlow model development.
- Model training.
- Model evaluation.
- Object prediction.

Completed contributions:

Independent contributions without AI:

AI-assisted contributions:

Sodiq — Frontend and Backend

Assigned responsibilities:
- HTML, CSS and JavaScript development.
- FastAPI backend.
- Image upload.
- Object selection and cropping.
- User interface functionality.

Completed contributions:

Independent contributions without AI:

AI-assisted contributions:

Zeng Xuan — Phrase Suggestion System

Assigned responsibilities:
- Object-based phrase suggestions.
- General and optional context-based phrases.
- Custom phrase management.
- Persistent phrase storage.
- Phrase module testing.

Completed contributions:

Independent contributions without AI:

AI-assisted contributions:

## Anis — Speech and Accessibility

### Assigned responsibilities:
- Text-to-speech functionality.
- Speech playback controls.
- Speech accessibility and user experience.
- Speech module integration and testing.

### Completed contributions:
- Worked on the initial Python implementation of the text-to-speech module.
- Set up the required Python libraries and dependencies for speech generation.
- Worked with the `synthesize()` function to generate speech audio and return the audio data in WAV format.
- Executed Python code to generate `speech_test.wav` and verified that the audio file played correctly.
- Worked on connecting the speech module to the FastAPI backend.
- Tested the speech endpoints and confirmed that audio could be delivered through the backend.
- Integrated and tested the speech functionality through the SceneSpeak frontend.
- Worked on the Gemini text-to-speech implementation and tested the available Lumi and Bodi voices.
- Investigated inconsistent voice playback and unwanted noise at the end of some generated recordings.
- Worked on improving WAV audio processing and repairing previously generated recordings.
- Tested the repaired recordings and confirmed that the unwanted noise was removed.
- Investigated Gemini API errors and identified free-tier request limitations.
- Worked on improving audio caching to reduce repeated API requests.
- Improved error handling and browser speech fallback functionality with AI assistance.
- Reviewed speech accessibility features, including voice selection, playback controls, speed adjustment, and volume control.
- Verified that the browser's built-in speech worked when the Gemini connection was disabled.
- Tested the Play and Stop buttons in browser fallback mode.
- Tested the Slow and Fast speech settings and confirmed that the speaking speed changed.
- Verified that the speed settings updated correctly using Chrome Developer Tools.
- Tested the volume slider and confirmed that the speech volume changed.
- Tested switching between suggested phrases and confirmed that speech playback continued working.
- Checked that the existing Say it interface worked correctly after the speech improvements.
- Reviewed the integration between the speech module, FastAPI backend, and frontend.
- Added automated tests for speech functionality, audio processing, caching, and error handling with AI assistance.
- Verified that all 10 automated speech and adapter tests passed.
- Updated the speech module dependencies and related documentation.
- Managed the development branch and submitted the speech improvements through a GitHub pull request.

### Independent contributions without AI:
- Set up the local development environment and installed the required Python packages.
- Ran Python scripts and executed the speech-generation functions to verify the initial implementation.
- Generated `speech_test.wav` and manually checked that the audio file was created and played correctly.
- Tested the `synthesize()` function and checked the returned audio format.
- Started the FastAPI server locally and tested the speech endpoints.
- Used terminal commands to investigate installation issues and server connection problems.
- Tested speech playback through the SceneSpeak frontend using different sentences.
- Manually selected and tested the Lumi and Bodi voices.
- Identified unwanted noise at the end of some recordings while listening to the generated audio.
- Compared the original and repaired WAV recordings to check whether the audio quality improved.
- Investigated inconsistent voice behavior during manual testing.
- Checked the Google AI Studio usage dashboard and server error messages to understand the Gemini API quota limitations.
- Tested previously generated recordings to confirm that cached audio played correctly.
- Launched the application with the Gemini connection disabled to test browser speech fallback.
- Manually tested the Play and Stop buttons using different sentences.
- Compared the Slow and Fast speech settings and confirmed an audible difference between them.
- Used Chrome Developer Tools to verify that the Slow setting updated to `0.75` and the Fast setting updated to `1.1`.
- Tested the volume slider and confirmed that the speech became quieter and louder.
- Switched between suggested phrases to verify that speech playback continued working.
- Checked the Say it interface to confirm that the existing controls remained functional.
- Reviewed the application behavior and reported issues discovered during testing.
- Managed the GitHub development branch, resolved merge conflicts, and created a pull request for group review.

### AI-assisted contributions:
- Used ChatGPT for guidance while developing the initial Python text-to-speech module.
- Used ChatGPT to understand the speech-generation functions and how audio data is returned.
- Used ChatGPT to assist with connecting the speech module to the FastAPI backend.
- Used AI assistance to troubleshoot Python dependency issues, server errors, and integration problems.
- Used ChatGPT to investigate WAV audio-processing problems and develop improvements to the audio repair process.
- Used AI assistance to understand Gemini API errors and investigate free-tier request limitations.
- Used AI assistance to improve audio caching and reduce unnecessary API requests.
- Used OpenAI Codex to review the existing text-to-speech implementation and identify potential issues.
- Used Codex to improve the Gemini API integration, WAV audio validation, caching, and error handling.
- Used Codex to improve browser fallback behavior and speech control accessibility.
- Used Codex to develop automated tests for speech generation, audio processing, caching, and error handling.
- Used ChatGPT to guide the manual testing process and organize the results for documentation.
- Manually reviewed and tested the AI-assisted improvements before submitting them for group review.

### Testing Summary

The speech module was tested using automated checks and manual testing through the SceneSpeak interface.

The 10 automated speech and adapter tests passed. Manual testing confirmed that the browser's built-in speech could play and stop sentences, adjust speaking speed, and change volume when the Gemini connection was disabled.

The Slow and Fast settings were also verified using Chrome Developer Tools, and switching between suggested phrases worked correctly.

Previously generated Gemini audio recordings were tested after audio-processing improvements. However, live generation of new recordings using the updated Gemini integration and a separate test with the API key completely absent remain pending.

Detailed results are documented in `TEST_RESULTS.md`.