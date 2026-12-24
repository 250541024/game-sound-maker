import base64
import re
import unittest
import wave

import numpy as np

from test_basics import TempFolder, beep

from check import brightness, find_problems
from clip import load_any, make_clip
from loudness import loudness
from page import build_page
from wav import RATE, read_wav, write_wav


class ClipTests(TempFolder):
    def setUp(self):
        super().setUp()
        write_wav(self.path, beep(seconds=1))

    def test_cuts_the_asked_part_cleanly(self):
        clip, reached = make_clip(self.path, -20, 0.2, 0.5)
        self.assertEqual(len(clip), int(0.3 * RATE))
        self.assertEqual(find_problems(clip), [])
        self.assertTrue(reached)
        self.assertAlmostEqual(loudness(clip), -20, places=3)

    def test_same_settings_give_same_sound(self):
        first, second = (make_clip(self.path, -20, 0.2, 0.5)[0] for _ in range(2))
        np.testing.assert_array_equal(first, second)

    def test_says_when_part_is_empty_or_file_is_missing(self):
        with self.assertRaises(ValueError):
            make_clip(self.path, -20, 5, 6)
        with self.assertRaises(ValueError):
            make_clip(self.path.with_name("yok.wav"), -20)

    def test_can_use_only_one_channel(self):
        left = np.full(RATE, 8192, dtype="<i2")
        with wave.open(str(self.path), "wb") as f:
            f.setnchannels(2)
            f.setsampwidth(2)
            f.setframerate(RATE)
            f.writeframes(np.column_stack([left, -left]).tobytes())  # sağ, solun tersi
        self.assertEqual(np.max(np.abs(load_any(self.path))), 0)  # ortalama: birbirini siler
        np.testing.assert_array_equal(load_any(self.path, channel=0), 0.25)
        np.testing.assert_array_equal(load_any(self.path, channel=1), -0.25)


class PageTests(TempFolder):
    def test_page_holds_the_same_audio_and_safe_text(self):
        write_wav(self.path, beep())
        item = {"id": "D1", "name": "<b>Tık</b>", "file": str(self.path), "author": "Ben", "license": "CC0"}
        folder = self.path.parent / "sayfa"
        html = build_page({"title": "Deneme", "groups": [
            {"name": "Düğme", "question": "?", "loudness": -20, "items": [item]}]}, folder)

        audio = base64.b64decode(re.search(r"base64,([^\"]+)", html).group(1))
        self.assertEqual(audio, (folder / "D1.wav").read_bytes())
        self.assertAlmostEqual(loudness(read_wav(folder / "D1.wav")[0]), -20, places=1)
        self.assertNotIn("<b>Tık", html)
        self.assertNotIn("patlama", html)

    def test_page_warns_about_clipped_recording(self):
        write_wav(self.path, np.clip(beep(level=2), -1, 1))
        item = {"id": "D1", "name": "Tık", "file": str(self.path), "author": "Ben", "license": "CC0"}
        html = build_page({"title": "Deneme", "groups": [
            {"name": "Düğme", "question": "?", "loudness": -20, "items": [item]}]}, self.path.parent / "sayfa")
        self.assertIn("asıl kayıtta patlama var", html)


class BrightnessTests(unittest.TestCase):
    def test_brightness_of_a_beep_is_its_pitch(self):
        self.assertAlmostEqual(brightness(beep(1000)), 1000, delta=10)


if __name__ == "__main__":
    unittest.main()
