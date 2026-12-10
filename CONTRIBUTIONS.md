 SceneSpeak — Individual Contributions

Each team member must document their actual contributions throughout the project.

## Rania — Project Coordinator

### Assigned responsibilities:
- Project coordination.
- Repository management.
- Object prediction module.
- Module integration.
- Integration and end-to-end testing.
- Error handling and documentation.

### Completed contributions:
- Coordinated task distribution and communication between team members.
- Reviewed GitHub branches and pull requests.
- Verified compatibility between the object classes and phrase module.
- Completed 23 successful phrase module testing checks.
- Implemented `ml/predict.py` to load the trained model and return predictions.
- Integrated the TensorFlow model with the frontend and backend.
- Created `tests/test_prediction.py`.
- Compared original and cropped image predictions.
- Tested multiple object recognition.
- Tested context-based phrase suggestions and manual label correction.
- Tested custom phrase creation, persistence and deletion.
- Tested unknown location handling.
- Completed 8 successful edge-case tests.
- Updated `requirements.txt`.
- Collected testing evidence and documented integration results.

Independent contributions without AI:

AI-assisted contributions:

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

### Completed contributions:

- Designed and implemented the phrase module (phrases.py) with a simple function interface for the UI and integration.
- Implemented suggest_phrases(label, context, limit), which returns phrases for a recognised object. Order: the user's own phrases for that object, then context-specific phrases, then general phrases, then generic phrases. It never returns an empty list.
- Created built-in phrases for all 10 dataset classes: laptop, chair, whiteboard, desk, book, backpack, mobile phone, bottle, coffee cup and door.
- Changed the default context to "general" and added optional contexts (classroom, library, cafeteria, home). If a context has no phrases for an object, the object's general phrases are used. Users are never required to select a context.
- Implemented label normalisation so different spellings (for example "Mobile_Phone", "mobile-phone") match the same object.
- Implemented custom phrase management (add_custom_phrase, remove_custom_phrase, get_custom_phrases). Users can save general phrases without selecting an object, or phrases linked to a specific object.
- Implemented persistent storage in custom_phrases.json, with validation (empty, too long and duplicate phrases) and safe handling of missing or damaged files.
- Added get_supported_labels() and get_supported_contexts() to check the phrase library against the class list and to support a context menu in the UI.

Independent contributions without AI:

AI-assisted contributions:

## Anis — Speech and Accessibility

### Assigned responsibilities:
- Text-to-speech functionality.
- Speech playback controls.
- Speech accessibility.
- Speech module testing.

### Completed contributions:

Independent contributions without AI:

AI-assisted contributions:
