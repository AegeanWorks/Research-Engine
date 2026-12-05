# Tur 658 — SREBP2 / HMGCR: fruktoz+hipotalamus kesişimi boş (İddia 2662–2666)

`#SREBP2` `#HMGCR` `#kolesterol-sentezi` `#bosluk` `#kompartman-disi`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t658.md`](../scratch/k13-t658.md) — **arama ÖNCESİ yazıldı** (disiplin korundu; T625–T657 dersiyle anahtarlar küçük harfe normalize edildi).
**Kapsam:** Ledger'da `SREBP2`/`SREBF2`/`HMGCR` **0 atıf** — katman yeni. **`SREBP-1c` 6 atıf** (29366380 ACC çalışmasında lipojenik yan atıf) ve **LXR (T637)** upstream — ayrı izoform/yol, aktarılmaz (K12g).

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK (resveratrol kaynak künyesi).

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2662–2666 (5) | 4 (2662/2663/2664/2666) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik SREBP2 | **Boşluk:** başlık **0 hit**; geniş 226 hit karaciğer/HPG/astrosit derlemeleri | ✅ **Tuttu (boşluk)** |
| **Ö2** | SREBP2 manipülasyonu | **Boşluk:** 1420 hit karaciğer/kanser; fruktoz+hipotalamus+leptin yok | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(SREBP2 OR HMGCR)` → **0 hit** (başarılı sorgu); geniş 226 hit: dim light/HPG (42393935), hipotalamik hücre-tipi (42936480 — **zaten 14 atıf**), sirkadiyen mikrobiyota (42789949), astrosit metabolizması (39201607) — **fruktoz+hipotalamus+SREBP2 ölçümü yok**.
- Manipülasyon → 1420 hit; odaklı `SREBP2 AND hypothalamus AND (leptin OR appetite OR obesity OR glucose OR feeding)` → 311: **40289401** (RSV→hipotalamik leptin duyarlılığı), GPR75 (41062295), kemerin derlemesi (42415929), astrosit (39214743) — **fruktoz yüklemeli hipotalamik SREBP2 + leptin/iştah sonlanımı yok**. ⚠ 1420 hit «çok hit = kanıt var» hatası yapılmadı (K12g).
- **40289401** (2025, **yeni**, D2/E2 sıçan): **resveratrol** kafeteriya diyetli obez sıçanda **hipotalamik leptin duyarlılığını iyileştiriyor**, kilo/yağ↓. ✅ kompartman+leptin. ⚠ **SREBP2/HMGCR ölçülmedi** (abstract'de geçmiyor), **fruktoz ölçülmedi** (kafeteriya diyet), RSV takviye öneri değil (§A.4).
- **42393935** (2026, **yeni**, D2/E2 hamster): dim light + uzun fotoperiyot → hipotalamik **Eya3↑, Tshβ/Dio2/GnRh↓**, steroidogenik genler↓; **HMGCR** hipotalamik ölçümü yok (abstract'de kolesterol genel geçiyor). ✅ kompartman+metabolik gen. ⚠ SREBP2/fruktoz/leptin/iştah yok.
- ⚠ Boşluk kayıtları, olumsuz sonuç değil (K12f). ⚠ SREBP1c/LXR aktarılmaz (K12g — ayrı izoform/upstream).

## §3 — Hüküm ve kalibrasyon

- **Ö1/Ö2 boşluk:** fruktoz→hipotalamik SREBP2 birincil ölçümü yok; komşular leptin duyarlılığı ve fotoperiyodik gen derlemeleri.
- **Ö3 doğru:** insan fruktoz+hipotalamik SREBP2+leptin/iştah üçlüsü yok (T578/T588).
- **K12e/K12f/K12g:** hayvan→insan YASAK; ifade≠fonksiyon; SREBP1c/LXR aktarılmaz.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

SREBP2/HMGCR ledger'a yeni; literatür karaciğer/kanser/vasküler/striatal kompartmanlarda. Hipotalamik komşular (RSV→leptin, dim-light→fotoperiyodik genler) doğru kompartmanda ama **SREBP2 ölçmediler** ve fruktoz maruziyeti yok. Mekanizma iddiası üretilmedi; merkezi köprü açık kaldı.
