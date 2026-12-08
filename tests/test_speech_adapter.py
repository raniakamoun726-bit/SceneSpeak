"""Offline checks for the server-side speech adapter contract."""

import os
import unittest
from unittest import mock

os.environ["SCENESPEAK_SKIP_DOTENV"] = "1"

from backend import speech_adapter
from backend import server


class SpeechAdapterTests(unittest.TestCase):
    def test_disconnected_speech_returns_none_for_device_fallback(self):
        with mock.patch.object(speech_adapter, "is_connected", return_value=False):
            self.assertIsNone(speech_adapter.speak("hello", "Lumi"))

    def test_service_error_is_not_retried_with_a_second_api_call(self):
        failure = RuntimeError("Gemini TTS quota reached (HTTP 429).")
        with mock.patch.object(speech_adapter, "is_connected", return_value=True), \
             mock.patch.object(speech_adapter.tts, "synthesize", side_effect=failure) as synthesize:
            with self.assertRaisesRegex(RuntimeError, "quota reached"):
                speech_adapter.speak("hello", "Bodi")
        synthesize.assert_called_once_with("hello", "Bodi")

    def test_quota_failure_is_reported_as_device_voice_fallback(self):
        with mock.patch.object(server.speech_adapter, "speak", side_effect=RuntimeError("Gemini TTS quota reached (HTTP 429).")):
            with self.assertRaises(server.HTTPException) as raised:
                server.speak(server.SpeakRequest(text="hello", voice="Lumi"))
        self.assertEqual(raised.exception.status_code, 429)
        self.assertIn("device voice is used instead", raised.exception.detail)


if __name__ == "__main__":
    unittest.main()
