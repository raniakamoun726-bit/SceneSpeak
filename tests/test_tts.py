"""Offline tests for SceneSpeak TTS. No .env file or network access is used."""

import base64
import io
import json
import os
import tempfile
import threading
import time
import unittest
import wave
from unittest import mock

# Prevent the production module from even checking for a local .env file.
os.environ["SCENESPEAK_SKIP_DOTENV"] = "1"

from speech import tts


def make_wav(samples=b"\x00\x00\x01\x00", rate=24000):
    target = io.BytesIO()
    with wave.open(target, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(rate)
        wav.writeframes(samples)
    return target.getvalue()


class TTSTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.cache_patch = mock.patch.object(tts, "CACHE_DIR", __import__("pathlib").Path(self.temp.name))
        self.cache_patch.start()
        self.key_patch = mock.patch.object(tts, "_api_key", return_value="offline-test-key")
        self.key_patch.start()

    def tearDown(self):
        self.key_patch.stop()
        self.cache_patch.stop()
        self.temp.cleanup()

    def test_pcm_and_wav_conversion_remove_nested_header(self):
        clean = tts._to_wav(b"\x00\x00\x01\x00", 16000)
        nested = tts._to_wav(clean, 24000)
        fixed = tts._to_wav(nested, 24000)
        with wave.open(io.BytesIO(fixed), "rb") as wav:
            self.assertEqual((wav.getnchannels(), wav.getsampwidth(), wav.getframerate()), (1, 2, 16000))
            self.assertEqual(wav.readframes(wav.getnframes()), b"\x00\x00\x01\x00")

    def test_current_interactions_response_and_lumi_voice(self):
        audio = make_wav()
        payload = {"steps": [{"type": "model_output", "content": [{"type": "audio", "data": base64.b64encode(audio).decode()}]}]}
        response = mock.MagicMock()
        response.__enter__.return_value.read.return_value = json.dumps(payload).encode()
        with mock.patch.object(tts.urllib.request, "urlopen", return_value=response) as urlopen:
            output, mime = tts.synthesize("hello", "Lumi")
        self.assertEqual(mime, "audio/wav")
        self.assertEqual(output, audio)
        req = urlopen.call_args.args[0]
        body = json.loads(req.data)
        self.assertEqual(req.full_url, tts.API_URL)
        self.assertEqual(body["model"], tts.MODEL)
        self.assertEqual(body["generation_config"]["speech_config"], [{"voice": "Lumi"}])

    def test_bodi_preserved_and_invalid_voice_uses_default(self):
        with mock.patch.object(tts.urllib.request, "urlopen") as urlopen:
            urlopen.side_effect = lambda *args, **kwargs: urllib_response(make_wav())
            tts.synthesize("first", "Bodi")
            tts.synthesize("second", "not-a-voice")
        bodies = [json.loads(call.args[0].data) for call in urlopen.call_args_list]
        self.assertEqual(bodies[0]["generation_config"]["speech_config"][0]["voice"], "Bodi")
        self.assertEqual(bodies[1]["generation_config"]["speech_config"][0]["voice"], "Lumi")

    def test_valid_cache_hit_skips_network_and_invalid_cache_is_kept(self):
        phrase = "cached phrase"
        path = tts._cache_path(phrase, "Lumi")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(make_wav())
        with mock.patch.object(tts.urllib.request, "urlopen", side_effect=AssertionError("network used")):
            self.assertEqual(tts.synthesize(phrase, "Lumi")[0], make_wav())
        broken = tts._cache_path("bad cache", "Lumi")
        broken.write_bytes(b"not a wav")
        with mock.patch.object(tts.urllib.request, "urlopen", side_effect=AssertionError("network used")):
            with self.assertRaisesRegex(RuntimeError, "Cached speech"):
                tts.synthesize("bad cache", "Lumi")
        self.assertTrue(broken.exists())

    def test_nested_cache_is_repaired_in_place(self):
        phrase = "old cached phrase"
        path = tts._cache_path(phrase, "Bodi")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(tts._to_wav(make_wav()))
        result, _ = tts.synthesize(phrase, "Bodi")
        self.assertEqual(result, make_wav())
        self.assertEqual(path.read_bytes(), make_wav())

    def test_concurrent_prefetch_and_play_generate_once(self):
        audio = make_wav()
        calls = []
        barrier = threading.Barrier(2)

        def fake_urlopen(request, timeout):
            calls.append(request)
            time.sleep(0.08)
            response = mock.MagicMock()
            response.__enter__.return_value.read.return_value = json.dumps({
                "steps": [{"type": "model_output", "content": [{"type": "audio", "data": base64.b64encode(audio).decode()}]}]
            }).encode()
            return response

        def run():
            barrier.wait()
            return tts.synthesize("same phrase", "Lumi")

        with mock.patch.object(tts.urllib.request, "urlopen", side_effect=fake_urlopen):
            threads = [threading.Thread(target=run) for _ in range(2)]
            for thread in threads: thread.start()
            for thread in threads: thread.join()
        self.assertEqual(len(calls), 1)

    def test_quota_errors_have_clear_message(self):
        error = urllib_error_429()
        with mock.patch.object(tts.urllib.request, "urlopen", side_effect=error):
            with self.assertRaisesRegex(RuntimeError, "quota reached"):
                tts.synthesize("quota phrase", "Lumi")


def urllib_response(audio):
    import urllib.request
    payload = {"steps": [{"type": "model_output", "content": [{"type": "audio", "data": base64.b64encode(audio).decode()}]}]}
    response = mock.MagicMock()
    response.__enter__.return_value.read.return_value = json.dumps(payload).encode()
    return response


def urllib_error_429():
    import urllib.error
    return urllib.error.HTTPError(tts.API_URL, 429, "quota", {}, io.BytesIO(b"{}"))


if __name__ == "__main__":
    unittest.main()
