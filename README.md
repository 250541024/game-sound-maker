# GameSoundMaker

Oyun yapanlar için gerçekçi ses efekti hazırlayan bir Claude Code skill'i.
Sonuç, oyuna hemen konabilecek WAV dosyalarıdır (48 kHz, 16 bit, mono).

**Durum:** Yapım aşamasında. Henüz kullanılabilir bir ses yok.

## Kurallar

- Bir sesin iyi olup olmadığına insan kulağı karar verir. Onaylanmayan ses girmez.
- Gerçekçi seslerde ana malzeme CC0 (serbest) kayıtlardır.
- Aynı ayar her zaman aynı sesi verir.

## Sıra

1. Temel: WAV okuma/yazma, ses düzeyi, hata kontrolü, dinleme sayfası
2. Kalite sınavı: düğme ve tahta kapı
3. Altın ve kılıç, her sesten 4 farklı hal
4. Oyun paketi
5. Unity
6. Kalan sesler: adım, vuruş, lazer, patlama, güçlenme, hata
7. SKILL.md ve 3 farklı oyun türüyle deneme
8. İsteğe bağlı: ağızla taklit

## Testler

    python -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt
    .venv\Scripts\python -m unittest discover tests

Testlerden biri ölçümü ffmpeg ile karşılaştırır, bu yüzden ffmpeg gerekir.
