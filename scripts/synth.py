"""Kodla düğme sesi üretir.

Bir düğmeye basınca iki şey duyulur: parçaların çarpması (çok kısa hışırtı) ve
plastiğin ya da metalin çınlayıp hemen susması (sönen tonlar).
"""

import numpy as np

from wav import RATE


def button(tones, noise, noise_ms, seconds=0.15):
    """tones: [frekans (Hz), güç, sönme süresi (ms)] listesi. noise: hışırtının gücü."""
    t = np.arange(int(seconds * RATE)) / RATE
    hiss = np.random.default_rng(1).uniform(-1, 1, len(t))  # 1: hep aynı hışırtı gelsin
    sound = noise * hiss * np.exp(-t / (noise_ms / 1000))
    for freq, level, decay_ms in tones:
        sound += level * np.sin(2 * np.pi * freq * t) * np.exp(-t / (decay_ms / 1000))
    return sound
