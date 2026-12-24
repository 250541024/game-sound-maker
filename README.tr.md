# GameSoundMaker

[English](README.md) | **Türkçe**

Oyun yapanlar için gerçekçi ses efekti hazırlayan bir Claude Code skill'i.
Sonuç, oyuna hemen konabilecek WAV dosyalarıdır (48 kHz, 16 bit, mono).

**Durum:** Yapım aşamasında. Onaylanan 38 ses var, skill henüz hazır değil.

## Kurallar

- Bir sesin iyi olup olmadığına insan kulağı karar verir. Onaylanmayan ses girmez.
- Gerçekçi seslerde ana malzeme CC0 (serbest) kayıtlardır.
- Aynı ayar her zaman aynı sesi verir.
- Bütün yazılar Türkçe ve İngilizce olur.

## Setler

- **Gerçekçi:** zindan, korku, macera ve simülasyon oyunları
- **Stilize:** bloklu, sevimli oyunlar. Sesler daha kısa, sade ve yumuşak

Bir oyunda iki setin sesleri karıştırılmaz.

## Sıra

1. Temel: WAV okuma/yazma, ses düzeyi, hata kontrolü, dinleme sayfası (bitti)
2. Kalite sınavı: düğme ve tahta kapı (bitti)
3. Dükkân ve kıraathane: çay, tavla, bozuk para, kasa, kapı zili. Her sesten 4 farklı hal
4. Oyun paketi
5. Unity
6. Kalan sesler: altın ve kılıç, adım, vuruş, lazer, patlama, güçlenme, hata, motor gibi kesintisiz dönen sesler
7. Stilize set
8. SKILL.md ve 3 farklı oyunla deneme: zindan, bloklu, simülasyon
9. İsteğe bağlı: ağızla taklit

Kararlar ve nedenleri [KARARLAR.md](KARARLAR.md) dosyasında.
Kayıtları yapanlar ve lisansları [KAYNAKLAR.md](KAYNAKLAR.md) dosyasında.

## Klasörler

- `listeler`: ses listeleri. Hangi kaydın hangi bölümünün nasıl kullanıldığını söyler
- `scripts`: sesleri ve dinleme sayfasını hazırlayan programlar
- `yerel`: indirilen kayıtlar ve dinleme sayfaları. Bilgisayarında kalır, repoda yoktur

Dosya adları Türkçe: `parca3-tur2`, 3. parçanın 2. turu demek.

## Testler

    python -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt
    .venv\Scripts\python -m unittest discover tests

Testlerden biri ölçümü ffmpeg ile karşılaştırır, bu yüzden ffmpeg gerekir.
