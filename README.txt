SCENESPEAK: USER INSTRUCTION MANUAL

See it. Circle it. Say it.

1. APPLICATION OVERVIEW

SceneSpeak is an assistive communication web application that helps individuals with speech difficulties communicate using object recognition, phrase suggestions and text-to-speech.

2. SYSTEM REQUIREMENTS

- Python 3.12.10 (recommended)
- A modern web browser, such as Google Chrome
- Required Python libraries listed in requirements.txt
- Trained TensorFlow model and class names file
- Internet connection and Gemini API key for Gemini speech generation (optional)
- Speakers or headphones for speech output

3. INSTALLATION

Step 1: Extract the project ZIP file.

Step 2: Open Command Prompt inside the project folder.

Step 3: Install the required libraries using:

pip install -r requirements.txt

Step 4: Make sure the following files are available inside ml/model/:

- model.keras
- class_names.json

4. RUNNING THE APPLICATION

Open Command Prompt inside the project folder and enter:

python main.py

Open a web browser and visit:

http://127.0.0.1:8000

Keep Command Prompt open while using the application.

5. HOW TO USE SCENESPEAK

1. Upload or take a photograph.
2. Select up to three objects in the photograph.
3. Review the recognised objects.
4. Manually correct any incorrect object labels.
5. Select or enter your current location.
6. Choose a suggested phrase or create a personalised phrase.
7. Use the speech playback feature to read the phrase aloud.
8. Adjust the speech speed and volume if needed.

6. SUPPORTED OBJECTS

- Backpack
- Book
- Bottle
- Chair
- Coffee cup
- Desk
- Door
- Laptop
- Mobile phone
- Whiteboard

7. SUPPORTED LOCATIONS

- General
- Classroom
- Library
- Home
- Cafeteria

Users can also enter a custom location. General phrases are used when specific location-based phrases are unavailable.

8. TROUBLESHOOTING

- Missing libraries: Run the installation command again.
- Model not loading: Check that both required model files are in ml/model/.
- Incorrect object prediction: Select the object more precisely or manually correct its label.
- Gemini speech unavailable: Use the browser speech fallback.
- Application not opening: Check that the Python server is running.
- No audio: Check the device volume and browser audio settings.

9. ADDITIONAL DOCUMENTATION

CONTRIBUTIONS.md – Individual team contributions and AI assistance.

REFERENCES.md – External resources used during development.

ml/README.md – Dataset preparation and model development.

tests/TEST_RESULTS.md – Testing documentation.

Developed for AIT102: Python and TensorFlow Programming.
Xiamen University Malaysia.
