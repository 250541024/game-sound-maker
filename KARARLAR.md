# Ses kararları

[English](DECISIONS.md) | **Türkçe**

Kulakla verilen kararlar. "Karar yok" olan ses de skill'e girmez.
Kaynak, yapan ve linkler ilgili liste dosyasında.

## Kural: ses beğenilmezse

"Tam beğenemedim" ya da "kararsızım" sesin temelinde sorun var demektir. Efektle süslenmez,
başka kayıtla değiştirilir. Yankı sadece istenirse eklenir.

## Kural: kapı sesleri

- İki farklı kapının kaydı birleştirilmez, aynı kapıdan gelmediği anlaşılıyor.
- Kolun basışı ve bırakışı aynı hareketten alınır. Aynı kapının iki denemesi bile uyumsuz duyuluyor.
- Açılma sesi tok bir "pat" ile başlamaz ve bitmez, yoksa kapanma gibi duyuluyor.
- Önce kol ya da kilit, sonra menteşe duyulur. Hepsi tek seferde kaydedilmiş olmalı.
- Kapı çeşitleri ayrı seslerdir: çekme kolu (dükkân, kilit ve kol sesi yok, itme ve zil var), kol (oda),
  topuz (eski ev), anahtar (kilitli kapı). Kaynakta kolun çeşidi yazmıyorsa ad uydurulmaz.
- Kaynakta başka şey yazsa da oyuncuya ne gibi geliyorsa öyle adlandırılır.

## Kaynaklar

- **Kullanılıyor:** Freesound, OpenGameArt, Kenney. Sadece CC0 olanlar.
- Bir ses onaylanınca lisansı sayfasında kontrol edilir ve [KAYNAKLAR.md](KAYNAKLAR.md) dosyasına eklenir.
- **BigSoundBank:** CC0. Yapay zeka araçlarının ses indirmesini istemiyor ([kural](https://bigsoundbank.com/ai.txt)).
  Sesler sayfasından seçilir, kullanıcı ücretsiz hesapla favorilerini tek zip olarak indirir.

## Onaylanan sesler

| Tür | Sesler | Kazanan yöntem |
|---|---|---|
| Düğme | D1, D2, D4, D5, D7 | Gerçek kayıt. Kodla üretim denendi, "çok alakasız" bulundu |
| Çelik kapı, kapanma | X48a | Gerçek kayıt |
| Tahta kapı, kapanma | K5a, K6, K11, K13 | Gerçek kayıt. Yankı gerekiyorsa hafif: 1,5 sn, güç 0,35 |
| Kapalı kapıyı açma | A5 | Tek seferde kaydedilmiş gerçek kapı: kol, kilit, açılma |
| Kapı kolu (aşağı bastırılan) | N5 (kol ve açılma), N7 (sadece kol) | Gerçek kayıt. Basış ve bırakış aynı hareketten |
| Topuz çevirme | T10, T11 | Gerçek kayıt |
| Anahtar çevirme | S4 | Gerçek kayıt |
| Anahtarı masaya bırakma | X38a | Gerçek kayıt |
| Kilit açma | Y1 | Gerçek kayıt |
| Kilitli kapının kolunu zorlama | Y3 | Gerçek kayıt |
| Aralık duran kapıyı açma | A2 | Gerçek kayıt. Kapalı kapı için uygun değil |
| Bardağı tabağa veya masaya koyma | B1, B2, B7a, B7c | Gerçek kayıt |
| Tavlada zar | Z4 | Gerçek kayıt. Aynı pakette 29 atış var, haller oradan yapılabilir |
| Bozuk para | P1, P2, P3 | Gerçek kayıt |
| Kasa | R1, R2, R3 | Gerçek kayıt (R3 başka eşyalarla yapılmış) |
| Dükkân kapısı zili | L1, L2a | Gerçek kayıt |
| Dükkân kapısı ve zil | L11a (çekme kollu, uzun gıcırtı + L1), L4 (A3 + L1), L9 (A5 + L1) | İki kayıt arka arkaya. A3 tek başına beğenilmedi, zille birlikte beğenildi |
| Çay karıştırma | C2, C2a, C2b (cam çay bardağı), C6 (seramik kupa, yavaş), C9, C10, C11, C13 (hızlı) | Gerçek kayıt |

## 4 farklı hal: onaylanan yöntem

- Kayıtta gerçek tekrar varsa o kullanılır: H1 (D1), H2 (Z4), H3 (P3), H4 (L1).
- Tek kayıt varsa hız farkı: H5 ve H7 en çok %2, H6 ve H8 en çok %6. Dördü de beğenildi.
- Seçim: vuruşlarda %6 (daha çok çeşit), notası belli olan zil ve kasada %2.

## 2. parça, 1. tur ([liste](listeler/parca2-tur1.json))

| Ses | Karar | Neden |
|---|---|---|
| D1 Işık anahtarı | beğenildi | |
| D2 Sigorta anahtarı | beğenildi | |
| D3 Tahta parçadan menü tıkı | beğenilmedi | |
| D4 Basmalı anahtar | beğenildi | Asıl kayıtta küçük patlama var (10 örnek), kulakla yine de beğenildi |
| D5 Kenney anahtar 16 | beğenildi | |
| D6 Kısa tık | karar yok | Ne sesi olduğu anlaşılmadı |
| D7 Tok, boğuk tık | beğenildi | |
| D8 Parlak tık | karar yok | Ne sesi olduğu anlaşılmadı |
| K1 Eski tahta kapı | beğenilmedi | |
| K2 Gıcırdayıp çarpan kapı | beğenilmedi | Gıcırtı fena değil, çarpma kötü |
| K3 Sertçe çarpılan kapı | karar yok | "Biraz daha değiştirilebilir". Asıl kayıtta patlama var, işlenmeyecek |
| K4 Kısa ve tok kapı | karar yok | Fena değil |
| K5 Yankılı kilise kapısı | beğenildi | Biraz daha yankılı olabilir |
| K6 Ev kapısı | beğenildi | |
| A1 Eski kapı, uzun gıcırtı | beğenilmedi | |
| A2 Kuru, tırtıklı gıcırtı | beğenildi | |
| A3 Kenney kapı açılma | beğenildi | |
| A4 Ev kapısı açılma | beğenilmedi | |

## 2. parça, 2. tur ([liste](listeler/parca2-tur2.json))

| Ses | Karar | Neden |
|---|---|---|
| S1 Tok düğme, kodla | beğenilmedi | Çok alakasız. Uzunluğu ve parlaklığı hedefe yakındı, yetmedi |
| S2 Parlak düğme, kodla | beğenilmedi | Çok alakasız |
| K5 Kilise kapısı, önceki hali | karar yok | Yerine K5a seçildi |
| K5a Biraz daha yankılı | beğenildi | |
| K5b Çok daha yankılı | karar yok | Yerine K5a seçildi |
| K7 Gıcırtısız, hafif kapanış | beğenilmedi | Tam beğenilmedi |
| K8 Gıcırtılı, hafif kapanış | beğenildi | |
| K9 Tahta çarpma 1 | beğenilmedi | |
| K10 Tahta çarpma 2 | beğenilmedi | Tam beğenilmedi |
| K11 Kapı kapanması | beğenilmedi | Tam beğenilmedi |

## 3. parça, 1. tur ([liste](listeler/parca3-tur1.json))

| Ses | Karar | Neden |
|---|---|---|
| C1 Çay bardağı ve metal kaşık | karar yok | Fena değil, geliştirilebilir |
| C2 Sonunda kaşık bırakılıyor | karar yok | Sondaki kaşık bırakma güzel, geri kalanı geliştirilebilir |
| C3 Cam bardak, yavaş | karar yok | Alakasız, ineklere takılan çana benziyor |
| B1 Fincan ve tabak | beğenildi | |
| B2 Küçük fincan | beğenildi | |
| B3 Kısa ve tiz tıkırtı | karar yok | Kararsız |
| Z1, Z2 Gerçek tavla | karar yok | Zardan çok bilye sesine benziyor |
| Z3 Tahta zar | karar yok | Geliştirilmeli |
| Z4 İki zar yuvarlanıyor | beğenildi | |
| P1 Bozukları bırakma | beğenildi | "Çok iyi bu" |
| P2, P3 Düşen paralar | beğenildi | |
| R1, R2, R3 Kasa | beğenildi | |
| L1 Kısa zil | beğenildi | |
| L2 Uzun zil | karar yok | Değiştirilmeli |
| L3 Kapı ve zil | karar yok | Kapı açılma sesi zayıf |

## 3. parça, 2. tur ([liste](listeler/parca3-tur2.json))

| Ses | Karar | Neden |
|---|---|---|
| T1 Tahtaya tek zar | karar yok | Fena değil, geliştirilebilir |
| T2 Tahta masada zar | beğenilmedi | Düşme sesi paraya benziyor |
| T3 Karton üstünde zar | beğenilmedi | Tam beğenilmedi |
| C2, C2a, C2b Çay ve kaşık | beğenildi | |
| C4 Karıştır, iki kez tıklat | karar yok | Ne olduğu anlaşılmadı |
| C5 Sakin karıştırma | beğenildi | |
| B3, B3a Kısa tıkırtı | karar yok | Yankı istenmemişti. Sesin kendisi değişmeli |
| L2a Kısaltılmış zil | beğenildi | |
| L4, L5 Kapı ve zil | beğenildi | |

## 3. parça, 3. tur ([liste](listeler/parca3-tur3.json))

| Ses | Karar | Neden |
|---|---|---|
| B4 Fincan tabağa konuyor | beğenilmedi | |
| B5 Aynı fincan, başka koyuş | karar yok | Fena değil |
| B6 Tabak masaya konuyor | beğenilmedi | Çok alakasız |
| B7 Cam bardak masaya konuyor | beğenildi | Küçük bir oynama istendi, 4. turda karşılaştırılacak |
| H1-H8 4 hal denemeleri | beğenildi | |

## 3. parça, 4. tur ([liste](listeler/parca3-tur4.json))

| Ses | Karar | Neden |
|---|---|---|
| B7a Cam bardak, daha ince | beğenildi | |
| B7c Cam bardak, başka koyuş | beğenildi | |
| B7, B7b | karar yok | |
| D2, D4, D5, K5a, B1, B2, C2a, P1, P2 halleri | beğenildi | En çok %6 fark |
| R1, R2, R3, L2a, L4 halleri | beğenildi | En çok %2 fark |
| A2 halleri | beğenildi | Aralık duran kapı için iyi. Kapalı kapıyı açma sesi de istendi |
| A3 halleri | beğenilmedi | Daha çok kapanmaya benziyor |
| K8 halleri | karar yok | Kapanış daha iyi olmalı |
| C5 halleri | karar yok | Karıştırma daha belirgin olmalı |
| L5 halleri | karar yok | A2 gibi, kapalı kapı açılıyor gibi değil |

## 3. parça, 5. tur ([liste](listeler/parca3-tur5.json))

| Ses | Karar | Neden |
|---|---|---|
| O1 Metal kol ve gıcırtı | karar yok | Sesler aynı kapıdan gelmiyor gibi |
| O2 Kapı ayrılıyor ve gıcırtı | karar yok | Kapatma sesine benziyor |
| O3 Sıradan kapı | karar yok | Kapanma olarak iyi, açılma olarak kötü |
| O4 Ağır tahta kapı | karar yok | Tam beğenilmedi |
| L6, L7 Kapı, gıcırtı, zil | karar yok | O1 ve O2 ile aynı sorun |
| K8, K9 | karar yok | Pat diye kapanıyor |
| K10 Hafif gıcırtı, sert kapanış | karar yok | Kapanması fena değil |
| K11 İnce gıcırtı, sonra kapanış | beğenildi | |
| K12 Kısa gıcırtı, tok kapanış | karar yok | Ne sesi olduğu anlaşılmıyor |
| C5a Sakin karıştırma | beğenildi | |
| C6 Seramik kupa | beğenildi | Yavaş karıştırma olarak iyi |
| C7 Hızlı karıştırma | karar yok | Geliştirilmeli |
| B7x4 Cam bardak halleri | beğenildi | |

## 3. parça, 6. tur ([liste](listeler/parca3-tur6.json))

| Ses | Karar | Neden |
|---|---|---|
| A4 Kol ve yavaş açılma | karar yok | Kapının açılması duyulmuyor, kol sesi fena değil |
| A5 Kol, kilit, açılma | beğenildi | |
| A6 Ağır tahta kapı | karar yok | Sondaki ses kapanma gibi duyuluyor |
| A7 Tiz gıcırtı | karar yok | Tam anlaşılmadı |
| A8 Uzun menteşe gıcırtısı | karar yok | Başı ve sonu iyi, ortası kötü |
| L8 Zil ve gıcırtı | karar yok | Yankılı ortam için fena değil, yankısızı da istendi |
| K11x4 | beğenildi | |
| K13 Oda kapısı | beğenildi | |
| K14 Kol ve kapanma | karar yok | Kapanma iyi, kol sesi geliştirilmeli |
| C5ax4 | karar yok | Cam gibi duyuluyor, kaynakta "fincan" (cup) yazıyor. Değişecek |
| C6x4 | beğenildi | |
| C7a En hızlı yeri | karar yok | Sonu anlaşılmıyor |
| C8 Düzenli karıştırma | karar yok | Hızlı değil, yavaş |

## 3. parça, 7. tur ([liste](listeler/parca3-tur7.json))

| Ses | Karar | Neden |
|---|---|---|
| A5x4 | karar yok | Not yazılmadı |
| A4a, A4b | karar yok | Kol değil anahtar sesi. Kaynağın başlığı da öyle diyor. Anahtar olarak fena değil |
| A8a, A8b Menteşe gıcırtısı | karar yok | Gıcırtı beğenilmedi, 3 denemeden sonra bırakıldı |
| L9 Kapı ve L1 zili | beğenildi | Açılma biraz geliştirilebilir |
| L10 Kapı ve küçük zil | karar yok | Fena değil |
| K13x4 | beğenildi | |
| K14a, K14b | karar yok | Kol sesi saçma, açılma mı kapanma mı anlaşılmıyor. Bırakıldı |
| C9, C10, C11 Hızlı karıştırma | beğenildi | |
| C12 Sakin karıştırma | karar yok | Tam beğenilmedi, C2 ve C6 yeterli |

## 3. parça, 8. tur ([liste](listeler/parca3-tur8.json))

| Ses | Karar | Neden |
|---|---|---|
| A5x4, A5x4b | karar yok | Hangi kol kastedildiği anlaşılmadı |
| S1x4 Anahtar dönüyor | karar yok | Tam beğenilmedi, başka kayıtla değişecek |
| S2x4 Anahtar ve açılma | karar yok | Anahtar kısmı fena değil, kapının açılması duyulmuyor |
| L9, L9b | karar yok | |
| L9a | karar yok | Kol belli oluyor, kapının açılması duyulmuyor |
| C9x4 Kupa | karar yok | Biraz daha geliştirilebilir |
| C10x4, C11x4 | karar yok | Kaynakta kahve kupası ve kahve fincanı yazıyor, cam bardak gibi duyuluyor |

## 3. parça, 9. tur ([liste](listeler/parca3-tur9.json))

| Ses | Karar | Neden |
|---|---|---|
| M1, M2, M3 Zilli dükkân kapısı | karar yok | Zil sesi beğenilmedi (L1 zili beğenilmişti) |
| M4 Camlı kapı | karar yok | Yüksek güvenlikli bir yere giriyormuş hissi veriyor |
| N1 Kol | karar yok | Yeterince gerçekçi değil |
| N2 Hafif oda kapısı | beğenilmedi | |
| T4 Metal topuz | karar yok | Fena değil |
| T5, T6 Topuz | karar yok | Çok beğenilmedi |
| E1 Eski kapı | karar yok | Açılma sesi beğenilmedi |
| E2 Eski kapı, belirgin gıcırtı | karar yok | |
| S3, S5 Anahtar ve kapı | karar yok | Kapının açıldığı anlaşılmıyor |
| S4 Anahtar bir kez dönüyor | beğenildi | |
| C9b Kupa | karar yok | Fazla tok |
| C13 Kahve fincanı | beğenildi | |

## 3. parça, 10. tur ([liste](listeler/parca3-tur10.json))

| Ses | Karar | Neden |
|---|---|---|
| L5x4 A2 gıcırtısı ve L1 zili | karar yok | Not yazılmadı |
| L11, N6 Uzun gıcırtı | karar yok | Gıcırtının sonu saçmalıyor |
| N3 Kol iniyor, kalkıyor | karar yok | Yeterince gerçekçi değil |
| N4 Metal kol | karar yok | Döndürülen topuza benziyor |
| N5 Eski oda kapısı | karar yok | Baya beğenildi, sadece basış sesi daha gerçekçi olmalı |
| T4x4 Metal topuz | karar yok | Aşağı bastırılan kola benziyor |
| S6 Anahtar ve A5 kapısı | karar yok | A5 aşağı bastırılan kola benziyor, anahtar daha gerçekçi olmalı |

## 3. parça, 11. tur ([liste](listeler/parca3-tur11.json))

| Ses | Karar | Neden |
|---|---|---|
| N5 | karar yok | Not yazılmadı |
| N5a, N5b Değiştirilmiş basış | karar yok | Basış ve bırakış uyumsuz |
| N5c Başka açılış | karar yok | Ne sesi olduğu anlaşılmıyor |
| T4x4 Kollu büyük kapı | karar yok | Not yazılmadı |
| N4 Topuz çevirme | karar yok | Daha gerçekçi olmalı |
| L11a Dükkân kapısı | beğenildi | Gıcırtının başı biraz iyileştirilebilir |
| N6a Aralık oda kapısı | karar yok | Gıcırtının başı iyileştirilmeli |
| S7 Anahtar giriyor ve dönüyor | karar yok | İki sesi de beğenilmedi |
| S8 Ağır kilit | karar yok | Daha iyi ama geliştirilmeli |

## 3. parça, 12. tur ([liste](listeler/parca3-tur12.json))

| Ses | Karar | Neden |
|---|---|---|
| L11a, L12 Dükkân kapısı | karar yok | Not yazılmadı |
| L13, N6c Daha dolgun gıcırtı | karar yok | Bu gıcırtı daha güzel. Biraz uzun, çok az da tok olmalı |
| N6b Başı yumuşak giren gıcırtı | karar yok | Not yazılmadı |
| N7 Bas ve bırak, birinci | karar yok | Fena değil |
| N8 Bas ve bırak, ikinci | karar yok | Not yazılmadı |
| T7 Topuz çevriliyor | karar yok | Yankılı bir yerde çevriliyor gibi |
| T8 Topuz, çok kısa | karar yok | O kadar kısa ki anlaşılmıyor |
| T9 Eski topuz, yaylı | karar yok | Çok kötü değil, daha gerçekçi olmalı |
| S9 Anahtarla kilit açma | karar yok | Anahtar sesine hiç benzemiyor |
| S10 Sürgülü kilit | karar yok | Biraz daha iyi olmalı |

## 3. parça, 13. tur ([liste](listeler/parca3-tur13.json))

| Ses | Karar | Neden |
|---|---|---|
| Y1 Kilit açılıyor | beğenildi | |
| Y2 Kapı açılıyor, kısa | beğenilmedi | Kilit açma sesi gibi |
| Y3 Kilitli kapının kolunu zorlama | beğenildi | |
| X03 | karar yok | Topuz sesi mi, belli değil |
| X26, X42, X47 | karar yok | Ne sesi olduğu anlaşılmıyor |
| X28 | karar yok | Anahtarlı bir ses, ne olduğu tam anlaşılmıyor |
| X48 | karar yok | Çelik kapının kapanmasına benziyor |
| X01 | karar yok | Çevirme sesi fena değil, anahtarın takıldığı anlaşılmıyor |
| X15 | karar yok | Kapı sesi yok, sadece anahtar sesi |
| X38 | karar yok | Anahtarı masaya bırakma gibi |

## 3. parça, 14. tur ([liste](listeler/parca3-tur14.json))

| Ses | Karar | Neden |
|---|---|---|
| L14 Kısa gıcırtı | karar yok | Çok kısa, L15 daha iyi |
| L15 Orta uzunlukta gıcırtı | karar yok | Fena değil |
| N5 Kol, tık, hafif gıcırtı | beğenildi | |
| N7 Bas ve bırak | beğenildi | |
| T10, T11 Topuz | beğenildi | |
| S11 Metal sürgü | karar yok | Sürgü sesine pek benzemiyor. Sürgü 3 denemeden sonra bırakıldı |
| S12 Hafif metal sürgü | karar yok | Ne olduğu anlaşılmıyor |
| Y1x4, Y3x4 | beğenildi | |
| Y4 Kapı kilitleniyor | karar yok | Pek beğenilmedi, başka kayıtla değişecek |
| X15a Anahtar şıngırtısı | karar yok | Fena değil |
| X38a Anahtarı masaya bırakma | beğenildi | |
| X48a Çelik kapı kapanıyor | beğenildi | |

## Lisans yüzünden elenenler

| Kayıt | Neden |
|---|---|
| [Cash Register Purchase](https://freesound.org/people/Zott820/sounds/209578/) | CC0 işaretli, ama içinde Attribution 4.0 lisanslı başka bir kayıt var |
| [cash register.wav](https://freesound.org/people/sidequesting/sounds/542568/) | Birkaç kaydın birleşimi, kaynakları yazmıyor |
| [Key Locking and Unlocking Door](https://freesound.org/people/qubodup/sounds/192057/) | CC0 işaretli, ama açıklamasında "atıf zorunlu, CC-BY 3.0" yazıyor |
