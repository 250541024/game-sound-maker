"""Seste patlama ve ani kesilme arar. Sesi değiştirmez, sadece bulduğunu söyler.

Kullanım: python scripts/check.py ses.wav [ses2.wav ...]
"""

import sys

import numpy as np

from loudness import loudness, peak_db
from wav import RATE, read_wav


def is_clipped(samples):
    """Dalganın tepesi düz kesilmiş mi?

    Tepede en az 3 örnek aynı değerde kalıyor ve hemen yanında ses birden düşüyorsa evet.
    Doğal bir tepe de kısa süre düz görünebilir, ama yanları yumuşak iner.
    """
    for wave in (samples, -samples):
        peak = wave.max()
        if peak <= 0:
            continue
        flat = np.concatenate([[False], wave >= peak - 1e-6, [False]])
        edges = np.flatnonzero(np.diff(flat.astype(int)))
        starts, ends = edges[::2], edges[1::2]  # her düz bölümün başı ve sonu
        drop = max(0.005 * peak, 3 / 32768)
        for start, end in zip(starts, ends):
            sides = wave[max(start - 1, 0):start].tolist() + wave[end:end + 1].tolist()
            if end - start >= 3 and any(peak - side > drop for side in sides):
                return True
    return False


def brightness(samples):
    """Parlaklık (Hz): sesin ağırlık merkezi. Boğuk seste düşük, tiz seste yüksektir."""
    power = np.abs(np.fft.rfft(samples)) ** 2
    return np.sum(power * np.fft.rfftfreq(len(samples), 1 / RATE)) / np.sum(power)


def find_problems(samples):
    """Bulunan sorunların listesini döndürür. Liste boşsa sorun bulunmadı."""
    peak = np.max(np.abs(samples), initial=0)
    if peak == 0:
        return ["ses yok: dosya tamamen sessiz"]

    problems = []
    if is_clipped(samples):
        problems.append("patlama: dalganın tepesi düz kesilmiş")
    if abs(samples[0]) > 0.01 * peak:
        problems.append("ani başlangıç: ses sıfırdan başlamıyor, başta 'çıt' duyulabilir")
    if np.max(np.abs(samples[-3:])) > 0.01 * peak:
        problems.append("ani kesilme: ses sıfıra inmeden bitiyor, sonda 'çıt' duyulabilir")
    return problems


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Türkçe harfler her bilgisayarda doğru çıksın
    for path in sys.argv[1:]:
        samples, rate = read_wav(path)
        level = f"{loudness(samples):.1f} LUFS" if rate == RATE else f"ölçülmedi ({rate} Hz)"
        print(f"{path}: {len(samples) / rate:.2f} sn | düzey {level} | tepe {peak_db(samples):.1f} dB")
        for problem in find_problems(samples) or ["sorun bulunmadı"]:
            print(f"  - {problem}")
