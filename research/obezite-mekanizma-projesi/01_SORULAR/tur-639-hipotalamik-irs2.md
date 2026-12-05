# Tur 639 — Hipotalamik IRS2: fruktoz+IRS2 boş, ama IRS2↔leptin/iştah aynı çalışmada (İddia 2567–2571)

`#IRS2` `#LepRb` `#POMC` `#FoxO1` `#bosluk` `#kismi-mekanizma`

**Tarih:** 2026-11-22
**K13 ÖN-KAYIT:** [`scratch/k13-t639.md`](../scratch/k13-t639.md) — **arama ÖNCESİ yazıldı** (disiplin korundu; T636–T638 dersiyle anahtarlar küçük harfe normalize edildi).
**Kapsam:** Ledger'da `IRS2` **0 atıf** (IRS1 2 yan geçiş, CaMKII zaten kapsanmış — ayrı moleküller, K12g). IRS2, LepRb/POMC nöronlarında insülin/leptin sinyal adaptörü.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK (komşulardaki leptin infüzyonu kaynak künyesi).

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2567–2571 (5) | 4 (2567/2568/2569/2571) | 0 — **fruktoz×hipotalamus×IRS2 boş; IRS2↔leptin ise aynı çalışmada var** | 0 (Ö1 boşluk, Ö2 kısmi pozitif, Ö3 doğru) |

## §1 — K13 sonucu

| Ön-Kayıt | Beklenen | Gerçekleşen | Sonuç |
|---|---|---|---|
| **Ö1** | Hipotalamik IRS2 fruktozla değişir mi? | **Boşluk:** başlık **0 hit**; geniş 209 hit prefrontal/VDR/ghrelin derlemeleri | ✅ **Tuttu (boşluk)** |
| **Ö2** | IRS2 manipülasyonu iştah/leptini değiştirir mi? | **Kısmi POZİTİF:** 26628674 + 22560222 — IRS2×leptin×yem aynı çalışmada, ama **fruktoz yok** | ✅ **Tuttu (kısmi)** |
| **Ö3** | İnsan üçlüsü | **Doğru:** T578/T588 açık | ✅ **Tuttu** |

## §2 — Kanallar ve komşular

- `TITLE_ABS:fructose AND TITLE_ABS:hypothalamus AND TITLE_ABS:(IRS2 OR "insulin receptor substrate 2")` → **0 hit** (başarılı sorgu); geniş `fructose AND hypothalamus AND (IRS2 OR Irs2 ...)` → 209 hit: prefrontal korteks aminoasit-glukoz (42228217), VDR/sirkadiyen (41977424), ghrelin (41303478) — **fruktoz+hipotalamus+IRS2 ölçümü yok**.
- Manipülasyon → 771 hit; odaklı `TITLE:IRS2 AND (hypothalamus OR POMC OR AgRP OR obesity OR "food intake")` → 73: **26628674** (IRS2×leptin×yem), **22560222** (IRS2-LepRb→FoxO1), 24567904 (Irs2/Irs4 sinerji), 34440853 (IRS2 KO hipotalamik anti-inflamatuar) — **fruktoz yüklemeli IRS2 manipülasyonu yok**.
- **26628674** (2016, **yeni**, D2/E2, fare): **IRS2 = 3 ana leptin reseptör sinyal yolundan biri**; beyin_geneli (Nestin-cre) veya **POMC-nöron** IRS2 inaktivasyonu → leptin infüzyonunun MAP/HR ve **yem alımı** (kontrolarda %31↓) etkileri değişiyor; IRS2/POMC-cre ağırlık/yem benzer ama MAP/HR↑; IRS2/Nestin-cre ağır + hafif hiperfajik. ✅ **IRS2×leptin×yem alımı aynı çalışmada** (Ö2 kısmi pozitif). ⚠ **Fruktoz ölçülmedi**, insan değil; leptin infüzyonu öneri değil (§A.4).
- **22560222** (2012, **yeni**, D2/E2, fare): **LepRb nöronlarında IRS2** silinmesi → obezite/glukoz intoleransı/insülin direnci; **insulinstimülü FoxO1 nükleer dışlanması↓**; FoxO1 delesyonu energy/glucose/ARC gen ifadesini normalize ediyor; **leptin aksiyonu değişmedi**. ✅ IRS2→FoxO1→enerji dengesi. ⚠ **Fruktoz ölçülmedi**, hipotalamus/ARC bağlamı var ama «hypothalamus» kelimesi abstract'da yok (ARC = hipotalamik).
- ⚠ K12e/K12f/K12g: fare→insan YASAK; ifade≠fonksiyon; IRS1/InsR/Akt genel katmanı aktarılmaz; **farklı çalışmalardan fruktoz ve IRS2↔leptin birleştirilemez** (K12g).

## §3 — Hüküm ve kalibrasyon

- **Ö1 boşluk:** fruktoz→hipotalamik IRS2 birincil ölçümü yok.
- **Ö2 kısmi pozitif:** IRS2 manipülasyonu leptin/yem alımı etkilerini değiştiriyor (aynı çalışmada) — **fruktoz maruziyeti olmadan**.
- **Ö3 doğru:** insan fruktoz+hipotalamik IRS2+leptin/iştah üçlüsü yok (T578/T588).
- H03/Z4 korundu; diğer borçlar değişmedi. §A.4: öneri YOK.

## §4 — Ders

Bu turda **IRS2↔leptin↔yem alımı aynı çalışmada ölçüldü** — yani mekanizmanın bir parçası gerçek. Ama **fruktoz maruziyeti yok**; T637 LXR kısmi köprüsüyle birleştirilemez (K12g). «Fruktoz hipotalamik IRS2'yi etkiler» iddiası hâlâ kanıtsız; merkezi üçlü açık.
