# Tur 634 — Gastrin-salgılayan peptit (GRP)/bombesin reseptörü: fruktoz+hipotalamus kesişimi boş (İddia 2542–2546)

`#GRP` `#bombesin` `#GRPR` `#PVN` `#bosluk` `#komşu-birincil`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t634.md`](../scratch/k13-t634.md) — **arama ÖNCESİ yazıldı** (disiplin korundu; T625–T633 dersiyle alternatif adlar tarandı: `gastrin`/`bombesin`/`GRPR`/`BB2` hepsi 0).
**Kapsam:** Ledger'da GRP/bombesin sistemi **0 atıf** — katman hiç aranmadı. NMU/T628, PP-Y4/T632, amilin/CTR ayrı moleküller (K12g).

> §A.4: kaynak denetimidir; ajan/doz/protokol **önerisi YOK** (komşulardaki GRP infüzyonu kaynak künyesi).

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2542–2546 (5) | 4 (2542/2543/2544/2546) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik GRP | **Boşluk:** başlık **0 hit**; geniş 154 hit tümör/nöropeptit derlemeleri | ✅ **Tuttu (boşluk)** |
| **Ö2** | GRP manipülasyonu | **Boşluk:** 197 hit (odaklı 70 GRPR/413 bombesin), hipotalamik anoreksi var ama fruktoz+leptin yok | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:("gastrin-releasing peptide" OR bombesin OR GRPR)` → **0 hit** (başarılı sorgu); geniş `fructose AND hypothalamus AND ("gastrin-releasing peptide" OR GRP OR bombesin OR GRPR OR "bombesin receptor" OR BB2)` → 154 hit: nötrofil/tümör immün (39485719), CCHa2/Drosophila (42968310 — ⚠ GRP değil, gürültü), GIP (40024571) — **fruktoz+hipotalamus+GRP ölçümü yok**.
- Manipülasyon → 197 hit; odaklı `TITLE:"gastrin-releasing peptide" AND (feeding OR "food intake" OR obesity)` → 70, `TITLE:bombesin AND (feeding OR "food intake" OR obesity OR hypothalamus)` → 413: **PVN/NAc GRP→chow↓ (42988347)**, **GRP→satiety+hipotalamik c-Fos (31585210)**, GRP-29+GLP-1 kilo↓ (29180139), BRAP homolog KO→yem↓ (41932562) — **fruktoz maruziyeti veya leptin ölçümü yok**.
- **42988347** (2026, **yeni**, D2/E2, erkek Sprague-Dawley sıçan): GRP reseptörleri **PVN (hipotalamus)** ve NAc'de; bilateral GRP infüzyonu → **gıda kısıtlı sıçanlarda chow alımı↓** (0–300 ng/side), lokomotor etki yok; **nonrestricted** sıçanlarda tatlı-yağlı diyet alımını etkilemedi. ✅ **doğru kompartman + anoreksijenik sonlanım**. ⚠ **Fruktoz ölçülmedi**, **leptin ölçülmedi**, insan değil; §A.4: infüzyon öneri değil.
- **31585210** (2019, **yeni**, D2/E2, **civciv**): ICV GRP → **yem alımı↓** (≤150 dk), su alımı↓; davranışta yeme gagalamaları↓; **c-Fos↑ lateral hipotalamus, PVN, ARC ve NTS**. ✅ hipotalamik devre aktivasyonu + anoreksi. ⚠ fruktoz/leptin yok, tür dışı (kuş); kuş→insan YASAK (K12e).
- ⚠ **Boşluk kayıtları**, olumsuz sonuç değil (K12f). ⚠ NMU/PP-Y4/amilin aktarılmaz (K12g); bağırsak GRP salgısını hipotalamik etki sanmak YASAK (K12e).

## §3 — Hüküm ve kalibrasyon

- **Ö1/Ö2 boşluk:** fruktoz→hipotalamik GRP birincil ölçümü yok; komşular doğru kompartman/anoreksi sağladı ama fruktoz+leptin yok.
- **Ö3 doğru:** T578 iki kaynakla, T588 CT.gov derin taramayla açık; GRP katmanı eklenince de açık.
- **K12e/K12f/K12g:** kuş/hayvan→insan YASAK; ifade≠fonksiyon; derleme≠birincil; NMU/PP-Y4 aktarılmaz.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

Bu tur komşular **doğru kompartman (PVN/ARC/LH) + doğru anoreksijenik sonlanım** sağladı — yine de **fruktoz maruziyeti ve leptin yok**. T598–T633 serisinin aynı deseni: bileşenler mevcut, birleşim yok. Mekanizma iddiası üretilmedi; merkezi köprü açık kaldı.
