import base64
import json
import re
import unittest
import wave
from pathlib import Path

import numpy as np

from test_basics import TempFolder, beep

from check import brightness, find_problems
from clip import add_reverb, load_any, make_clip, make_variants
from loudness import loudness
from page import build_page
from wav import RATE, read_wav, write_wav


BUTTON = {"tones": [[400, 1, 15]], "noise": 0.3, "noise_ms": 2}


class ClipTests(TempFolder):
    def setUp(self):
        super().setUp()
        write_wav(self.path, beep(seconds=1))

    def part(self, start, end):
        return {"id": "D1", "file": str(self.path), "start": start, "end": end}

    def test_cuts_the_asked_part_cleanly(self):
        clip, reached = make_clip(self.part(0.2, 0.5), -20)
        self.assertEqual(len(clip), int(0.3 * RATE))
        self.assertEqual(find_problems(clip), [])
        self.assertTrue(reached)
        self.assertAlmostEqual(loudness(clip), -20, places=3)

    def test_same_settings_give_same_sound(self):
        reverb = {"seconds": 0.5, "amount": 0.5}
        for item in ({**self.part(0.2, 0.5), "reverb": reverb}, {"id": "S1", "synth": BUTTON}):
            first, second = (make_clip(item, -20)[0] for _ in range(2))
            np.testing.assert_array_equal(first, second)
            self.assertEqual(find_problems(first), [])

    def test_reverb_continues_after_the_sound_and_fades(self):
        dry = make_clip(self.part(0.2, 0.5), -20)[0]
        wet = add_reverb(dry, 1, 0.5)
        tail = wet[len(dry):]
        early, late = (np.sqrt(np.mean(part**2)) for part in (tail[:4800], tail[-4800:]))
        self.assertGreater(early, 0)
        self.assertLess(late, early / 100)
        np.testing.assert_allclose(add_reverb(dry, 1, 0)[:len(dry)], dry, atol=1e-12)

    def test_long_fade_out_gets_quiet_slowly(self):
        clip = make_clip({**self.part(0.1, 0.9), "fade_out": 0.4}, -20)[0]
        full, half = (np.max(np.abs(clip[int(t * RATE):int((t + 0.01) * RATE)])) for t in (0.3, 0.6))
        self.assertAlmostEqual(half / full, 0.5, delta=0.03)

    def test_long_fade_in_starts_slowly(self):
        clip = make_clip({**self.part(0.1, 0.9), "fade_in": 0.4}, -20)[0]
        half, full = (np.max(np.abs(clip[int(t * RATE):int((t + 0.01) * RATE)])) for t in (0.2, 0.5))
        self.assertAlmostEqual(half / full, 0.5, delta=0.03)

    def test_speed_changes_length_and_pitch_together(self):
        normal, fast = (make_clip({**self.part(0.2, 0.7), "speed": s}, -20)[0] for s in (1, 1.05))
        self.assertAlmostEqual(len(normal) / len(fast), 1.05, places=3)
        self.assertAlmostEqual(brightness(fast) / brightness(normal), 1.05, places=2)
        self.assertEqual(find_problems(fast), [])

    def test_variants_change_only_what_is_asked(self):
        item = {**self.part(0.2, 0.5), "variants": [{}, {"speed": 0.94, "quieter": 1}]}
        (first, second), reached = make_variants(item, -20)
        self.assertTrue(reached)
        np.testing.assert_array_equal(first, make_clip(self.part(0.2, 0.5), -20)[0])
        self.assertAlmostEqual(len(second) / len(first), 1 / 0.94, places=3)
        self.assertAlmostEqual(loudness(first) - loudness(second), 1, places=1)

    def test_parts_play_one_after_another(self):
        part = {**self.part(0.2, 0.4), "loudness": -20}
        clip = make_clip({"id": "L1", "parts": [{**part, "at": 0}, {**part, "at": 0.5}]}, -20)[0]
        self.assertEqual(len(clip), int(0.5 * RATE) + int(0.2 * RATE))
        self.assertEqual(np.max(np.abs(clip[int(0.21 * RATE):int(0.49 * RATE)])), 0)
        self.assertGreater(np.max(np.abs(clip[int(0.55 * RATE):])), 0)

    def test_says_when_part_is_empty_or_file_is_missing(self):
        with self.assertRaises(ValueError):
            make_clip(self.part(5, 6), -20)
        with self.assertRaises(ValueError):
            make_clip({"id": "D1", "file": "yok.wav"}, -20)

    def test_can_use_only_one_channel(self):
        left = np.full(RATE, 8192, dtype="<i2")
        with wave.open(str(self.path), "wb") as f:
            f.setnchannels(2)
            f.setsampwidth(2)
            f.setframerate(RATE)
            f.writeframes(np.column_stack([left, -left]).tobytes())  # sağ, solun tersi / right is the opposite of left
        self.assertEqual(np.max(np.abs(load_any(self.path))), 0)  # ortalama: birbirini siler / they cancel out
        np.testing.assert_array_equal(load_any(self.path, channel=0), 0.25)
        np.testing.assert_array_equal(load_any(self.path, channel=1), -0.25)


def same(text):
    return {"tr": text, "en": text}


class PageTests(TempFolder):
    def build(self, name):
        item = {"id": "D1", "name": name, "file": str(self.path), "author": "Ben", "license": "CC0"}
        return build_page({"title": same("Deneme"), "groups": [
            {"name": same("Düğme"), "question": same("?"), "loudness": -20, "items": [item]}]},
            self.path.parent / "sayfa")

    def test_page_holds_the_same_audio_and_safe_text(self):
        write_wav(self.path, beep())
        folder = self.path.parent / "sayfa"
        html = self.build(same("<b>Tık</b>"))

        audio = base64.b64decode(re.search(r"base64,([^\"]+)", html).group(1))
        self.assertEqual(audio, (folder / "D1.wav").read_bytes())
        self.assertAlmostEqual(loudness(read_wav(folder / "D1.wav")[0]), -20, places=1)
        self.assertNotIn("<b>Tık", html)
        self.assertNotIn("patlama", html)

    def test_page_warns_about_clipped_recording(self):
        write_wav(self.path, np.clip(beep(level=2), -1, 1))
        html = self.build(same("Tık"))
        self.assertIn("asıl kayıtta patlama var", html)
        self.assertIn("the original recording is clipped", html)

    def test_page_has_both_languages(self):
        write_wav(self.path, beep())
        html = self.build({"tr": "Tık", "en": "Click"})
        self.assertIn('<span lang="tr">Tık</span><span lang="en">Click</span>', html)

    def test_every_list_has_both_languages(self):
        for path in (Path(__file__).parent.parent / "listeler").glob("*.json"):
            sound_list = json.loads(path.read_text(encoding="utf-8"))
            texts = [sound_list["title"]]
            for group in sound_list["groups"]:
                texts += [group["name"], group["question"]] + [item["name"] for item in group["items"]]
            for text in texts:
                with self.subTest(path.name, text=text):
                    self.assertTrue(text["tr"] and text["en"])


class BrightnessTests(unittest.TestCase):
    def test_brightness_of_a_beep_is_its_pitch(self):
        self.assertAlmostEqual(brightness(beep(1000)), 1000, delta=10)


if __name__ == "__main__":
    unittest.main()
