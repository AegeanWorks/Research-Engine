# Tur 627 — Hipotalamik ksiluloz-5-fosfat (X5P) / PPP-poliol ara ürünü → ChREBP: fruktoz kesişimi boş (İddia 2507–2511)

`#ksiluloz-5-fosfat` `#X5P` `#ChREBP` `#poliol-ara-urun` `#bosluk` `#komşu-birincil`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t627.md`](../scratch/k13-t627.md) — **arama ÖNCESİ yazıldı** (disiplin korundu; T625/T626 dersiyle alternatif adlar da tarandı).
**Kapsam:** Ledger'da `ksiluloz`/`xylulose`/`X5P`/`ksiluloz-5-fosfat` **0 atıf** — katman hiç aranmadı. `ChREBP` 36 atıf var (T592, karaciğer DNL/plausibility) ama **X5P ligand basamağı hiç kaydedilmedi**. T596 G6PD/PPP ve T592 ChREBP ayrı katmanlar (K12g).

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2507–2511 (5) | 4 (2507/2508/2509/2511) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik X5P | **Boşluk:** başlık **0 hit**; geniş 115 hit fruktoz/PPP derlemeleri | ✅ **Tuttu (boşluk)** |
| **Ö2** | X5P→ChREBP manipülasyonu | **Boşluk:** 966 hit karaciğer/mikrobiyom/biyoteknoloji; fruktoz+hipotalamus+iştah yok | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:("xylulose-5-phosphate" OR xylulose OR X5P)` → **0 hit** (başarılı sorgu); geniş `fructose AND hypothalamus AND ("xylulose-5-phosphate" OR xylulose OR X5P OR "pentose phosphate intermediate" OR transketolase)` → 115 hit: LRRK2/Parkinson (42420315), tatlı algısı fMRI (40724577), **fruktoz→ChREBP/fruktoliz/poliol derlemesi (37049617)** — **fruktoz+hipotalamus+X5P ölçümü yok**.
- Manipülasyon → 966 hit: biyoteknoloji/Chlamydomonas/Acinetobacter ksilozy, **Mondo ailesi (41625241)**, MASLD derlemeleri — **fruktoz yüklemeli hipotalamik X5P/ChREBP manipülasyonu + leptin/iştah sonlanımı yok**.
- **41090371** (2025, **yeni**, D2/E2, erkek BL/6 fare): **D-alluloz, D-tagatoz ve D-sorbitol** → hepatik **FGF21** salgısı → **FGF21 duyarlı oksitosin nöronlarını aktive eder** → **şeker alımı/iştahı↓**, şeker solüsyonu tercihi↓, yeme aralığı↑. ✅ **poliol (D-sorbitol) + hypothalamik nöron aktivasyonu + iştah sonlanımı**; ⚠ **X5P/ChREBP ölçülmedi**, **fruktoz maruziyeti yok** (sakroz/tatlateki şekerler), **leptin ölçülmedi**, fare→insan YASAK (K12e); FGF21 katmanı ledger'da mevcut (73 atıf) — **oksitosin/iştah kolu yeni komşu**.
- **37049617** (2023, **yeni**, D3/E3 derleme): fruktoz metabolizması — ChREBP, fruktoliz, poliol yolağı; **GLUT5/KHK/aldolaz B/TKFC**, endojen fruktoz üretimi; ⚠ **hipotalamus/X5P/iştah/leptin yok**, derleme tavanı (K12g).
- ⚠ **Boşluk kayıtları**, olumsuz sonuç değil (K12f). ⚠ T596 G6PD/PPP ve T592 ChREBP ayrı katmanlar — aktarım YASAK (K12g).

## §3 — Hüküm ve kalibrasyon

- **Ö1/Ö2 boşluk:** fruktoz→hipotalamik X5P birincil ölçümü yok; komşular hepatik FGF21→oksitosin/iştah (X5P ölçülmedi) ve fruktoz/ChREBP derlemesi (hipotalamus yok).
- **Ö3 doğru:** T578 iki kaynakla, T588 CT.gov derin taramayla açık; X5P katmanı eklenince de açık.
- **K12e/K12f/K12g:** fare→insan YASAK; ifade≠fonksiyon; derleme≠birincil; hepatik FGF21→hipotalamik oksitosin aktarımı ancak aynı çalışmada ölçüldüğü için geçerli — **X5P basamağı ölçülmedi**; T592 ChREBP katmanı aktarılmaz.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

X5P klasik olarak ChREBP'nin endojen aktivatörü öne sürülmüş bir PPP ara ürünü; ledger'da ChREBP vardı ama **ligand basamağı yoktu**. Komşu 41090371 ilginç bir kesişim sunuyor: **poliol şekeri (D-sorbitol) → hepatik FGF21 → hipotalamik oksitosin nöronları → şeker iştahı↓** — yani poliol↔hipotalamik iştah hattı **aynı çalışmada** ölçülmüş; fakat X5P ve fruktoz maruziyeti yok, leptin yok. Mekanizma iddiası üretilmedi; merkezi köprü açık kaldı.
