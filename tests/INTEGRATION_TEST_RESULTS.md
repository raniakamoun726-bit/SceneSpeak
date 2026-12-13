\# SceneSpeak - Integration Testing Results



Tested by: Rania  

Date: 9 December 2026    

Testing environment: Windows, Python 3.12.10, TensorFlow 2.22.0



\## 1. Testing Objectives



\- Verify that the trained model loads correctly.

\- Connect the prediction module to the application.

\- Compare original and cropped image predictions.

\- Test the interaction between the different modules.

\- Check how the application handles unexpected user actions.



\## 2. Prediction Module Testing



| Test | Result |

|---|---|

| Load trained model | Pass |

| Load class names | Pass |

| Import prediction function | Pass |

| Execute object prediction | Pass |

| Connect model to backend | Pass |



Evidence: `evidence/backend\_connected`



\## 3. Original vs Cropped Image Testing



Five images were tested first using the prediction script and then through the application's object selection and cropping feature.



| Object | Original prediction | Confidence | Cropped prediction | Confidence |

|---|---|---|---|---|

| Laptop | Book | 77.85% | Laptop | 90% |

| Bottle | Bottle | 97.21% | Bottle | 87% |

| Book | Book | 98.36% | Book | 98% |

| Chair | Chair | 68.76% | Chair | 65% |

| Mobile phone | Book | 47.02% | Mobile phone | 48% |



\- Original images: 3/5 correct (60%).

\- Cropped images: 5/5 correct (100%).



\### Observations



\- Cropping corrected both initial incorrect predictions.

\- Removing unnecessary background can improve recognition.

\- Confidence does not always increase after cropping.

\- These results are based on only five images and do not represent the overall model accuracy.



Evidence:



\- `evidence/initial\_laptop\_failed`

\- `evidence/original\_predictions`

\- `evidence/cropped\_laptop`

\- `evidence/cropped\_phone`

\- `evidence/cropped\_chair`

\- `evidence/cropped\_book`

\- `evidence/cropped\_bottle`



\## 4. Multiple Object Testing



Three objects were selected separately from the same image.



| Expected object | Predicted object | Confidence | Result |

|---|---|---|---|

| Laptop | Laptop | 90% | Pass |

| Bottle | Bottle | 66% | Pass |

| Mobile phone | Laptop | 52% | Fail |



Recognition result: 2/3 correct.



All three selected regions were processed separately. The incorrect mobile phone prediction was successfully corrected manually.



Evidence:



\- `evidence/multiple\_laptop`

\- `evidence/multiple\_bottle`

\- `evidence/multiple\_phone\_failed`



\## 5. Functional Integration Testing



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

| FT-12 | Browser text-to-speech | Pending |



Evidence:



\- `evidence/classroom\_laptop\_phrases`

\- `evidence/classroom\_bottle\_phrases`

\- `evidence/unknown\_location`

\- `evidence/api\_requests\_success`



Other functional results were recorded through manual testing.



\## 6. Edge-Case Testing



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



Total: 8/8 passed.



\## 7. Limitations



\- The model currently supports 10 object categories.

\- Incorrect predictions can occur even with high confidence.

\- Unsupported objects may be classified as one of the supported categories.

\- The user can manually correct incorrect predictions.

\- Unknown locations use general phrase suggestions.



\## 8. Conclusion



The prediction module was successfully integrated with the frontend, backend and phrase suggestion system. All completed functional and edge-case tests passed. Some object classification errors were identified and documented.



Final speech testing and testing of the fully merged application are still pending.



