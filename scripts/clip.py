"""Bir sesi hazırlar: istenen bölümü keser, istenirse yankı ekler, düzeyini ayarlar."""

import subprocess

import numpy as np

from loudness import match_loudness
from synth import button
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


def add_reverb(samples, seconds, amount):
    """Yankı ekler. seconds: yankının sönme süresi. amount: 0 = yok, 1 = sesin kendisi kadar güçlü.

    Gerçek odada ses duvarlardan binlerce kez sekip söner, tizler kalınlardan önce kaybolur.
    Bunu sönen bir hışırtıyla taklit ediyoruz.
    """
    t = np.arange(int(seconds * RATE)) / RATE
    noise = np.random.default_rng(1).normal(size=len(t))  # 1: hep aynı oda olsun
    spectrum = np.fft.rfft(noise)
    low = np.fft.irfft(spectrum * (np.fft.rfftfreq(len(t), 1 / RATE) < 2000), len(t))
    fall = 6.9 / seconds  # bu hızla ses, süre sonunda 60 dB azalmış olur
    room = low * np.exp(-fall * t) + (noise - low) * np.exp(-3 * fall * t)
    room = np.concatenate([np.zeros(int(0.015 * RATE)), room / np.sqrt(np.sum(room**2))])

    size = len(samples) + len(room) - 1
    echo = np.fft.irfft(np.fft.rfft(samples, size) * np.fft.rfft(room, size), size)
    result = amount * echo
    result[:len(samples)] += samples
    return result


def make_clip(item, target):
    """Listedeki bir sesi ayarlarına göre hazırlar, (ses, hedef düzeye ulaşıldı mı) döndürür."""
    if "synth" in item:
        samples = button(**item["synth"])
    else:
        samples = load_any(item["file"], item.get("channel"))
        end = item.get("end")
        samples = samples[int(item.get("start", 0) * RATE):None if end is None else int(end * RATE)].copy()
    if len(samples) < FADE_IN + FADE_OUT:
        raise ValueError(f"{item['id']}: istenen aralıkta yeterli ses yok")
    samples[:FADE_IN] *= np.linspace(0, 1, FADE_IN)
    samples[-FADE_OUT:] *= np.linspace(1, 0, FADE_OUT)
    if "reverb" in item:
        samples = add_reverb(samples, **item["reverb"])
    return match_loudness(samples, target)
