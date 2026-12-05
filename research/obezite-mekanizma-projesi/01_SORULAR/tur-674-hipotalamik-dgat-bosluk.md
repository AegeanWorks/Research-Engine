# Tur 674 — DGAT1/DGAT2 (diaçilgliserol O-asiltransferaz): fruktoz+hipotalamus kesişimi boş (İddia 2742–2746)

`#DGAT1` `#DGAT2` `#triaçilgliserol-sentez` `#bosluk` `#kayitli-komsu` `#kompartman-disi`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t674.md`](../scratch/k13-t674.md) — **arama ÖNCESİ yazıldı** (disiplin korundu; T625–T673 dersiyle anahtarlar küçük harfe normalize edildi).
**Kapsam:** Ledger'da `DGAT1`/`DGAT2` **0 atıf** — enzim katmanı yeni. Seipin/perilipin/CIDEC (lipid damlası yapı), ACC/FAS (DNL), ATGL/HSL (lipoliz) ayrı katmanlar, aktarılmaz (K12g). **40349341** (fruktoz hipotalamik tek-hücre) zaten kayıtlı (9 atıf) — DGAT ölçmedi, tekrar üretilmedi (K12g).

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2742–2746 (5) | 4 (2742/2743/2744/2746) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik DGAT | **Boşluk:** başlık **0 hit**; geniş 118 hit DHA/sekans/DNL derlemeleri | ✅ **Tuttu (boşluk)** |
| **Ö2** | DGAT manipülasyonu | **Boşluk:** 997 hit (odaklı 534) karaciğer/yağ/kanser; fruktoz+hipotalamus+leptin yok | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve kompartmanlar

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(DGAT1 OR DGAT2 OR "diacylglycerol O-acyltransferase")` → **0 hit** (başarılı sorgu); geniş 118 hit: maternal DHA/EPA (41798834), **çok-doku tek-hücre fruktoz/HFHS (40349341 — zaten kayıtlı)**, koyun büyüme belirteçleri (40631782), ER stres/YA karaciğer (41197470) — **fruktoz+hipotalamus+DGAT ölçümü yok**.
- Manipülasyon → 997 hit; odaklı `(DGAT1 OR DGAT2) AND hypothalamus AND (leptin OR appetite OR obesity OR glucose OR feeding)` → 534: ghrelin-LEAP2 (42277455), GPR75 farelerde besleme (41062295), FTO/m6A (PMC13656938), serotonin/karaciğer (41424854) — **fruktoz yüklemeli hipotalamik DGAT + leptin/iştah sonlanımı yok**. ⚠ 997/534 hit «çok hit = kanıt var» hatası yapılmadı (K12g).
- **40349341** (zaten kayıtlı, 9 atıf, 2025 D2/E2): çok-doku tek-hücre RNA-seq — **hipotalamik nöronlar fruktoza duyarlı**, HFHS adiposit/makrofaj; her iki diyet hipotalamik sinaptik remodel. ✅ kompartman+fruktoz. ⚠ **DGAT geçmiyor**, leptin/iştah ölçülmedi; mevcut kayıt korundu, DGAT katmanına aktarılmadı (K12g).
- **39746605** (yeni, 2025 D2/E2): VMH SF1 nöronlarında **AMPKγ2** silinmesi → cinsiyet/besleme-bağımsız obezite, BAT termogenezi↓/WAT browning↓, enerji harcaması↓, hepatik lipid. ✅ hipotalamik enerji/obezite. ⚠ **DGAT geçmiyor**, fruktoz/leptin/iştah ölçülmedi (K12g).
- **TITLE:DGAT1/DGAT2** (557 hit): literatür **ovaryum/bitki tohumu/kanser/MASH/karaciğer** — hipotalamik birincil yok (K12e/K12g).
- ⚠ Boşluk kayıtları, olumsuz sonuç değil (K12f). ⚠ Seipin/perilipin/ACC/ATGL aktarılmaz (K12g — ayrı enzimler).

## §3 — Hüküm ve kalibrasyon

- **Ö1/Ö2 boşluk:** fruktoz→hipotalamik DGAT ölçümü/manipülasyonu yok; komşular DGAT ölçmedi.
- **Ö3 doğru:** insan fruktoz+hipotalamik DGAT+leptin/iştah üçlüsü yok (T578/T588).
- **K12e/K12f/K12g:** karaciğer/yağ/kanser→hipotalamus YASAK; ifade≠fonksiyon; kayıtlı hipotalamik fruktoz çalışması aktarılmadı.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

DGAT ledger'a yeni; literatür triaçilgliserol sentezini **karaciğer/yağ/kanser/bitki** kompartmanlarında çalışmış, hipotalamik fruktoz kesişimi yok. En yakın komşular hipotalamik fruktoz duyarlılığı (40349341, kayıtlı) ve hipotalamik AMPKγ2 obezitesi (39746605) — ikisi de DGAT ölçmedi. Merkezi köprü açık kaldı.
