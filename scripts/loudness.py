"""Ses düzeyini kulağın duyduğuna yakın biçimde ölçme ve eşitleme.

Ölçüm, yayıncılıkta kullanılan ITU-R BS.1770 standardına göredir (birimi LUFS).

Measures and matches loudness, close to how the ear hears it.
It follows the broadcast standard ITU-R BS.1770 (unit: LUFS).
"""

import numpy as np

from wav import RATE

WINDOW = int(0.4 * RATE)  # standardın ölçüm süresi: 0,4 sn / the standard measures 0.4 s at a time
STEP = int(0.01 * RATE)
PEAK_LIMIT_DB = -1.0  # en yüksek nokta sınırın bu kadar altında kalır / highest allowed peak

# Standardın 48 kHz için verdiği iki filtre: kulak tizleri daha güçlü, çok kalın sesleri
# daha zayıf duyar.
# The two filters the standard gives for 48 kHz: the ear hears high sounds louder and very
# low sounds quieter.
FILTERS = [
    ([1.53512485958697, -2.69169618940638, 1.19839281085285],
     [1.0, -1.69065929318241, 0.73248077421585]),
    ([1.0, -2.0, 1.0],
     [1.0, -1.99004745483398, 0.99007225036621]),
]


def peak_db(samples):
    """En yüksek nokta. 0 dB = sınır. / Highest point. 0 dB = the limit."""
    peak = np.max(np.abs(samples), initial=0)
    return 20 * np.log10(peak) if peak > 0 else -np.inf


def loudness(samples):
    """Sesin en yüksek duyulan 0,4 saniyesinin düzeyi (LUFS). Ses 48 kHz olmalı.
    Level of the loudest 0.4 seconds (LUFS). The sound must be 48 kHz.
    """
    # Kısa sesler de ölçülebilsin diye başa ve sona sessizlik ekle.
    # Add silence at both ends so that short sounds can be measured too.
    padded = np.concatenate([np.zeros(WINDOW), samples, np.zeros(WINDOW)])

    size = 2 ** int(np.ceil(np.log2(len(padded) + RATE)))
    spectrum = np.fft.rfft(padded, size)
    z = np.exp(-2j * np.pi * np.fft.rfftfreq(size))
    for b, a in FILTERS:
        spectrum *= (b[0] + b[1] * z + b[2] * z**2) / (a[0] + a[1] * z + a[2] * z**2)
    heard = np.fft.irfft(spectrum, size)[:len(padded)]

    total = np.concatenate([[0], np.cumsum(heard**2)])
    power = np.max(total[WINDOW:][::STEP] - total[:-WINDOW][::STEP]) / WINDOW
    return -0.691 + 10 * np.log10(power) if power > 1e-12 else -np.inf


def match_loudness(samples, target):
    """Sesi hedef düzeye getirir, (yeni ses, hedefe ulaşıldı mı) döndürür.

    Hedef için sınırı aşmak gerekiyorsa aşmaz: sesi sınırda bırakır ve False döndürür.

    Brings the sound to the target level, returns (new sound, was the target reached).
    If the target needs more than the peak limit, it stops at the limit and returns False.
    """
    current = loudness(samples)
    if current == -np.inf:
        raise ValueError("Ses tamamen sessiz, düzeyi ayarlanamaz / The sound is silent, its level cannot be set")

    wanted = target - current
    allowed = PEAK_LIMIT_DB - peak_db(samples)
    gain = min(wanted, allowed)
    return samples * 10 ** (gain / 20), wanted <= allowed
