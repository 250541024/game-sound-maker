import re
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

from check import find_problems
from loudness import loudness, match_loudness, peak_db
from wav import RATE, read_wav, write_wav


def beep(freq=440, seconds=0.5, level=0.5):
    """Yumuşak başlayıp yumuşak biten temiz bir bip. / A clean beep that starts and ends softly."""
    t = np.arange(int(seconds * RATE)) / RATE
    fade = np.minimum(1, np.minimum(t, t[::-1]) / 0.01)
    return level * fade * np.sin(2 * np.pi * freq * t)


def thud(seconds=0.15):
    """Vuruşa benzeyen, hızla sönen gürültü. / Fast fading noise, like a hit."""
    t = np.arange(int(seconds * RATE)) / RATE
    noise = np.random.default_rng(1).uniform(-0.5, 0.5, len(t))
    return noise * np.exp(-t / 0.02) * np.minimum(1, t / 0.001)


class TempFolder(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "ses.wav"


class WavTests(TempFolder):
    def test_write_then_read_gives_same_numbers(self):
        numbers = np.arange(-32768, 32768)  # 16 bitin bütün değerleri / every 16-bit value
        write_wav(self.path, numbers / 32768)
        samples, rate = read_wav(self.path)
        self.assertEqual(rate, RATE)
        np.testing.assert_array_equal(samples * 32768, numbers)

    def test_reads_24_bit_stereo(self):
        with wave.open(str(self.path), "wb") as f:
            f.setnchannels(2)
            f.setsampwidth(3)
            f.setframerate(44100)
            for left, right in [(4194304, 0), (-8388608, -8388608)]:
                f.writeframes(left.to_bytes(3, "little", signed=True))
                f.writeframes(right.to_bytes(3, "little", signed=True))
        samples, rate = read_wav(self.path)
        self.assertEqual(rate, 44100)
        np.testing.assert_array_equal(samples, [0.25, -1.0])

    def test_refuses_too_loud_sound(self):
        with self.assertRaises(ValueError):
            write_wav(self.path, np.array([0, 1.2, 0]))


class LoudnessTests(TempFolder):
    def ffmpeg_loudness(self, samples):
        silence = np.zeros(RATE)
        write_wav(self.path, np.concatenate([silence, samples, silence]))
        report = subprocess.run(
            ["ffmpeg", "-hide_banner", "-nostats", "-i", str(self.path),
             "-af", "ebur128=framelog=info", "-f", "null", "-"],
            capture_output=True, text=True, check=True).stderr
        return max(float(value) for value in re.findall(r"M:\s*(-?[\d.]+)", report))

    def test_agrees_with_ffmpeg(self):
        sounds = {"kalin": beep(60, 1), "orta": beep(1000, 1), "tiz": beep(8000, 1), "vurus": thud()}
        for name, samples in sounds.items():
            with self.subTest(name):
                self.assertAlmostEqual(loudness(samples), self.ffmpeg_loudness(samples), delta=0.2)

    def test_quiet_and_loud_end_up_equal(self):
        for samples in (beep(level=0.02), beep(level=0.9)):
            result, reached = match_loudness(samples, -20)
            self.assertTrue(reached)
            self.assertAlmostEqual(loudness(result), -20, places=3)

    def test_never_passes_the_peak_limit(self):
        result, reached = match_loudness(thud(), 0)
        self.assertFalse(reached)
        self.assertAlmostEqual(peak_db(result), -1, places=6)


class CheckTests(TempFolder):
    def problems_in_file(self, samples):
        write_wav(self.path, samples)
        return " ".join(problem["tr"] for problem in find_problems(read_wav(self.path)[0]))

    def test_clean_sounds_pass(self):
        sounds = [beep(freq, level=level) for freq in (30, 60, 440, 5000) for level in (0.01, 0.3, 1)]
        for i, samples in enumerate(sounds + [thud()]):
            with self.subTest(i):
                self.assertEqual(self.problems_in_file(samples), "")

    def test_finds_clipping_even_if_turned_down_later(self):
        clipped = np.clip(beep(level=2), -1, 1)
        for level in (1, 0.3):
            self.assertIn("patlama", self.problems_in_file(clipped * level))

    def test_finds_cut_end_and_start(self):
        whole = beep()
        middle = len(whole) // 2 + 20
        self.assertEqual(self.problems_in_file(whole[:middle]).count("ani kesilme"), 1)
        self.assertEqual(self.problems_in_file(whole[middle:]).count("ani başlangıç"), 1)

    def test_finds_silence(self):
        self.assertIn("ses yok", self.problems_in_file(np.zeros(100)))


if __name__ == "__main__":
    unittest.main()
