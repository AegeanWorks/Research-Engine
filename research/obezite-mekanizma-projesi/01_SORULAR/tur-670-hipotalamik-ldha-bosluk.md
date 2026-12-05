# Tur 670 — LDHA/LDHB (laktat dehidrogenaz): LDHA katmanı boş, ama fruktoz↔hipotalamik laktat (kayıtlı) + LDHA↔poliyol (tümör) mekanizma parçaları (İddia 2722–2726)

`#LDHA` `#LDHB` `#laktat-dehidrogenaz` `#poliyol` `#bosluk` `#kismi-mekanizma` `#kompartman-disi` `#kayitli-komsu`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t670.md`](../scratch/k13-t670.md) — **arama ÖNCESİ yazıldı** (disiplin korundu; T625–T669 dersiyle anahtarlar küçük harfe normalize edildi).
**Kapsam:** Ledger'da `LDHA`/`LDHB`/`laktat dehidrogenaz` **0 atıf** — enzim katmanı yeni. `ldh` alt dizileri **ALDH2** (aldehit dehidrogenaz, 4-HNE detoks) — aktarılmaz (K12g). **19523445** (fruktoz→hipotalamik laktat) zaten **iddia 2223** olarak kayıtlı (T570 laktat katmanı) — LDHA ölçmediği için burada tekrar mekanizma üretilmedi (K12g).

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2722–2726 (5) | 4 (2722/2723/2725/2726) | 0 — **insan CNS+leptin+iştah üçlüsü açık (T578/T588)** | 0 (Ö1 LDHA için boşluk, Ö2 kısmi, Ö3 doğru; başlık 1 hit = kayıtlı laktat çalışması, dürüst kalibre) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik LDHA | **Boşluk (LDHA için):** başlık **1 hit = 19523445** (kayıtlı laktat çalışması, LDHA ölçmez); geniş 484 hit laktat/beyin derlemeleri | ✅ **Tuttu (LDHA boşluğu; 1 hit kayıtlı komşu)** |
| **Ö2** | LDHA manipülasyonu | **KISMİ POZİTİF:** 42548485 LDHA KD→fruktoz↓/sorbitol↑/ROS↑ (U87MG tümör, poliyol yolu) — ama hipotalamus/leptin/iştah yok | ✅ **Tuttu (kısmi, yanlış kompartman)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(LDHA OR "lactate dehydrogenase")` → **1 hit: 19523445** (bu bir **laktat** çalışması, LDHA ölçmez); geniş 484 hit: laktat/biliş (41836313), beyin metabolik etkileşimleri (41710159), astrosit-nöron kuplajı (42332783), **hipotalamik hücre-tip mekanizmaları (42936480)** — **fruktoz+hipotalamus+LDHA ölçümü yok**.
- Manipülasyon → 9300 hit; odaklı `LDHA AND hypothalamus AND (leptin OR appetite OR obesity OR glucose OR feeding)` → 424: tiroid/esneklik (42344270 — zaten kayıtlı), GDF15 (42819803), GLP-1/time-restricted feeding (39951352), **42548485 (LDHA↔sorbitol/fruktöz/poliyol)** — **fruktoz yüklemeli hipotalamik LDHA + leptin/iştah sonlanımı yok**. ⚠ 9300/424 hit «çok hit = kanıt var» hatası yapılmadı (K12g).
- **19523445** (2009, **zaten kayıtlı — iddia 2223, T570**): IP fruktoz **BBB'yi geçip 10 dk'da hipotalamik laktata dönüşüyor**; hipotalamik laktat AMPK'yi inaktive edip ACC→malonil-CoA↑, oreksijenik↓/anoreksijenik nöropeptit→**iştah↓**; **fruktozun oreksijenik etkisinin nedeni DEĞİL**. ✅ kompartman+fruktoz+iştah. ⚠ **LDHA ölçülmedi**, leptin yok; mevcut kayıt korundu, LDHA katmanına aktarılmadı (K12g).
- **42548485** (2026, **yeni**, D2/E2 in vitro — **U87MG tümör**): **LDHA, sorbitol/fruktöz'e ilişkili katalitik aktivite gösteriyor, poliyol yolu metabolizmasına katkıda bulunuyor**; rekombinant LDHA sorbitol oksidasyonu/fruktoz reduksiyonu katalizliyor; **LDHA knockdown → hücre içi fruktöz↓, sorbitol↑, ROS↑, hipokside viyabilite↓**. ✅ **LDHA↔fruktöz/sorbitol/poliyol aynı çalışmada** — eksende doğrudan moleküler bağlantı. ⚠ **Tümör kompartmanı**, hipotalamus/fruktoz maruziyeti (dietary)/leptin/iştah yok (K12e/K12g).
- ⚠ Boşluk kayıtları, olumsuz sonuç değil (K12f). ⚠ ALDH2 alt dizisi ve laktat/MCT katmanları aktarılmaz (K12g).

## §3 — Hüküm ve kalibrasyon

- **Ö1 boşluk:** fruktoz→hipotalamik LDHA enzim ölçümü yok; en yakın komşu (19523445) fruktoz→hipotalamik laktat gösteriyor ama LDHA ölçmüyor ve zaten kayıtlı.
- **Ö2 kısmi pozitif:** LDHA↔fruktöz/sorbitol/poliyol (42548485) doğrudan mekanizma — ama tümör kompartmanı, hipotalamus/leptin/iştah yok.
- **Ö3 doğru:** insan fruktoz+hipotalamik LDHA+leptin/iştah üçlüsü yok (T578/T588).
- **K12e/K12f/K12g:** tümör/periferik→hipotalamus YASAK; ifade≠fonksiyon; kayıtlı laktat çalışması tekrar üretilmedi.
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

Bu tur eksene **en yakın moleküler bağlantıyı** üretti: fruktoz→hipotalamik laktat (19523445, kayıtlı) **ve** LDHA↔fruktöz/sorbitol/poliyol (42548485, yeni) — ama **LDHA enzimi hipotalamusta fruktozla ölçülmedi**, ikinci çalışma tümör kompartmanında, ve bileşenler aynı çalışmada birleşmedi (K12g). Kısmi mekanizma parçaları gerçek; merkezi köprü açık kaldı. Dürüst kalibrasyon: başlık 1 hit vardı ama bu kayıtlı bir laktat çalışmasıydı — «0 hit» sanılmadı.
