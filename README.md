# SceneSpeak

**See it. Circle it. Say it.**

SceneSpeak is an AI-powered assistive communication web application designed to help individuals with speech difficulties express their everyday needs using photographs, object recognition and text-to-speech.

## Main Features

- Photo upload and selection of up to three objects.
- AI-based recognition of 10 everyday objects.
- Manual correction of incorrect predictions.
- Location-based phrase suggestions.
- Personalised phrase creation and storage.
- Text-to-speech with browser speech fallback.
- Adjustable speech speed and volume.

## Technologies Used

- Python
- TensorFlow and MobileNetV2
- FastAPI
- HTML, CSS and JavaScript
- Google Gemini Text-to-Speech
- Web Speech API

## Getting Started

1. Install Python 3.12.10.
2. Install the required dependencies:

   `pip install -r requirements.txt`

3. Ensure that `model.keras` and `class_names.json` are available in the `ml/model/` folder.
4. Run the application:

   `python main.py`

5. Open `http://127.0.0.1:8000` in your browser.

The trained model is provided separately from the GitHub repository due to file size limitations.

## Team Members

| Member | Responsibility |
|---|---|
| Diyor | Dataset preparation and machine learning |
| Yassin | Model evaluation and testing |
| Rania | Project coordination, prediction, integration and testing |
| Sodiq | Frontend and backend development |
| Zeng Xuan | Phrase suggestion system |
| Anis | Text-to-speech and accessibility |

## Documentation

- [Individual Contributions](CONTRIBUTIONS.md)
- [External References](REFERENCES.md)
- [Dataset and Model Documentation](ml/README.md)
- [Testing Results](tests/TEST_RESULTS.md)

## Academic Project

Developed for AIT102 — Python and TensorFlow Programming at Xiamen University Malaysia.
