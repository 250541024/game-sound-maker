"""WAV dosyası okuma ve yazma. / Reading and writing WAV files.

Program içinde ses, -1 ile 1 arasında sayılardan oluşan bir listedir.
Inside the program a sound is a list of numbers between -1 and 1.
"""

import wave

import numpy as np

RATE = 48000  # saniyedeki örnek (sayı) adedi / samples per second


def read_wav(path):
    """Dosyayı okur, (örnekler, saniyedeki örnek adedi) döndürür. / Returns (samples, sample rate)."""
    with wave.open(str(path), "rb") as f:
        rate, channels, width = f.getframerate(), f.getnchannels(), f.getsampwidth()
        raw = np.frombuffer(f.readframes(f.getnframes()), dtype=np.uint8)

    if width not in (2, 3, 4):
        raise ValueError(f"{path}: {width * 8} bit desteklenmiyor, 16, 24 veya 32 olmalı / "
                         "not supported, must be 16, 24 or 32")

    # Her örneği 32 bitlik kutunun üst tarafına koy: 16, 24 ve 32 bit aynı yoldan okunur.
    # Put each sample at the top of a 32-bit box, so 16, 24 and 32 bit are read the same way.
    boxes = np.zeros((len(raw) // width, 4), dtype=np.uint8)
    boxes[:, 4 - width:] = raw.reshape(-1, width)
    samples = boxes.view("<i4").reshape(-1, channels) / 2**31

    return samples.mean(axis=1), rate  # stereo: iki kanalın ortalaması / average of both channels


def write_wav(path, samples):
    """Örnekleri 48 kHz, 16 bit, mono WAV olarak yazar. / Writes a 48 kHz, 16-bit, mono WAV."""
    if np.max(np.abs(samples), initial=0) > 1:
        raise ValueError(f"{path}: ses sınırı aşıyor, önce düzeyini düşür / "
                         "too loud, it would clip, lower the level first")

    numbers = np.clip(np.round(samples * 32768), -32768, 32767).astype("<i2")
    with wave.open(str(path), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes(numbers.tobytes())
