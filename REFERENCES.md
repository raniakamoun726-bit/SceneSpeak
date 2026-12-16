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
| Open Images V7 dataset (Google) | https://storage.googleapis.com/openimages/web/index.html | Diyor | Source of the sample photos and object boxes for the first class list. Images are listed as CC BY 2.0, annotations as CC BY 4.0. | Only a small sample is used (about 100 photos per class). Boxes are cut out into one picture per object. |
| FiftyOne dataset zoo, Open Images V7 page | https://docs.voxel51.com/dataset_zoo/datasets/open_images_v7.html | Diyor | Downloading a small part of Open Images by class name (`ml/download_sample.py`). | The documented `load_zoo_dataset` call is put in a loop over our own class list with a fixed seed. |
| Open Images box annotation files | https://storage.googleapis.com/openimages/v6/oidv6-train-annotations-bbox.csv | Diyor | Counting how many usable boxes each candidate class has before choosing the classes. | None. The file is only read and counted. |
| TensorFlow tutorial: Transfer learning and fine-tuning | https://www.tensorflow.org/tutorials/images/transfer_learning | Diyor | The idea for `ml/train_model.py`: frozen MobileNetV2 base, new softmax layer, data augmentation layers. | Our own 10 classes and split. Resizing and pixel scaling are put inside the model. No fine-tuning step yet. |
| Keras MobileNetV2 (ImageNet weights) | https://keras.io/api/applications/mobilenet/ | Diyor | Pretrained base of the object classifier. | Used frozen, without its top layer. |
| TensorFlow | https://www.tensorflow.org/ | Rania | Loading the trained model and performing object predictions. | Used with the team's trained MobileNetV2 model. |
| NumPy | https://numpy.org/ | Rania | Converting images into arrays and finding the highest prediction score. | Applied to cropped object images. |
| Pillow | https://python-pillow.org/ | Rania | Opening test images and converting them to RGB. | Used in prediction testing. |
| Python | https://www.python.org/ | Rania | Python 3.12.10 development environment. | Used for implementation and testing. |
| Google Gemini TTS Documentation | https://ai.google.dev/gemini-api/docs/speech-generation | Anis | Reference for Gemini text-to-speech integration, voice configuration, and audio generation. | Worked on integrating speech generation into SceneSpeak, including audio processing, caching, and error handling. |
| Google AI Studio | https://aistudio.google.com/ | Anis | Used to manage Gemini API access, monitor API usage limits, and investigate speech generation errors. | Investigated API quota errors and tested browser speech fallback when Gemini was unavailable. |
| FastAPI Documentation | https://fastapi.tiangolo.com/advanced/custom-response/ | Anis | Reference for connecting Python speech functionality to the backend and returning audio responses. | Worked on integrating the speech module with the FastAPI backend and tested the speech endpoints. |
| MDN Web Speech API | https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis | Anis | Reference for browser-based speech synthesis, including starting and stopping speech. | Worked on browser speech fallback functionality and tested playback controls when Gemini was unavailable. |
| MDN SpeechSynthesisUtterance | https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/rate | Anis | Reference for controlling the speaking speed of browser-generated speech. | Tested the Slow, Normal, and Fast speed controls and verified their JavaScript settings using Chrome Developer Tools. |
| pyttsx3 Documentation | https://pyttsx3.readthedocs.io/en/latest/ | Anis | Reference for the initial offline Python text-to-speech implementation. | Worked on developing and testing the initial Python speech prototype before integrating the Gemini-based implementation. |
| Wikimedia Commons | https://commons.wikimedia.org/ | Diyor | External photographs for model evaluation. | Selected photographs representing the ten supported object classes. |
| Classification evaluation metrics – Opitz (2024) | https://doi.org/10.1162/tacl_a_00675 | Yassin | Understanding classification evaluation metrics. | Applied to model performance analysis. |
| Evaluation metrics and statistical tests – Rainio et al. (2024) | https://doi.org/10.1038/s41598-024-56706-x | Yassin | Reference for machine learning evaluation metrics. | Applied to precision, recall and F1-score analysis. |
| Python 3.12.10 | https://www.python.org/downloads/release/python-31210/ | Yassin | Python development environment. | Used for evaluation verification. |
| FastAPI – Request files | https://fastapi.tiangolo.com/tutorial/request-files/ | Sodiq | Image upload and backend requests. | Applied to SceneSpeak's image upload functionality. |
| FastAPI – Static files | https://fastapi.tiangolo.com/tutorial/static-files/ | Sodiq | Serving frontend files. | Applied to the application interface. |
| FastAPI – Testing | https://fastapi.tiangolo.com/tutorial/testing/ | Sodiq | API testing. | Applied to backend verification. |
| Google Fonts – Atkinson Hyperlegible Next | https://fonts.google.com/specimen/Atkinson+Hyperlegible+Next | Sodiq | Accessible interface typography. | Used in the application design. |
| Google Fonts – Lexend | https://fonts.google.com/specimen/Lexend | Sodiq | Interface typography. | Used in the application design. |
| Lucide | https://lucide.dev/ | Sodiq | Interface icons. | Used in SceneSpeak's interface. |
| MDN – Pointer events | https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events | Sodiq | Pointer-based user interaction. | Applied to object selection. |
| MDN – Canvas drawImage() | https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage | Sodiq | Image drawing and cropping. | Applied to selected object regions. |
| MDN – Canvas toBlob() | https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/toBlob | Sodiq | Image conversion. | Applied to cropped image preparation. |
| MDN – FormData | https://developer.mozilla.org/en-US/docs/Web/API/FormData | Sodiq | Sending data to the backend. | Applied to image upload requests. |
| ngrok | https://ngrok.com/docs | Sodiq | Temporary application sharing. | Used during development and testing. |
| Playwright for Python | https://playwright.dev/python/ | Sodiq | Browser testing. | Used for interface verification. |
| Uvicorn | https://www.uvicorn.org/ | Sodiq | Running the FastAPI server. | Used to launch SceneSpeak. |

## Requirements

All borrowed or adapted code must include the relevant source URL in the source code comments.

Only resources actually used by the team should be recorded.
