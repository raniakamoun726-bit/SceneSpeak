# SceneSpeak - Integration Testing Results

**Tested by:** Rania

**Testing dates:** 9–13 December 2026

**Testing environment:** Windows, Python 3.12.10, TensorFlow 2.22.0

## 1. Testing Objectives

- Verify that the trained model loads correctly.
- Connect the prediction module to the application.
- Compare original and cropped image predictions.
- Test the interaction between different modules.
- Check how the application handles unexpected user actions.
- Improve model and image input validation.
- Automate integration testing.

## 2. Prediction Module Testing

| Test | Result |
|---|---|
| Load trained model | Pass |
| Load class names | Pass |
| Import prediction function | Pass |
| Execute object prediction | Pass |
| Connect model to backend | Pass |

Evidence:
- `evidence/backend_connected.png`
- `evidence/python_environment.png`

## 3. Original vs Cropped Image Testing

Five images were tested first using the prediction script and then through the application's object selection and cropping feature.

| Object | Original prediction | Confidence | Cropped prediction | Confidence |
|---|---|---|---|---|
| Laptop | Book | 77.85% | Laptop | 90% |
| Bottle | Bottle | 97.21% | Bottle | 87% |
| Book | Book | 98.36% | Book | 98% |
| Chair | Chair | 68.76% | Chair | 65% |
| Mobile phone | Book | 47.02% | Mobile phone | 48% |

### Results

- Original images: 3/5 correct (60%).
- Cropped images: 5/5 correct (100%).
- Improvement: 40 percentage points.

### Observations

- Cropping corrected both initial incorrect predictions.
- Removing unnecessary background can improve recognition.
- Confidence does not always increase after cropping.
- These results are based on only five images and do not represent the overall model accuracy.

Evidence:
- `evidence/initial_laptop_failed.png`
- `evidence/original_predictions.png`
- `evidence/cropped_laptop.png`
- `evidence/cropped_phone.png`
- `evidence/cropped_chair.png`
- `evidence/cropped_book.png`
- `evidence/cropped_bottle.png`

## 4. Multiple Object Testing

Three objects were selected separately from the same image.

| Expected object | Predicted object | Confidence | Result |
|---|---|---|---|
| Laptop | Laptop | 90% | Pass |
| Bottle | Bottle | 66% | Pass |
| Mobile phone | Laptop | 52% | Fail |

Recognition result: 2/3 correct.

All three selected regions were processed separately. The incorrect mobile phone prediction was successfully corrected manually.

Evidence:
- `evidence/multiple_laptop.png`
- `evidence/multiple_bottle.png`
- `evidence/multiple_phone_failed.png`

## 5. Functional Integration Testing

| ID | Function tested | Result |
|---|---|---|
| FT-01 | Image upload | Pass |
| FT-02 | Object selection and cropping | Pass |
| FT-03 | Multiple object selection | Pass |
| FT-04 | Switching between selected objects | Pass |
| FT-05 | Classroom-specific phrase suggestions | Pass |
| FT-06 | Manual label correction | Pass |
| FT-07 | Phrase updates after label correction | Pass |
| FT-08 | Custom phrase creation | Pass |
| FT-09 | Custom phrase persistence | Pass |
| FT-10 | Custom phrase deletion | Pass |
| FT-11 | Unknown location fallback to general phrases | Pass |
| FT-12 | Final integrated speech testing | Pending |

### Unknown Location Testing

Hospital was entered as a custom location that is not included in the supported context list.

The application returned general bottle-related phrases instead of producing an error.

Evidence:
- `evidence/classroom_laptop_phrases.png`
- `evidence/classroom_bottle_phrases.png`
- `evidence/unknown_location_input.png`
- `evidence/unknown_location_result.png`
- `evidence/api_requests_success.png`

Other functional results were recorded through manual testing.

## 6. Edge-Case Testing

| ID | Test case | Expected behaviour | Result |
|---|---|---|---|
| EC-01 | No object selected | Prevent invalid continuation | Pass |
| EC-02 | Unsupported object | Application remains usable | Pass |
| EC-03 | More than three selections | Enforce selection limit | Pass |
| EC-04 | Undo selection | Remove the last selection | Pass |
| EC-05 | Empty custom phrase | Reject empty input | Pass |
| EC-06 | Duplicate custom phrase | Prevent duplicate entries | Pass |
| EC-07 | No context selected | Use general phrases | Pass |
| EC-08 | Whole photo selection | Process image without crashing | Pass |

**Total: 8/8 passed.**

## 7. Phrase Module Testing

The phrase module was tested using `tests/test_phrases.py`.

| Result | Number |
|---|---:|
| Total checks | 23 |
| Passed | 23 |
| Failed | 0 |
| Pass rate | 100% |

The tests covered supported object labels, phrase availability, context handling, label normalisation, custom phrase storage, input validation and duplicate prevention.

The automated tests were also rerun after updating the phrase module.

Additional details are available in `tests/TEST_RESULTS.md`.

## 8. Prediction Module Improvements

The prediction module (`ml/predict.py`) was improved to make it more reliable and easier to maintain.

### Implemented improvements

- Check whether the trained model file exists.
- Check whether the class names file exists.
- Check whether the number of model outputs matches the number of class names.
- Reject missing or empty images.
- Validate image dimensions.
- Validate RGB colour channels.
- Separate image preparation into the `prepare_image()` function.

The existing `predict_object()` interface was maintained to ensure compatibility with the backend.

### Image Validation Testing

| ID | Test case | Expected behaviour | Result |
|---|---|---|---|
| IV-01 | Missing image | Reject input | Pass |
| IV-02 | Empty image | Reject input | Pass |
| IV-03 | Invalid image dimensions | Reject input | Pass |
| IV-04 | Invalid RGB channels | Reject input | Pass |
| IV-05 | Valid RGB image | Add batch dimension | Pass |

**Total: 5/5 passed.**

These checks were performed manually using the Python interactive environment. Invalid inputs produced the expected error messages, while valid RGB input was prepared successfully.

Evidence:
- `evidence/image_validation_tests.png`
- `evidence/rgb_validation_tests.png`

## 9. Improved Prediction Testing

The original prediction testing script (`tests/test_prediction.py`) was improved to provide a more detailed analysis of recognition results.

### Added functionality

- Automatic accuracy calculation.
- Average prediction confidence calculation.
- List of incorrectly classified images.
- Summary of correct and incorrect predictions.

### Prediction Results

| Measurement | Result |
|---|---|
| Total images | 5 |
| Correct predictions | 3 |
| Incorrect predictions | 2 |
| Accuracy | 60% |
| Incorrectly classified images | Laptop.jpeg, Mobile_phone.jpeg |

The average confidence is calculated and displayed automatically by the testing script.

Accuracy measures how many predictions are correct, while confidence represents how strongly the model favours its predictions. A high confidence score does not always mean that a prediction is correct.

Evidence:
- `evidence/improved_prediction_tests.png`

## 10. Automated Integration Testing

A new testing script, `tests/test_integration.py`, was implemented to check the connection between the prediction and phrase suggestion modules.

### Testing Functions

| Function | Purpose |
|---|---|
| `check_result()` | Display and count test results |
| `test_label_compatibility()` | Compare model labels with supported phrase labels |
| `test_prediction_and_phrases()` | Check the connection between recognition and phrase suggestions |
| `test_context_integration()` | Check context-based suggestions and fallback |
| `test_label_correction()` | Check phrase changes when the object label changes |
| `test_multiple_images()` | Check predictions and phrase suggestions for five images |
| `test_all_contexts()` | Check phrase availability in supported contexts |
| `run_tests()` | Execute all integration checks and display the summary |

### Test Coverage

| Testing category | Number of checks |
|---|---:|
| Model and phrase label compatibility | 1 |
| Prediction and phrase integration | 4 |
| Context integration | 4 |
| Label-dependent phrase changes | 2 |
| Multiple sample images | 15 |
| Supported contexts | 5 |
| **Total** | **31** |

These checks verify that the prediction and phrase modules work together, even when an object is incorrectly classified.

The automated tests focus on Python module integration. Frontend functionality and user interactions were tested separately through manual application testing.

Evidence:
- `evidence/automated_integration_tests.png`

## 11. Testing Instructions

Run the following commands from the main project folder with the required Python environment activated.

### Phrase module testing

`python -m tests.test_phrases`

### Object prediction testing

`python -m tests.test_prediction`

### Integration testing

`python -m tests.test_integration`

### Manual application testing

`python main.py`

Open `http://127.0.0.1:8000` in a web browser.

## 12. Limitations

- The model currently supports 10 object categories.
- Incorrect predictions can occur even with high confidence.
- Unsupported objects may be classified as one of the supported categories.
- The user can manually correct incorrect predictions.
- Unknown locations use general phrase suggestions.
- The original and cropped image experiment uses a small sample of five images.
- The automated integration tests do not replace complete frontend and backend testing.
- Final speech verification is required after merging the speech module updates.

## 13. Future Improvements

- Increase the number of supported object categories.
- Test the model using more real-world photographs.
- Improve recognition of difficult objects.
- Expand automated testing to cover backend endpoints.
- Improve handling of unsupported objects.


## 15. Conclusion

The prediction module was successfully integrated with the frontend, backend and phrase suggestion system.

The prediction module was improved through input validation, model compatibility checking and modular programming. The testing scripts were also expanded to provide more detailed results and automate integration checks.

The completed tests showed that the application can process selected objects, generate relevant phrases and handle several unexpected inputs. Some object recognition errors were identified and documented.

The remaining step is to verify the fully merged application, including the updated speech functionality.
