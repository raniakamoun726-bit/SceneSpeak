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

- Developed the initial structure and code of the object prediction module (`ml/predict.py`), including model loading, class label loading, image preparation and prediction logic.
- Implemented initial model and image input validation checks.
- Prepared the initial structure of the prediction and automated testing scripts.
- Coordinated task distribution, team communication and module integration.
- Reviewed and merged GitHub pull requests.
- Collected sample photographs and executed testing commands locally.
- Performed manual and edge-case testing, compared original and cropped image predictions and verified application behaviour.
- Recorded actual testing results, identified incorrect predictions and collected testing evidence.

### AI-assisted Contributions

- Used ChatGPT to review, debug, correct and improve the initial implementation of `ml/predict.py`.
- Used ChatGPT to refine input validation, error handling and prediction logic.
- Used ChatGPT to assist with correcting and improving `tests/test_prediction.py`, `tests/test_phrases.py` and `tests/test_integration.py`.
- Used ChatGPT to obtain testing commands, technical guidance and troubleshooting assistance.
- Used ChatGPT to assist with drafting and organising Section 5.0 of the final report.

### Testing Summary and Results

- Image validation checks: 5/5 passed.
- Phrase functionality checks: 23/23 passed.
- Automated integration checks: 31/31 passed.
- Edge-case testing: 8/8 passed.
- Original image recognition: 3/5 correct (60%).
- Cropped image recognition: 5/5 correct (100%).

Testing commands were executed locally, and actual results were personally observed and verified. Detailed implementation explanations and testing evidence are provided in Section 5.0 of the final report.

## Diyor - Dataset and Machine Learning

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
- Tested the model on 30 photos from Wikimedia Commons: 25 of 30 correct on the first try, 27 of 30 after replacing 4 photos (9 Dec 2026).
- Made a chart of the training and validation accuracy (`ml/results/accuracy.png`).

Personally performed work (using the AI-assisted scripts listed below, same text as Sections 3.6.1 and 4.6.1 of the report):
- Dataset: I ran the dataset preparation pipeline to download, crop and split the 1,295 images, verified the generated folder structure and class counts against crops.csv, and inspected crop dimensions and visual quality issues (such as occlusion and background clutter) prior to model training.
- Model: I ran the MobileNetV2 training script on the prepared dataset, monitored training and validation metrics across epochs, and evaluated the saved model on the held-out test set. I also analysed misclassifications using the confusion matrix and confidence scores, and documented the model's limitations.

Independent contributions without AI:
- None for the dataset part. See AI-assisted contributions.

AI-assisted contributions:
- Used Claude (AI assistant) for the dataset comparison, the box counting, the sample scripts (`class_list.py`, `download_sample.py`, `crop_sample.py`, `count_boxes.py`) and the sample dataset part of `ml/README.md`.
- Used Claude for the training scripts (`split_dataset.py`, `train_model.py`, `evaluate_model.py`) and the first model part of `ml/README.md`.
- Used Claude for `ml/test_own_photos.py`, the Wikimedia Commons test and their parts of `ml/README.md`.
- Used ChatGPT for `ml/plot_history.py`, the script that makes the accuracy chart.
- Used Claude to help draft the text of Sections 3.0 and 4.0 of the report.

## Yassin — Machine Learning

### Assigned responsibilities:
- TensorFlow model development.
- Model training.
- Model evaluation.
- Object prediction.

### Completed contributions:

**Model performance analysis**

- Evaluated the classification performance of the MobileNetV2 model using the existing confusion matrix containing 196 test samples.
- Calculated precision, recall and F1-score for all ten object classes.
- Calculated the macro F1-score to evaluate performance across all classes equally.
- Identified classification weaknesses and analysed false positive and false negative predictions.
- Investigated the impact of incorrect object recognition on SceneSpeak's phrase suggestion functionality.

**Evaluation verification module (`check_results.py`)**

- Prepared a Python-based evaluation module with AI assistance.
- Included automatic calculation of classification performance metrics.
- Included confusion matrix consistency checks against the original evaluation results.
- Added validation for incorrect matrix dimensions, negative values and inconsistent classification counts.
- Included division-by-zero handling during metric calculations.
- Generated a CSV file containing the calculated evaluation metrics (`scores.csv`).

**Automated evaluation testing (`test_check_results.py`)**

- Prepared seven automated verification tests using Python's unittest framework.
- Verified the original classification counts and calculated performance metrics.
- Tested the detection of transposed confusion matrices and inconsistent classification results.
- Tested missing matrix values, negative counts and classes with zero predictions.
- Demonstrated how classification errors can change while overall accuracy remains unchanged.

**Testing summary and results**

- Overall classification accuracy: 91.84% (180/196).
- Macro F1-score: 91.52%.
- Lowest precision: Whiteboard (81.82%).
- Lowest F1-score: Door (84.62%).
- Automated evaluation verification tests: 7/7 passed during the initial AI-assisted execution.

**Technical documentation**

- Prepared Section 4.5.6 covering precision, recall and F1-score analysis.
- Prepared Section 4.5.7 covering automated evaluation verification and testing.
- Documented classification limitations and their impact on application functionality.

### Independent contributions without AI:

- Selected a misclassification case from the original confusion matrix.
- Manually determined the expected changes in classification counts before executing the verification exercise.
- Compared the expected results with the actual verification outputs.
- Independently explained why changes in individual classification results may remain undetected when relying only on overall accuracy.
- Recorded the verification results and personal observations.
### AI-assisted contributions:

- Used ChatGPT to generate the Python evaluation and verification scripts (`check_results.py`, `test_check_results.py` and `run_check.py`).
- Used ChatGPT to assist with confusion matrix validation, exception handling, classification metric calculations and automated test case generation.
- Used Claude to extract the evaluation data, execute the initial verification tests and assist with technical documentation.
- Python's csv, statistics and unittest modules were used for data processing, statistical calculations and automated testing.
## Sodiq - Frontend and Backend

### Assigned responsibilities:
- HTML, CSS and JavaScript development.
- FastAPI backend.
- Image upload.
- Object selection and cropping.
- User interface functionality.

### Completed contributions:

**Frontend (`frontend/`, HTML, CSS and vanilla JavaScript)**

- Built the full user flow in `index.html`: take or choose a photo, circle the object, see the recognised label and change it, choose a context, pick or write a phrase, and read it aloud.
- Built the visual design in four CSS files (`tokens.css`, `base.css`, `components.css`, `screens.css`) with large touch targets, readable fonts (Atkinson Hyperlegible Next and Lexend) and the SceneSpeak logo.
- Split the JavaScript into small modules: `app.js` (screens and state), `api.js` (server calls), `lasso.js` (drawing on the photo), `labels.js`, `speech.js` and `ui.js`.
- Added a "My phrases" screen where the user can save and delete their own phrases.

**Object selection and cropping (`frontend/static/js/lasso.js`)**

- Implemented free-hand circling of an object on the photo, which is then cropped and sent to the model.
- Extended it so the user can circle up to 3 objects, numbered 1 to 3, with Undo for the last circle. Each area is cropped and recognised on its own.
- Added number tabs on "What is it?" and "What to say", so each circled object keeps its own label and phrases.
- When the user corrects a prediction, the screen shows "You chose ...".

**Context selection**

- Added context chips with "General" as the default, matching the phrase module.
- Added "Somewhere else", where the user can type their own place. The last 3 typed places are remembered on the device, and typed places use the General phrases.

**FastAPI backend (`backend/`, `main.py`)**

- Wrote `backend/server.py`, which serves the frontend and the API: labels, contexts, predict, phrases, custom phrases, speech status and speak.
- Connected the phrase module directly through `communication/phrases.py`.
- Wrote `backend/model_adapter.py` and `backend/speech_adapter.py`, so the app picks up `ml/predict.py` and `speech/tts.py` as soon as they exist and uses placeholders until then. This let the frontend be built and tested before the model and speech modules were finished.
- Added a temporary prediction ("laptop", shown as "Temporary prediction") until the TensorFlow model was ready.
- Wrote `main.py` to start the server and added fastapi, uvicorn and python-multipart to `requirements.txt`.

**Speech controls and first Gemini speech version**

- Added the speech controls on the "Say it" screen for Anis's text-to-speech: Play, Stop, Speed (Slow, Normal, Fast) and Volume, remembered on the device.
- Added the first version of `speech/tts.py` with Gemini text-to-speech and the Lumi and Bodi voices, an audio cache in `speech/cache/`, the API key read from a git-ignored `.env` file, a voice switch on the "Say it" screen, and a fallback to the device voice if Gemini fails. Anis later improved and tested this module.

**Documentation**

- Wrote `frontend/README.md`, which explains the user flow, every frontend file and every API endpoint, and the setup steps for the Gemini key.

### Independent contributions without AI:
- Tested the app myself in the browser and on my phone: taking and choosing photos, circling objects, changing labels, choosing contexts and phrases, and reading them aloud.
- Checked the app again after each UI change (temporary prediction, General context, speech controls, several circled objects and typed places).
- Designed the screens and decided how the user moves through them.

### AI-assisted contributions:
- Used Claude (AI assistant) to write the frontend code (`index.html`, the CSS files and the JavaScript modules), including the object circling and cropping in `lasso.js`.
- Used Claude to write the FastAPI backend (`backend/server.py`, `backend/model_adapter.py`, `backend/speech_adapter.py` and `main.py`).
- Used Claude for the first version of `speech/tts.py` (Gemini text-to-speech, voices, cache and fallback).
- Used Claude to update the UI when the requirements changed (temporary prediction, General context, speech controls, several circled objects and typed places).
- Used Claude to write `frontend/README.md`.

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

## Anis — Text-to-Speech and Accessibility

### Assigned responsibilities

- Text-to-Speech (TTS) implementation and integration.
- Gemini speech generation and browser speech fallback.
- Speech playback controls and accessibility features.
- Speech module testing, debugging and documentation.

### Completed contributions

- Worked with the Python Text-to-Speech module and its integration with the FastAPI backend.
- Worked with Gemini speech generation, voice configuration and WAV audio processing.
- Reviewed and tested the JavaScript browser speech fallback and accessibility controls.
- Investigated audio-quality issues, inconsistent voice playback and Gemini API limitations.
- Tested speech generation, playback controls, speaking speed, volume and voice selection.
- Executed automated speech tests and documented the results.
- Managed the Text-to-Speech development branch and prepared the implementation for group integration.

### Independent contributions without AI

- Configured the Python development environment, installed dependencies and executed the initial speech prototype.
- Generated and listened to WAV recordings to verify speech output.
- Started the FastAPI server locally and tested the connection between the backend and frontend.
- Tested Lumi and Bodi through live Gemini API requests on 16 December 2026, saved and played both WAV recordings, and checked their audio quality.
- Identified unwanted noise at the end of certain WAV recordings and compared the original and repaired audio files.
- Investigated Gemini API quota limitations using Google AI Studio and server error messages.
- Tested browser-based speech synthesis with the Gemini connection disabled.
- Verified the Play and Stop buttons, speech speed, volume adjustment and phrase selection.
- Used Chrome Developer Tools to confirm the Slow and Fast speaking rates of 0.75 and 1.1.
- Executed the automated TTS and speech adapter tests using pytest, confirming that all 10 tests passed.
- Collected testing evidence and documented the observed results.
- Managed the GitHub development branch, reviewed changes and pushed the updated implementation for group review.

### Programming implementation and code examples

My programming responsibilities covered Python speech generation, audio processing, backend integration and JavaScript speech accessibility.

The following three code examples are documented in Section 8.0 of the final report:

**1. Gemini Text-to-Speech request (Listing 8.1)**

File: `speech/tts.py`

The `_request_body()` function prepares the Gemini speech-generation request using the selected phrase, speech model and voice configuration. I worked with this implementation and reviewed its functionality through testing.

**2. WAV audio validation (Listing 8.2)**

File: `speech/tts.py`

The `_to_wav()` function validates audio data, checks WAV formatting and processes audio samples. I identified audio-quality problems during manual testing and verified the results of the audio-processing improvements.

**3. Browser speech fallback (Listing 8.5)**

File: `frontend/static/js/speech.js`

This implementation uses JavaScript's Web Speech API to read selected phrases aloud when browser speech synthesis is required. It applies the selected speaking speed and volume settings. I manually tested its functionality, including playback controls and accessibility settings.

### AI-assisted contributions

**ChatGPT**

- Assisted with the initial Python Text-to-Speech implementation and Gemini API integration.
- Provided guidance on speech-generation functions and FastAPI communication.
- Assisted with investigating WAV audio-processing problems and Gemini API limitations.
- Supported troubleshooting, technical explanations and documentation.

**OpenAI Codex**

- Assisted with improving Gemini speech-generation requests and voice configuration.
- Improved WAV audio conversion, validation and cached-audio repair.
- Assisted with audio caching and error handling.
- Improved JavaScript browser speech fallback and accessibility functionality.
- Assisted with developing automated tests for speech generation, caching, audio processing and backend communication.

### Testing summary and results

The Text-to-Speech module was tested using automated tests and manual verification.

All **10 automated TTS and speech adapter tests passed** using mocked Gemini responses.

Manual testing confirmed that browser speech fallback, Play and Stop controls, speaking speed, volume adjustment and phrase selection operated correctly.

The Slow and Fast playback settings were verified using Chrome Developer Tools, returning values of 0.75 and 1.1, respectively.

Previously affected WAV recordings were tested after audio-processing improvements, and the tested samples played without the previously observed noise.

Live Gemini speech generation was successfully tested using both Lumi and Bodi on 16 December 2026. Both recordings played clearly without unwanted noise. A separate end-to-end test without an API key has not been performed.

Detailed implementation explanations and testing evidence are provided in Section 8.0 of the final report.

Detailed results are documented in `tests/TEST_RESULTS.md`.
