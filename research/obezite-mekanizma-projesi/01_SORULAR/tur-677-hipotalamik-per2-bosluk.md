# Tur 677 — PER2 (period circadian regulator 2): fruktoz+hipotalamus kesişimi boş (İddia 2757–2761)

`#PER2` `#saat-geni` `#sirkadiyen` `#bosluk` `#kompartman-disi` `#kayitli-komsu`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t677.md`](../scratch/k13-t677.md) — **arama ÖNCESİ yazıldı** (disiplin korundu; T625–T676 dersiyle anahtarlar küçük harfe normalize edildi).
**Kapsam:** Ledger'da `PER2` **0 atıf** — saat geni katmanı yeni. PER1 (10)/CRY1/CRY2 (6/5)/BMAL1 (10)/CLOCK (6) kapsanmış ama **PER2 ayrı gen**, aktarılmaz (K12g). `tim` 849 atıf çoğunlukla "time/zaman" alt dizisi, saat geni değil — kullanılmadı.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK (zaman-kısıtlı besleme/prosiyanidin kaynak künyesi).

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2757–2761 (5) | 4 (2757/2758/2759/2761) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik PER2 | **Boşluk:** başlık **0 hit**; geniş 179 hit sirkadiyen/MASLD derlemeleri | ✅ **Tuttu (boşluk)** |
| **Ö2** | PER2 manipülasyonu | **KISMİ POZİTİF:** 36285301 hepatosit PER2 KO→NASH↓ (fruktoz var) — ama karaciğer kompartmanı, hipotalamus/leptin/iştah yok | ✅ **Tuttu (kısmi, yanlış kompartman)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(PER2 OR "period 2")` → **0 hit** (başarılı sorgu); geniş 179 hit: gut-mikrobiyota/sirkadiyen (42789949), REV-ERB/fitosiyenol (42797054), besin algılama ağları (41978183), vitamin D/saat (41977424) — **fruktoz+hipotalamus+PER2 ölçümü yok**.
- Manipülasyon → 361 hit; odaklı `PER2 AND hypothalamus AND (leptin OR appetite OR obesity OR glucose OR feeding)` → 3014: kardiyometabolik saat (42980097), **36285301 (hepatosit PER2/NASH)**, 40300822 (WAT PER2), leptin derlemesi (42842099) — **fruktoz yüklemeli hipotalamik PER2 + leptin/iştah sonlanımı yok**. ⚠ 3014 hit «çok hit = kanıt var» hatası yapılmadı (K12g).
- **36285301** (2022, **yeni**, D2/E2 fare — **karaciğer, yanlış kompartman**): zaman-kısıtlı besleme (TRF), **yüksek-yağ-yüksek-fruktoz diyeti** ile NASH'ı hafifletiyor; mekanizma ferroptozis↓ ve **hepatosit Per2 ifadesi↓**; hepatosit-spesifik Per2 KO NASH'ı iyileştiriyor (lipid peroksidasyon↓, ferroptozis genleri↓). ✅ **fruktoz+PER2 manipülasyon aynı çalışmada** — ama **hepatosit kompartmanı**, hipotalamus/leptin/iştah yok (K12e/K12g).
- **40300822** (2025, **yeni**, D2/E2 ex vivo — **WAT, yanlış kompartman**): obez PERIOD2::LUC fare **inguinal beyaz yağ** eksplantlarında PER2 ritmi (düşük amplitüd, faz gecikmesi); GSPE zaman-bağımlı modülasyon, lipogenez/lipoliz genleri. ✅ PER2+lipid metabolizması. ⚠ **WAT kompartmanı**, fruktoz/hipotalamus/leptin/iştah yok; üzüm çekirdeği öneri değil (§A.4).
- ⚠ Boşluk kayıtları, olumsuz sonuç değil (K12f). ⚠ PER1/CRY/BMAL1/CLOCK aktarılmaz (K12g — ayrı saat genleri).

## §3 — Hüküm ve kalibrasyon

- **Ö1 boşluk:** fruktoz→hipotalamik PER2 ölçümü yok; komşular sirkadiyen derlemeler.
- **Ö2 kısmi pozitif (yanlış kompartman):** PER2↔fruktoz/NASH (36285301, karaciğer) ve PER2↔lipid ritmi (40300822, WAT) gerçek mekanizmalar — ama hipotalamus/fruktoz+hipotalamus/leptin/iştah yok.
- **Ö3 doğru:** insan fruktoz+hipotalamik PER2+leptin/iştah üçlüsü yok (T578/T588).
- **K12e/K12f/K12g:** karaciğer/WAT→hipotalamus YASAK; ifade≠fonksiyon; PER1/CRY ayrı genler.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

PER2 ledger'a yeni; literatürde PER2 **karaciğer (fruktoz/NASH/ferroptozis) ve WAT (lipid ritmi)** kompartmanlarında gerçek mekanizmalar üretiyor — hipotalamik fruktoz kesişimi yok. En yakın komşu 36285301 fruktoz+PER2 manipülasyonunu aynı çalışmada veriyor ama hepatositte; aktarım YASAK (K12e). Merkezi köprü açık kaldı.
