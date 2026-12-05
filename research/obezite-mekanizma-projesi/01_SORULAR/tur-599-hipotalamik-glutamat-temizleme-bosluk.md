# Tur 599 — Hipotalamik glutamat temizleme şattlı (EAAT1/2, GS/GLUL): fruktoz kesişimi boş (İddia 2367–2371)

`#EAAT1` `#EAAT2` `#GLUL` `# glutamin-siklus` `#bosluk` `#kompartman-disi`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t599.md`](../scratch/k13-t599.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** Ledger'da `glutamat` 55 genel atıf, **`eaat`=0, `glutamin sentetaz`=0, `GLUL`=0** — astrositik glutamat temizleme şattlı hiç aranmadı. T585 T1R2/T1R3 ve T590 TRPM5 uyarılabilirlik bulgularının mekanistik komşusu — ama ayrı süreç.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2367–2371 (5) | 4 (2367/2368/2369/2371) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik EAAT/GS | **Boşluk:** başlık **0 hit**; geniş 291 hit astrosit/yaşlanma derlemeleri | ✅ **Tuttu (boşluk)** |
| **Ö2** | EAAT/GS manipülasyonu | **Boşluk:** 2282 hit tümör/ALS/epilepsi; fruktoz+hipotalamus+iştah yok | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(EAAT2 OR "glutamate transporter" OR "glutamine synthetase" OR GLUL)` → **0 hit** (başarılı sorgu); geniş fruktoz+hipotalamus+EAAT/GS → 291 hit: astrosit-nöron coupling/yaşlanma (42332783), PFC amino asit-glukoz (42228217), **42936480** (zaten ledger'da — fruktoz→ependimal C3 + mikroglial inflamasyon, EAAT/GS geçmiyor).
- Manipülasyon: 2282 hit — glutamin sentetaz eksikliği/CD8 T hücre (41171699), EAAT2 allosterik modülatörler/eksitotoksisite (42767393), ALS astrosit coupling (42694267), **42496779 EAAT1/EAAT2 downregulation via DNMT3B**, fenofibrat/PPARα temporal lob epilepsi (41009625) — **fruktoz+hipotalamus+leptin/iştah yok**.
- **42228217** (2026, **yeni**, **birincil**, D2/E2): erkek C57BL/6, 10 hafta kontrol/HFD/HFrD/HFFrD → **PFC'de** nöroaktif amino asitler (GABA, glutamat, glutamin, vb.) ve **glutamat/GABA-glutamin siklus genleri (Glul, Glud1, Gad1, Gad2)** profili; HFFrD bellek bozulması. ⚠ **Kompartman PFC**, hipotalamus yok, leptin/iştah yok — **doğru süreç, yanlış kompartman**.
- **42936480** (zaten ledger'da, iddia 2172 komşusu): hipotalamus+fruktoz var ama ölçülen **C3/mikroglial inflamasyon**, EAAT/GS yok.
- ⚠ **Boşluk kayıtları**, olumsuz sonuç değil (K12f). ⚠ T585 T1R2/T1R3 ve T590 TRPM5 uyarılabilirlik bulguları EAAT/GS temizleme şattlına **aktarılmaz** — ayrı molekül/süreç (K12g); PFC→hipotalamus YASAK (K12e).

## §3 — Hüküm ve kalibrasyon

- **Ö1/Ö2 boşluk:** fruktoz→hipotalamik EAAT1/2/GS birincil ölçümü yok; en yakın birincil kanıt PFC'de glutamin siklusu (42228217).
- **Ö3 doğru:** T578 iki kaynakla, T588 CT.gov derin taramayla açık; EAAT/GS katmanı eklenince de açık.
- **K12e/K12f/K12g:** fare/PFC→insan hipotalamus YASAK; ifade≠fonksiyon; derleme≠birincil; T585/T590 bulguları bu şattlına aktarılmaz.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

T598'de «doğru kompartman, yanlış enzim/maruziyet» (42902820 hipotalamik NAD⁺, CD38 yok) görüldü; burada **tersi**: doğru süreç (fruktoz→glutamin-glutamat siklusu, 42228217) ama **yanlış kompartman (PFC)**. İki tur birlikte gösteriyor ki kompartman ve süreç eşleşmesi bağımsız koşullar; ikisi birden sağlanmadan merkezi köprü kanıtı oluşmaz. Mekanizma iddiası üretilmedi; merkezi köprü açık kaldı.
