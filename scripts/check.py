"""Seste patlama ve ani kesilme arar. Sesi değiştirmez, sadece bulduğunu söyler.
Looks for clipping and sudden cuts. Does not change the sound, only reports.

Kullanım / Usage: python scripts/check.py ses.wav [ses2.wav ...]
"""

import sys

import numpy as np

from loudness import loudness, peak_db
from wav import RATE, read_wav


def is_clipped(samples):
    """Dalganın tepesi düz kesilmiş mi? / Is the top of the wave cut flat?

    Tepede en az 3 örnek aynı değerde kalıyor ve hemen yanında ses birden düşüyorsa evet.
    Doğal bir tepe de kısa süre düz görünebilir, ama yanları yumuşak iner.

    Yes if at least 3 samples stay at the peak and the sound drops suddenly next to them.
    A natural peak can also look flat for a moment, but its sides go down smoothly.
    """
    for wave in (samples, -samples):
        peak = wave.max()
        if peak <= 0:
            continue
        flat = np.concatenate([[False], wave >= peak - 1e-6, [False]])
        edges = np.flatnonzero(np.diff(flat.astype(int)))
        starts, ends = edges[::2], edges[1::2]  # her düz bölümün başı ve sonu / start and end of each flat part
        drop = max(0.005 * peak, 3 / 32768)
        for start, end in zip(starts, ends):
            sides = wave[max(start - 1, 0):start].tolist() + wave[end:end + 1].tolist()
            if end - start >= 3 and any(peak - side > drop for side in sides):
                return True
    return False


def brightness(samples):
    """Parlaklık (Hz): sesin ağırlık merkezi. Boğuk seste düşük, tiz seste yüksektir.
    Brightness (Hz): the balance point of the spectrum. Low when muffled, high when shrill.
    """
    power = np.abs(np.fft.rfft(samples)) ** 2
    return np.sum(power * np.fft.rfftfreq(len(samples), 1 / RATE)) / np.sum(power)


def find_problems(samples):
    """Bulunan sorunları iki dilde döndürür. Liste boşsa sorun bulunmadı.
    Returns the problems in two languages. An empty list means no problem was found.
    """
    peak = np.max(np.abs(samples), initial=0)
    if peak == 0:
        return [{"tr": "ses yok: dosya tamamen sessiz", "en": "no sound: the file is silent"}]

    problems = []
    if is_clipped(samples):
        problems.append({"tr": "patlama: dalganın tepesi düz kesilmiş",
                         "en": "clipping: the top of the wave is cut flat"})
    if abs(samples[0]) > 0.01 * peak:
        problems.append({"tr": "ani başlangıç: ses sıfırdan başlamıyor, başta 'çıt' duyulabilir",
                         "en": "sudden start: the sound does not start from zero, it may click"})
    if np.max(np.abs(samples[-3:])) > 0.01 * peak:
        problems.append({"tr": "ani kesilme: ses sıfıra inmeden bitiyor, sonda 'çıt' duyulabilir",
                         "en": "sudden end: the sound stops before reaching zero, it may click"})
    return problems


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Türkçe harfler doğru çıksın / print Turkish letters correctly
    for path in sys.argv[1:]:
        samples, rate = read_wav(path)
        level = f"{loudness(samples):.1f} LUFS" if rate == RATE else f"ölçülmedi / not measured ({rate} Hz)"
        print(f"{path}: {len(samples) / rate:.2f} s | {level} | tepe / peak {peak_db(samples):.1f} dB")
        for problem in find_problems(samples) or [{"tr": "sorun bulunmadı", "en": "no problem found"}]:
            print(f"  - {problem['tr']} / {problem['en']}")
