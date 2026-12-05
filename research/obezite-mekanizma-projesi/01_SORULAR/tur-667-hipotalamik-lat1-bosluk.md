# Tur 667 — LAT1/SLC7A5: fruktoz+hipotalamus kesişimi boş (İddia 2707–2711)

`#LAT1` `#SLC7A5` `#nötr-aminoasit-taşıyıcı` `#bosluk` `#kompartman-disi` `#bileşen-ayrımı`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t667.md`](../scratch/k13-t667.md) — **arama ÖNCESİ yazıldı** (disiplin korundu; T625–T666 dersiyle anahtarlar küçük harfe normalize edildi).
**Kapsam:** Ledger'da `LAT1`/`SLC7A5` **0 atıf** — katman yeni. MCT1/2/8, GLUT5/2/8, SGLT1, KATP, BCAA/BCKDK katmanları mevcut ama **LAT1 ayrı taşıyıcı sistem**, aktarılmaz (K12g).

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2707–2711 (5) | 4 (2707/2708/2709/2711) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik LAT1 | **Boşluk:** başlık **0 hit**; geniş 75 hit LAT1-PET/kanser/SLC derlemeleri | ✅ **Tuttu (boşluk)** |
| **Ö2** | LAT1 manipülasyonu | **Boşluk:** 779 hit tümör/boron/ilaç taşıma; fruktoz+hipotalamus+leptin yok | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(LAT1 OR SLC7A5)` → **0 hit** (başarılı sorgu); geniş 75 hit: **LAT1 PET radyotracer/kanser (39897549)**, aminoasit metabolizması (42666691), BCAT/T2D (40151764), SLC-om (41026912) — **fruktoz+hipotalamus+LAT1 ölçümü yok**.
- Manipülasyon → 779 hit; odaklı `LAT1 AND hypothalamus AND (leptin OR appetite OR obesity OR glucose OR feeding)` → 283: tiroid/metabolik esneklik (42344270), **beyin besin algılama çerçevesi (41212988)**, BCAA/gut-mikrobiyota (42444486), fenilalanin homeostazı (41970989) — **fruktoz yüklemeli hipotalamik LAT1 + leptin/iştah sonlanımı yok**. ⚠ 779 hit «çok hit = kanıt var» hatası yapılmadı (K12g).
- **41212988** (yeni, D3/E3 derleme): **beyin besin algılama** birleştirici çerçeve, kardiyometabolik/nörodejeneratif. ✅ komşu. ⚠ **LAT1 geçmiyor**, **fruktoz/hipotalamus/leptin/iştah ölçülmedi**, derleme tavanı (K12g).
- **42344270** (yeni, D3/E3 derleme): tiroid hormonları/metabolik esneklik; **hipotalamus ve leptin geçiyor**, ⚠ **LAT1/fruktoz/iştah ölçülmedi**, derleme tavanı (K12g).
- ⚠ Boşluk kayıtları, olumsuz sonuç değil (K12f). ⚠ MCT/GLUT/BCAA katmanları aktarılmaz (K12g — ayrı taşıyıcı sistemler).

## §3 — Hüküm ve kalibrasyon

- **Ö1/Ö2 boşluk:** fruktoz→hipotalamik LAT1 birincil ölçümü yok; komşular genel besin-algılama/tiroid derlemeleri.
- **Ö3 doğru:** insan fruktoz+hipotalamik LAT1+leptin/iştah üçlüsü yok (T578/T588).
- **K12e/K12f/K12g:** derleme≠birincil; ifade≠fonksiyon; diğer taşıyıcılar aktarılmaz.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

LAT1 ledger'a yeni; literatürde LAT1 ağırlıklı **kanser PET/KBB ilaç taşıma**, hipotalamik fruktoz kesişimi yok. Beyin besin algılama çerçevesi (41212988) konseptual bir komşu, LAT1 ölçmedi. Mekanizma iddiası üretilmedi; merkezi köprü açık kaldı.
