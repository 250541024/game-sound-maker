"""Kodla düğme sesi üretir. / Makes a button sound with code.

Bir düğmeye basınca iki şey duyulur: parçaların çarpması (çok kısa hışırtı) ve
plastiğin ya da metalin çınlayıp hemen susması (sönen tonlar).

Pressing a button makes two sounds: the parts hitting each other (a very short hiss) and
the plastic or metal ringing for a moment (fading tones).
"""

import numpy as np

from wav import RATE


def button(tones, noise, noise_ms, seconds=0.15):
    """tones: [frekans (Hz), güç, sönme süresi (ms)] listesi. noise: hışırtının gücü.
    tones: list of [frequency (Hz), level, fade time (ms)]. noise: level of the hiss.
    """
    t = np.arange(int(seconds * RATE)) / RATE
    hiss = np.random.default_rng(1).uniform(-1, 1, len(t))  # 1: hep aynı hışırtı / always the same hiss
    sound = noise * hiss * np.exp(-t / (noise_ms / 1000))
    for freq, level, decay_ms in tones:
        sound += level * np.sin(2 * np.pi * freq * t) * np.exp(-t / (decay_ms / 1000))
    return sound
