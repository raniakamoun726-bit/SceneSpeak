 SceneSpeak - Individual Contributions

Each team member must document their actual contributions throughout the project.

## Rania - Project Coordinator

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
- Tested the model on 30 photos from Wikimedia Commons: 27 of 30 correct (9 Dec 2026).
- Made a chart of the training and validation accuracy (`ml/results/accuracy.png`).

Independent contributions without AI:
- None for the dataset part. See AI-assisted contributions.

AI-assisted contributions:
- Used Claude (AI assistant) for the dataset comparison, the box counting, the sample scripts (`class_list.py`, `download_sample.py`, `crop_sample.py`, `count_boxes.py`) and the sample dataset part of `ml/README.md`.
- Used Claude for the training scripts (`split_dataset.py`, `train_model.py`, `evaluate_model.py`) and the first model part of `ml/README.md`.
- Used Claude for `ml/test_own_photos.py`, the Wikimedia Commons test and their parts of `ml/README.md`.
- Used ChatGPT for `ml/plot_history.py`, the script that makes the accuracy chart.

## Yassin - Machine Learning

### Assigned responsibilities:
- TensorFlow model development.
- Model training.
- Model evaluation.
- Object prediction.

### Completed contributions:

Independent contributions without AI:

AI-assisted contributions:

## Sodiq - Frontend and Backend

### Assigned responsibilities:
- HTML, CSS and JavaScript development.
- FastAPI backend.
- Image upload.
- Object selection and cropping.
- User interface functionality.

### Completed contributions:

Independent contributions without AI:

AI-assisted contributions:

## Zeng Xuan - Phrase Suggestion System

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

## Anis - Speech and Accessibility

### Assigned responsibilities:
- Text-to-speech functionality.
- Speech playback controls.
- Speech accessibility.
- Speech module testing.

### Completed contributions:

Independent contributions without AI:

AI-assisted contributions:
