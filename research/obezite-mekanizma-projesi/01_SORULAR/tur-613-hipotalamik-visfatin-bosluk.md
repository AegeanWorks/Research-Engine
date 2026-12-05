# Tur 613 — Hipotalamik visfatin/NAMPT: fruktoz kesişimi boş, ama NAMPT↔leptin/iştah birincilleri var (İddia 2437–2441)

`#visfatin` `#NAMPT` `#PBEF` `#bosluk` `#NAD-komsu` `#leptin-komsu`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t613.md`](../scratch/k13-t613.md) — **arama ÖNCESİ yazıldı** (disiplin korundu).
**Kapsam:** Ledger'da `visfatin`/`PBEF` **0 atıf**, `nampt` T607 geçiş atfı — visfatin/NAMPT katmanı hiç aranmadı.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK (FK866 yalnızca kaynak künyesinde geçer).

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2437–2441 (5) | 4 (2437/2438/2439/2441) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1/Ö2 boşluk, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik visfatin/NAMPT | **Boşluk:** başlık **0 hit**; 31900990/33788980 hipotalamik NAMPT ölçtü ama **fruktoz yok** | ✅ **Tuttu (boşluk)** |
| **Ö2** | NAMPT manipülasyonu | **Boşluk:** 1055 hit; FK866/KO hipotalamik iştah çalışmaları var ama fruktoz+leptin üçlüsü yok | ✅ **Tuttu (boşluk)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(visfatin OR NAMPT OR PBEF)` → **0 hit** (başarılı sorgu); geniş 227 hit: T607 Nampt→kas (40955861), REV-ERB (42797054), D vitamin/saat (41977424) — **fruktoz+hipotalamus+NAMPT ölçümü yok**.
- Manipülasyon → 1055 hit: NAD⁺ bioinformatik (42553099), berberin (43027341), mikroglia iskemi (42563993) — **fruktoz yüklemeli hipotalamik NAMPT manipülasyonu yok**.
- **31900990** (2020, **yeni**, D2/E2): hipotalamik **NAMPT** DIO'da↓, **ghrelin ve leptin uygulamasıyla↑**; NAMPT inhibisyonu (FK866/shRNA) primer hipotalamik nöronlarda NAD⁺↓/ROS↑, ICV FK866 fasting/ghrelin iştahını etkiledi — ⚠ **fruktoz maruziyeti yok**; ✅ **doğru kompartman+leptin+iştah**, yanlış maruziyet.
- **33788980** (2021, **yeni**, D2/E2): AgRP nöronlarında **Nampt KO** → nörodejenerasyon, fasting/ghrelin iştahı bozuldu; sistemik **leptin/ghrelin** altında incelendi — ⚠ **fruktoz yok**; ✅ doğru kompartman+leptin+iştah, yanlış maruziyet.
- **33888798** (2021, **yeni**, D2/E2): **visfatin** gen/protein **domuz hipotalamusu MBH/POA'da** östrüs/gebelik evrelerine bağlı değişiyor; ⚠ fruktoz/leptin/iştah yok, üreme sonlanımı.
- ⚠ **Boşluk kayıtları**, olumsuz sonuç değil (K12f). ⚠ T596 PPP / T597 PARP / T598 CD38 / T607 LH-Nampt→kas ayrı NAD⁺ enzimleri/kompartmanlar — aktarım YASAK (K12g); hayvan→insan YASAK (K12e).

## §3 — Hüküm ve kalibrasyon

- **Ö1/Ö2 boşluk:** fruktoz→hipotalamik visfatin/NAMPT birincil ölçümü yok; ama hipotalamik NAMPT↔leptin/iştah birincilleri mevcut (31900990, 33788980) — **kompartman ve sonlanım eşleşiyor, maruziyet eşleşmiyor**.
- **Ö3 doğru:** T578 iki kaynakla, T588 CT.gov derin taramayla açık; visfatin katmanı eklenince de açık.
- **K12e/K12f/K12g:** hayvan→insan YASAK; ifade≠fonksiyon; derleme≠birincil; ayrı NAD⁺ enzimleri aktarılmaz; ghrelin/leptin↔NAMPT ≠ fruktoz↔NAMPT.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

Bu tur, T588/T595 serisinin bir başka örneği: **doğru kompartman ve doğru sonlanım (leptin/iştah) mevcut** — ama ghrelin/leptin/fasting maruziyetleriyle, fruktozla değil. Visfatin aynı zamanda NAD⁺ kurtarma enzimi (NAMPT) olduğu için T596–T598–T607 NAD⁺ katmanlarıyla karışması kolaydı; **her biri ayrı enzim/kompartman**, birleştirilmedi (K12g). Mekanizma iddiası üretilmedi; merkezi köprü açık kaldı.
