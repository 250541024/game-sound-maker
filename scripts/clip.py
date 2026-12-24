"""Bir sesi hazırlar: istenen bölümü keser, istenirse yankı ekler, düzeyini ayarlar.
Prepares a sound: cuts the asked part, adds reverb if asked, sets the loudness.
"""

import subprocess

import numpy as np

from loudness import match_loudness
from synth import button
from wav import RATE

# 1 ms: 'çıt' olmasın ama vuruşun sertliği kaybolmasın / no click, but the hit stays sharp
FADE_IN = int(0.001 * RATE)
FADE_OUT = int(0.010 * RATE)


def load_any(path, channel=None, rate=RATE):
    """WAV, MP3, OGG, FLAC, M4A... ne olursa olsun mono sayılara çevirir (ffmpeg ile).
    Turns any sound file into mono numbers (with ffmpeg).

    channel: None = kanalların ortalaması / average, 0 = sadece sol / left, 1 = sadece sağ / right.
    rate: None = kaydın kendi hızı / the file's own rate.
    """
    mono = ["-ac", "1"] if channel is None else ["-af", f"pan=mono|c0=c{channel}"]
    speed = [] if rate is None else ["-ar", str(rate)]
    result = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), *mono, *speed, "-f", "f32le", "-"],
        capture_output=True)
    if result.returncode != 0:
        raise ValueError(f"{path} açılamadı / could not be opened: {result.stderr.decode(errors='replace').strip()}")
    return np.frombuffer(result.stdout, dtype="<f4").astype(float)


def add_reverb(samples, seconds, amount):
    """Yankı ekler. seconds: yankının sönme süresi. amount: 0 = yok, 1 = sesin kendisi kadar güçlü.

    Gerçek odada ses duvarlardan binlerce kez sekip söner, tizler kalınlardan önce kaybolur.
    Bunu sönen bir hışırtıyla taklit ediyoruz.

    Adds reverb. seconds: how long it takes to fade. amount: 0 = none, 1 = as strong as the sound.
    In a real room the sound bounces off the walls thousands of times, and high sounds fade
    before low ones. We imitate this with fading noise.
    """
    t = np.arange(int(seconds * RATE)) / RATE
    noise = np.random.default_rng(1).normal(size=len(t))  # 1: hep aynı oda olsun / always the same room
    spectrum = np.fft.rfft(noise)
    low = np.fft.irfft(spectrum * (np.fft.rfftfreq(len(t), 1 / RATE) < 2000), len(t))
    fall = 6.9 / seconds  # süre sonunda ses 60 dB azalır / the sound is 60 dB lower at the end
    room = low * np.exp(-fall * t) + (noise - low) * np.exp(-3 * fall * t)
    room = np.concatenate([np.zeros(int(0.015 * RATE)), room / np.sqrt(np.sum(room**2))])

    size = len(samples) + len(room) - 1
    echo = np.fft.irfft(np.fft.rfft(samples, size) * np.fft.rfft(room, size), size)
    result = amount * echo
    result[:len(samples)] += samples
    return result


def change_speed(samples, speed):
    """Plağı hızlı ya da yavaş çevirmek gibi: 1.02 = %2 daha kısa ve %2 daha ince.
    Like playing a record faster or slower: 1.02 = 2% shorter and 2% higher.
    """
    size = round(len(samples) / speed)
    return np.fft.irfft(np.fft.rfft(samples), size) * size / len(samples)


def combine(parts):
    """Hazır sesleri sırayla birleştirir. at: kaçıncı saniyede başlasın, loudness: kendi düzeyi.
    Joins prepared sounds. at: the second it starts, loudness: its own level.
    """
    clips = [(int(part["at"] * RATE), make_clip(part, part["loudness"])[0]) for part in parts]
    result = np.zeros(max(start + len(clip) for start, clip in clips))
    for start, clip in clips:
        result[start:start + len(clip)] += clip
    return result


def make_clip(item, target):
    """Listedeki bir sesi ayarlarına göre hazırlar, (ses, hedef düzeye ulaşıldı mı) döndürür.
    Prepares one sound of the list, returns (sound, was the target loudness reached).
    """
    if "synth" in item:
        samples = button(**item["synth"])
    elif "parts" in item:
        samples = combine(item["parts"])
    else:
        samples = load_any(item["file"], item.get("channel"))
        end = item.get("end")
        samples = samples[int(item.get("start", 0) * RATE):None if end is None else int(end * RATE)].copy()
    fade_in = int(item["fade_in"] * RATE) if "fade_in" in item else FADE_IN
    fade_out = int(item["fade_out"] * RATE) if "fade_out" in item else FADE_OUT
    if len(samples) < fade_in + fade_out:
        raise ValueError(f"{item.get('file')}: istenen aralıkta yeterli ses yok / not enough sound in this range")
    samples[:fade_in] *= np.linspace(0, 1, fade_in)
    samples[-fade_out:] *= np.linspace(1, 0, fade_out)
    if "speed" in item:
        samples = change_speed(samples, item["speed"])
    if "reverb" in item:
        samples = add_reverb(samples, **item["reverb"])
    return match_loudness(samples, target)


def make_variants(item, target):
    """Sesin bütün hallerini hazırlar, (sesler, hepsi hedef düzeye ulaştı mı) döndürür.

    Her hal, ana ayarın üstüne yazılan küçük değişikliklerdir. quieter: kaç dB daha kısık.

    Prepares all variants, returns (sounds, did all of them reach the target loudness).
    Each variant is a small change on top of the main settings. quieter: how many dB lower.
    """
    results = [make_clip({**item, **change}, target - change.get("quieter", 0))
               for change in item.get("variants", [{}])]
    return [samples for samples, _ in results], all(reached for _, reached in results)
