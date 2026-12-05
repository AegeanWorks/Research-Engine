# Tur 640 — Nöromedin B (NMB)/NMBR (BB1): fruktoz+hipotalamus kesişimi boş (İddia 2572–2576)

`#NMB` `#NMBR` `#BB1` `#bosluk` `#olumsuz-sonuc` `#kompartman-disi`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t640.md`](../scratch/k13-t640.md) — **arama ÖNCESİ yazıldı** (disiplin korundu; T636–T639 dersiyle anahtarlar küçük harfe normalize edildi).
**Kapsam:** Ledger'da `NMB`/`NMBR`/`neuromedin B` **0 atıf** — katman yeni. **T634 GRP/GRPR (BB2) ayrı ligand-reseptör çifti**; NMU/T628 ayrı — aktarım YASAK (K12g).

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2572–2576 (5) | 4 (2572/2573/2574/2576) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik NMB | **Boşluk:** başlık **0 hit**; geniş 33 hit leptin/ARC/siyah-la-oba derlemeleri | ✅ **Tuttu (boşluk)** |
| **Ö2** | NMB manipülasyonu | **Boşluk + olumsuz sonuç:** 105 hit; Nmb KO → kilo/glukoz değişmedi | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(NMB OR NMBR OR "neuromedin B")` → **0 hit** (başarılı sorgu); geniş `fructose AND hypothalamus AND (NMB OR NMBR OR "neuromedin B" OR "BB1 receptor")` → 33 hit: leptin sekresyonu (42509824), çoklu-doku tek hücre fruktoz (40349341), RAAS beyni (41883437), ARC açlık transkriptom (20553370) — **fruktoz+hipotalamus+NMB ölçümü yok**.
- Manipülasyon → 105 hit; odaklı `"neuromedin B" AND hypothalamus AND (leptin OR appetite OR obesity OR glucose)` → 216: **35672347** (Nmb KO → kilo/glukoz değişmedi), ARC açlık+leptin transkriptom (20553370), insan hipotalamik AgRP/POMC transkriptom (42736279) — **fruktoz yüklemeli hipotalamik NMB + leptin/iştah sonlanımı yok**.
- **35672347** (2022, **yeni**, D2/E2, fare + insan adacıkları): **Nmb koşullu / sinir sistemi Nmb-deficient** fareler → **kilo artışı ve glukoz homeostazı değişmedi**; koku/işter tercihi ve insülin sekresyonu da etkilenmedi. GWAS'ta NMB polimorfizmleri obeziteye yatkınlık öneriyor ama **fonksiyonel çalışma bu etkiyi doğrulamadı**. ✅ açık **olumsuz sonuç** (D2/E2). ⚠ Fruktoz/leptin ölçülmedi; «etki yok» iddiası yalnızca bu model/koşullar için geçerli (K12f).
- **20553370** (2010, **yeni**, D2/E2, fare): **ARC (hipotalamus) lazer mikrodiseksiyon + mikroarray**, açlık + leptin yanıtı; 639 gen↑/452 gen↓, leptin bunların %15/20'sini düzenliyor; Pomc/Agrp/Npy/Cart dahil. ✅ kompartman+leptin. ⚠ **NMB/NMBR abstract'da geçmiyor**, fruktoz/iştah ölçülmedi.
- ⚠ **Boşluk kayıtları**, olumsuz sonuç değil (K12f) — **35672347 gerçek olumsuz sonuçtur**, ayrı kaydedildi. ⚠ GRP/GRPR ve NMU aktarılmaz (K12g); periferik→hipotalamus YASAK (K12e).

## §3 — Hüküm ve kalibrasyon

- **Ö1/Ö2 boşluk:** fruktoz→hipotalamik NMB birincil ölçümü yok; Nmb KO kilo/glukoz sonlanımı **olumsuz**.
- **Ö3 doğru:** T578 iki kaynakla, T588 CT.gov derin taramayla açık; NMB katmanı eklenince de açık.
- **K12e/K12f/K12g:** hayvan→insan YASAK; ifade≠fonksiyon; olumsuz sonuç ≠ hipotalamik test edilmedi; GRP/NMU aktarılmaz.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

NMB için güçlü bir **olumsuz sonuç** var (35672347): GWAS obezite sinyaline karşın Nmb KO kilo/glukoz değiştirmiyor — ama bu **fruktoz maruziyeti veya hipotalamik NMB ölçümü içermez**, dolayısıyla «fruktoz→hipotalamik NMB etkisiz» anlamına gelmez (K12f). Mekanizma iddiası üretilmedi; merkezi köprü açık kaldı.
