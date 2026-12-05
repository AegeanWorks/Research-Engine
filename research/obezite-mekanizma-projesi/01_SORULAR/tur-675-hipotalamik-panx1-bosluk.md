# Tur 675 — PANX1 (panneksin-1): fruktoz+hipotalamus kesişimi boş (İddia 2747–2751)

`#PANX1` `#panneksin` `#ATP-salımı` `#purinergik` `#bosluk` `#kompartman-disi` `#kayitli-komsu`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t675.md`](../scratch/k13-t675.md) — **arama ÖNCESİ yazıldı** (disiplin korundu; T625–T674 dersiyle anahtarlar küçük harfe normalize edildi).
**Kapsam:** Ledger'da `PANX1`/`panneksin` **0 atıf** — kanal katmanı yeni. **Cx43/connexin (24 atıf, hipotalamik tanisit ATP salınımı) kapsanmış — PANX1 ayrı kanal**, aktarılmaz (K12g). **40316705** (tanisit Cx43→adenozin→AGRP/NPY) zaten kayıtlı (2 atıf) — PANX1 ölçmedi, tekrar üretilmedi (K12g).

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2747–2751 (5) | 4 (2747/2748/2749/2751) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik PANX1 | **Boşluk:** başlık **0 hit**; geniş 36 hit tatlı tat/sukraloz/beyin derlemeleri | ✅ **Tuttu (boşluk)** |
| **Ö2** | PANX1 manipülasyonu | **Boşluk (hipotalamus için):** 41869559 Panx1 KO→obezite ama **periferik adipozpoz doku**; hipotalamus/fruktoz/leptin yok | ✅ **Tuttu (kısmi, yanlış kompartman)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(PANX1 OR pannexin)` → **0 hit** (başarılı sorgu); geniş 36 hit: sukraloz (38541649), tatlı tat sinyali (35897802), beyin metabolik etkileşimleri (41710159), tat reseptör/beyin (28672790) — **fruktoz+hipotalamus+PANX1 ölçümü yok**.
- Manipülasyon → 209 hit; odaklı `PANX1 AND hypothalamus AND (leptin OR appetite OR obesity OR glucose OR feeding)` → 109: tanycitler (41176453), **tanisit adenozin→AGRP/NPY (40316705 — zaten kayıtlı)**, Cx43 vagal (41227339), **41869559 (Panx1 KO/obezite)** — **fruktoz yüklemeli hipotalamik PANX1 + leptin/iştah sonlanımı yok**. ⚠ 209/109 hit «çok hit = kanıt var» hatası yapılmadı (K12g).
- **41869559** (2026, **yeni**, D2/E2 fare — **yanlış kompartman:adipozpoz doku**): **Panx1 eksikliği GAN diyetinde şiddetli obezite** (adiposit hipertrofisi, lipid bozukluğu); mekanizma Panx1-β-catenin/GSK3β etkileşimi, Wnt/β-catenin↓, adiposit hiperplazisi bozuk. ✅ **Panx1↔obezite aynı çalışmada**. ⚠ **Adipoz kompartman**, hipotalamus/fruktoz/leptin/iştah yok (K12e/K12g).
- **40316705** (zaten kayıtlı, 2 atıf, 2025 D2/E2): **hipotalamik tanisit ATP salınımı Cx43 hemikanallarla** → ektonükleotidaz → adenozin → AGRP/NPY A1 reseptörü → ERK↓ → Agrp/Npy↓, anoreksijenik. ✅ doğru kompartman+iştah. ⚠ **PANX1 geçmiyor** — Cx43 (kapsanmış katman); mevcut kayıt korundu, PANX1 katmanına aktarılmadı (K12g).
- **34018139** (yeni, D3/E3 derleme): tanisit purinergik besin algılama — ATP salınımı **connexin hemikanallarla**, hipotalamik glukoz/AA/FA sensing. ✅ komşu. ⚠ **PANX1 geçmiyor**, fruktoz/leptin/iştah ölçülmedi, derleme tavanı (K12g).
- ⚠ Boşluk kayıtları, olumsuz sonuç değil (K12f). ⚠ Cx43/connexin aktarılmaz (K12g — ayrı kanal).

## §3 — Hüküm ve kalibrasyon

- **Ö1 boşluk:** fruktoz→hipotalamik PANX1 ölçümü yok.
- **Ö2 kısmi pozitif (yanlış kompartman):** Panx1↔obezite (41869559, adipoz) gerçek ama hipotalamus/fruktoz/leptin yok; hipotalamik ATP→iştah mekanizması Cx43 ile kayıtlı (40316705), PANX1 değil.
- **Ö3 doğru:** insan fruktoz+hipotalamik PANX1+leptin/iştah üçlüsü yok (T578/T588).
- **K12e/K12f/K12g:** adipoz→hipotalamus YASAK; ifade≠fonksiyon; Cx43 ayrı kanal; kayıtlı tanisit çalışması aktarılmadı.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

PANX1 ledger'a yeni; Panx1↔obezite birincilde **adipoz kompartmanda**, hipotalamik fruktoz kesişimi yok. En kritik kalibrasyon: hipotalamik tanisit ATP→adenozin→iştah mekanizması zaten **Cx43** (kapsanmış) ile kayıtlı — PANX1 sanılmadı, aktarım yapılmadı (K12g). Merkezi köprü açık kaldı.
