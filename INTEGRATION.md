# SceneSpeak — Integration Plan

## Project Objective

SceneSpeak is an image-based communication assistance application that helps users communicate their needs using objects in their surroundings.

The application is designed for different everyday environments and is not limited to classrooms.

The user always decides what they want to communicate.

## Technology Stack

- Frontend: HTML, CSS and vanilla JavaScript.
- Backend: FastAPI and Python.
- Machine learning: TensorFlow/Keras.
- Custom phrase storage: JSON.
- Collaboration: GitHub.

## Application Workflow

1. The user captures or uploads an image.
2. The user selects an object or region.
3. The application crops the selected region.
4. The TensorFlow model predicts the object category.
5. The phrase module returns relevant communication options.
6. The user selects or writes a phrase.
7. Text-to-speech reads the selected phrase aloud.

## Module Responsibilities

| Component | Responsible Member |
|---|---|
| Main application and integration | Rania |
| Dataset preparation | Diyor |
| TensorFlow model | Diyor and Yassin |
| Frontend and FastAPI | Sodiq |
| Phrase suggestion system | Zeng Xuan |
| Speech and accessibility | Anis |
| Integration and end-to-end testing | Rania |

## Confirmed Phrase Module Interfaces

File: communication/phrases.py

- suggest_phrases(label, context, limit)
- get_custom_phrases(label=None)
- add_custom_phrase(phrase, label=None)
- remove_custom_phrase(phrase, label=None)
- get_supported_labels()

The default context should be changed to general communication. Additional contexts may be supported without requiring the user to select one.

## Proposed Model Interface

predict_object(cropped_image)

Expected input: Cropped object image.

Expected output: Recognised object label.

The exact image format and prediction interface must be confirmed with Diyor and Yassin.

## Speech Interface

The speech implementation and its interface will be confirmed with Anis and Sodiq.

## Integration Principles

- Preserve existing working components.
- Develop modules independently using agreed interfaces.
- Use placeholder predictions until the trained model is available.
- Do not automatically infer the user's intentions or emotions.
- Each member tests their own module before integration.
- The coordinator performs complete application testing.
- Document AI assistance, external resources and independent contributions.
- Record actual implementation and testing results.

## Pending Decisions

- Final object categories.
- Model input format.
- FastAPI endpoints.
- Frontend directory structure.
- Speech implementation.
- Final dependencies.
