 SceneSpeak — Individual Contributions

Each team member must document their actual contributions throughout the project.

## Rania — Project Coordinator

### Assigned Responsibilities

- Project coordination and task distribution.
- Repository management.
- Object prediction module.
- Module integration.
- Error handling and input validation.
- Integration and end-to-end testing.
- Testing documentation.

### Completed Contributions

**Project coordination and integration**

- Coordinated task distribution and communication between team members.
- Reviewed GitHub branches and pull requests.
- Managed the integration of different application modules.
- Verified compatibility between the trained model and the phrase suggestion system.
- Updated `requirements.txt` with the required dependencies.

**Object prediction (`ml/predict.py`)**

- Implemented trained TensorFlow model loading.
- Implemented class name loading and object prediction.
- Added model and class names file validation.
- Added model output compatibility checking.
- Implemented missing and empty image validation.
- Implemented image dimension and RGB channel validation.
- Created a separate `prepare_image()` function.
- Maintained compatibility with the FastAPI backend.

**Prediction testing (`tests/test_prediction.py`)**

- Implemented automated testing using five sample images.
- Implemented correct and incorrect prediction counters.
- Added automatic accuracy calculation.
- Added average prediction confidence calculation.
- Added a summary of incorrectly classified images.

**Phrase module testing (`tests/test_phrases.py`)**

- Implemented 23 automated functional checks.
- Tested supported labels, context handling and phrase availability.
- Tested custom phrase creation, retrieval and deletion.
- Tested duplicate prevention and input validation.
- Reran the tests after updating the phrase module.

**Automated integration testing (`tests/test_integration.py`)**

- Implemented 31 automated module integration checks.
- Tested compatibility between model labels and phrase labels.
- Tested the connection between object prediction and phrase suggestions.
- Tested prediction confidence values.
- Tested context-based phrase suggestions and unknown context fallback.
- Tested phrase changes based on object labels.
- Tested integration using multiple sample images.

**Manual application testing**

- Compared original and cropped image predictions.
- Tested multiple object selection and recognition.
- Verified manual label correction and phrase updates.
- Tested custom phrase persistence.
- Tested unknown location handling.
- Completed eight successful edge-case checks.
- Completed five successful image validation checks.
- Collected screenshots and documented actual test results.

### Independent Contributions without AI

- Personal contributions included team communication, task coordination, manual execution of tests, observing application behaviour, recording actual prediction results and organising testing evidence.
- AI-guided activities and assisted programming are acknowledged separately below.

The implemented code was executed and tested locally, with actual results recorded as testing evidence.

## Diyor — Dataset and Machine Learning

### Assigned responsibilities:
- Dataset research.
- Dataset acquisition.
- Image preprocessing.
- TensorFlow development with Yassin.

### Completed contributions:
- Compared datasets for the project and recommended Open Images V7 (4 Dec 2026).
- Counted the usable boxes of 45 candidate classes in Open Images and proposed the first list of 10 classes (7 Dec 2026).
- Downloaded a small sample with FiftyOne: 100 photos for each of the 10 classes.
- Cut the boxes out into 1,295 crops and checked that they are suitable for classification.
- Wrote the class list, the steps and the results in `ml/README.md`.
- Trained the first model (MobileNetV2) and tested it: 180 of 196 test crops correct, 0.918 (8 Dec 2026).
- Tested the model on 30 photos from Wikimedia Commons: 27 of 30 correct (9 Dec 2026).
- Made a chart of the training and validation accuracy (`ml/results/accuracy.png`).

Independent contributions without AI:
- None for the dataset part. See AI-assisted contributions.

AI-assisted contributions:
- Used Claude (AI assistant) for the dataset comparison, the box counting, the sample scripts (`class_list.py`, `download_sample.py`, `crop_sample.py`, `count_boxes.py`) and the sample dataset part of `ml/README.md`.
- Used Claude for the training scripts (`split_dataset.py`, `train_model.py`, `evaluate_model.py`) and the first model part of `ml/README.md`.
- Used Claude for `ml/test_own_photos.py`, the Wikimedia Commons test and their parts of `ml/README.md`.
- Used ChatGPT for `ml/plot_history.py`, the script that makes the accuracy chart.

## Yassin — Machine Learning

### Assigned responsibilities:
- TensorFlow model development.
- Model training.
- Model evaluation.
- Object prediction.

### Completed contributions:

Independent contributions without AI:

AI-assisted contributions:

## Sodiq — Frontend and Backend

### Assigned responsibilities:
- HTML, CSS and JavaScript development.
- FastAPI backend.
- Image upload.
- Object selection and cropping.
- User interface functionality.

### Completed contributions:

Independent contributions without AI:

AI-assisted contributions:

## Zeng Xuan — Phrase Suggestion System

### Assigned responsibilities:
- Object-based phrase suggestions.
- General and optional context-based phrases.
- Custom phrase management.
- Persistent phrase storage.
- Phrase module testing.

### Completed Contributions

- Designed and implemented the phrase module (`phrases.py`) with a simple function interface for UI integration.
- Implemented `suggest_phrases(label, context, limit)` to generate phrases for recognised objects. It prioritises user-defined phrases, followed by context-specific phrases, object-specific general phrases, and generic phrases.
- Created built-in phrases for all 10 dataset classes: laptop, chair, whiteboard, desk, book, backpack, mobile phone, bottle, coffee cup, and door.
- Set `"general"` as the default context and added optional contexts: classroom, library, cafeteria, and home. When an object has no phrases for a specific context, its general phrases are used. Users are not required to select a context.
- Implemented label normalisation to ensure different naming formats (e.g. `"Mobile_Phone"` and `"mobile-phone"`) are recognised as the same object.
- Implemented custom phrase management through `add_custom_phrase`, `remove_custom_phrase`, and `get_custom_phrases`. Users can save general phrases or phrases associated with specific objects.
- Implemented persistent storage using `custom_phrases.json`, including input validation, duplicate checking, and handling of missing or corrupted files.
- Added `get_supported_labels()` and `get_supported_contexts()` to retrieve supported object labels and available contexts for UI integration.

### Independent Contributions without AI

- Independently implemented `normalize_label`, `get_supported_labels`, `get_supported_contexts`, `_resolve_context`, and `_clean_phrase`.

### AI-assisted Contributions

- Implemented `get_custom_phrases`, `add_custom_phrase`, `remove_custom_phrase`, and `suggest_phrases` with guidance from an AI assistant (Claude).
- Implemented `_load_store` and `_save_store`, including JSON file handling and error handling, with the help of an AI assistant (Claude).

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

Detailed results are documented in `tests/TEST_RESULTS.md`.