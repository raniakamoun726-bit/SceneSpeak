SceneSpeak: Integration Plan

Project workflow

1. User uploads an image.
2. User selects an object or region.
3. Application crops the selected region.
4. TensorFlow model recognises the object.
5. Phrase suggestion module returns relevant communication options.
6. User selects and confirms a phrase.
7. Text-to-speech reads the selected phrase aloud.

Module responsibilities

| Module | Expected input | Expected output |
|---|---|---|
| Image selection | Original image and selected region | Cropped image |
| TensorFlow model | Cropped image | Object label |
| Phrase suggestions | Object label and context | List of phrases |
| Text-to-speech | Selected phrase | Spoken audio |

Integration principles

- Each module should use functions rather than one large script.
- Modules should be independent and reusable.
- Each member should document their functions and dependencies.
- Use placeholder predictions until the real TensorFlow model is ready.
- The user must choose the phrase; the model must not assume their intention.
