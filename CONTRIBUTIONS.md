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

Independent contributions without AI:
- None for the dataset part. See AI-assisted contributions.

AI-assisted contributions:
- The dataset comparison, the box counting, the scripts in `ml/` (`class_list.py`, `download_sample.py`, `crop_sample.py`, `count_boxes.py`) and the sample dataset section of `ml/README.md` were made with the help of an AI assistant (Claude).
- The training scripts in `ml/` (`split_dataset.py`, `train_model.py`, `evaluate_model.py`) and the first model section of `ml/README.md` were made with the help of an AI assistant (Claude).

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
- Speech accessibility.
- Speech module testing.

### Completed contributions:

Independent contributions without AI:

AI-assisted contributions:
