# SceneSpeak: Test Results

## Phrase Module Testing

- Tested by: Rania
- Test file: tests/test_phrases.py
- Environment: Windows, Python 3.14

| Result | Number |
|---|---:|
| Total checks | 23 |
| Passed | 23 |
| Failed | 0 |
| Pass rate | 100% |

### Phrase Module Conclusion

All implemented phrase module checks passed during local testing. The tested functionality is ready for the next stage of application integration.

## Speech Module Testing

- Tested by: Anis
- Test files: `tests/test_tts.py`, `tests/test_speech_adapter.py`
- Environment: Windows, Python 3.13
- Testing methods: Automated tests and manual testing through the SceneSpeak interface

### Automated Testing

The speech module was tested to check audio processing, caching, voice selection, and error handling.

| Result | Number |
|---|---:|
| Total checks | 10 |
| Passed | 10 |
| Failed | 0 |
| Pass rate | 100% |

The automated tests were developed and executed with Codex assistance. They used mocked API responses rather than live Gemini requests.

### Manual Speech Testing

The speech functionality was also tested through the SceneSpeak interface.

| Test | Result |
|---|---|
| Speech playback using Gemini voices | Passed |
| Lumi and Bodi voice selection | Passed |
| Repaired WAV audio playback | Passed |
| Browser speech when Gemini is unavailable | Passed |
| Play button in browser fallback mode | Passed |
| Stop button in browser fallback mode | Passed |
| Slow speech speed | Passed |
| Fast speech speed | Passed |
| Volume adjustment | Passed |
| Switching between suggested phrases | Passed |
| Existing Say it screen functionality | Passed |

### Issues Identified and Resolved

During testing, an unwanted noise was noticed at the end of some Gemini recordings. The problem was investigated, and the WAV audio-processing code was improved. Previously generated recordings were also repaired and tested successfully.

Another issue occurred when the Gemini API reached its free-tier request limit. The application automatically switched to the browser's built-in speech. Additional testing confirmed that speech playback, stopping, speed adjustment, and volume control worked when the Gemini connection was disabled.

### Live Gemini API Testing

On 16 December 2026, I tested live Gemini speech generation through the `POST /api/speak` endpoint using both Lumi and Bodi. Both requests returned WAV recordings, which I saved and played. The audio was clear, with no unwanted noise at the end.

These tests verified the speech service independently of the full application integration.

### Speech Module Conclusion

The Text-to-Speech module passed all 10 automated tests. Manual testing confirmed that the browser fallback, playback controls and repaired WAV recordings worked correctly. Live Gemini testing was also successful using both Lumi and Bodi. The module is ready for group review and final application integration.

## Object Prediction Testing

- Tested by: Rania
- Test file: `tests/test_prediction.py`
- Testing methods: Automated and manual testing

| Image type | Correct predictions | Accuracy |
|---|---:|---:|
| Original images | 3/5 | 60% |
| Cropped images | 5/5 | 100% |

The results showed that selecting and cropping objects more precisely improved recognition accuracy for the five tested images.

## Image Input Validation

| Result | Number |
|---|---:|
| Total checks | 5 |
| Passed | 5 |
| Failed | 0 |

Input validation was tested to verify that missing, empty and incorrectly formatted images were handled correctly.

## Automated Integration Testing

- Tested by: Rania
- Test file: `tests/test_integration.py`

| Result | Number |
|---|---:|
| Total checks | 31 |
| Passed | 31 |
| Failed | 0 |
| Pass rate | 100% |

The tests verified compatibility between the object recognition and phrase suggestion modules, prediction confidence values, context handling and phrase availability.

## Manual Edge-Case Testing

| Test case | Result |
|---|---|
| EC-01: No object selected | Passed |
| EC-02: Unsupported object | Passed |
| EC-03: Maximum object selections | Passed |
| EC-04: Undo object selection | Passed |
| EC-05: Empty custom phrase | Passed |
| EC-06: Duplicate custom phrase | Passed |
| EC-07: Default context | Passed |
| EC-08: Whole photo selection | Passed |

All eight edge-case checks passed.

Manual label correction and phrase updates were also successfully verified.

## Integration Testing Conclusion

The completed tests confirmed that the object prediction and phrase suggestion modules worked together correctly for the tested cases. Object recognition remains dependent on image quality and selection accuracy.

ChatGPT assisted with improving the testing scripts and providing testing commands. The tests were executed locally, and the actual results were personally observed and verified.

Further testing evidence is available in `tests/evidence/` and Section 5.0 of the final report.
