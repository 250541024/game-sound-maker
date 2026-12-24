"""Bir kaydın istenen bölümünü keser ve ses düzeyini ayarlar."""

import subprocess

import numpy as np

from loudness import match_loudness
from wav import RATE

FADE_IN = int(0.001 * RATE)  # 1 ms: 'çıt' olmasın ama vuruşun sertliği kaybolmasın
FADE_OUT = int(0.010 * RATE)


def load_any(path, channel=None, rate=RATE):
    """WAV, MP3, OGG, FLAC, M4A... ne olursa olsun mono sayılara çevirir (ffmpeg ile).

    channel: None = kanalların ortalaması, 0 = sadece sol, 1 = sadece sağ.
    rate: None = kaydın kendi hızı.
    """
    mono = ["-ac", "1"] if channel is None else ["-af", f"pan=mono|c0=c{channel}"]
    speed = [] if rate is None else ["-ar", str(rate)]
    result = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), *mono, *speed, "-f", "f32le", "-"],
        capture_output=True)
    if result.returncode != 0:
        raise ValueError(f"{path} açılamadı: {result.stderr.decode(errors='replace').strip()}")
    return np.frombuffer(result.stdout, dtype="<f4").astype(float)


def make_clip(path, target, start=0, end=None, channel=None):
    """start-end saniyeleri arasını keser, (ses, hedef düzeye ulaşıldı mı) döndürür."""
    samples = load_any(path, channel)
    samples = samples[int(start * RATE):None if end is None else int(end * RATE)].copy()
    if len(samples) < FADE_IN + FADE_OUT:
        raise ValueError(f"{path}: {start}-{end} sn arasında yeterli ses yok")
    samples[:FADE_IN] *= np.linspace(0, 1, FADE_IN)
    samples[-FADE_OUT:] *= np.linspace(1, 0, FADE_OUT)
    return match_loudness(samples, target)
