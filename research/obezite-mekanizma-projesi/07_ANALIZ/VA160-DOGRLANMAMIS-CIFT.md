# VA160 — Dördüncü keşif kuralı: doğrulanmamış ilişki çiftleri; matris v96

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; kuralın bayrağı temizlenebilir olmalı.

## 1. Yeni kural

VA159'da üçüncü kuralın sabit noktaya ulaştığı kaydedilmişti: bayrağı (`FULLTEXT_VERIFIED` yokluğu) eklediğimiz kenar tipleri temizleyemez. VA160'da bu hatayı düzeltan bir kural tanımlandı:

> **Aralarında yalnızca `HYPOTHESIS_LINK` veya `PREPRINT_MECHANISM` kenarı bulunan düğüm çiftleri.**

Denetim **16 doğrulanmamış çift** buldu. En merkezi olanı `PMID:31540873 ↔ mek:fruktoz` (ve aynı kaydın `mek:istah_davranis` ile çifti) seçildi.

## 2. Doğrulama

**PMID 31540873** ("U.S. obesity as delayed effect of excess sugar", 2020) EPMC core abstract ile doğrulandı. Bu bir hipotez değil, **yıllık ABD şeker tüketimi verisiyle kurulan nicel bir model**: 1970–80'lerde çocuklukta alınan ek şeker kalorilerinin 1990 sonrası yetişkin obezitesinde **gecikmeli** artışı, yaş gradyanını ve çocukluk eğilimlerini üç ayrı veri özelliğinde yeniden üretiyor.

Böylece:

- `HYPOTHESIS_LINK` kenarları **korundu** (model hâlâ bir açıklama önerisi),
- yanlarına `EVIDENCE_LINK` ve `TEMPORAL_CONTEXT` kenarları eklendi,
- **doğrulanmamış çift sayısı 16 → 14'e indi** — yani kuralın bayrağı gerçekten temizlendi (`predicate_clearable=1`).

Bu, VA159'daki sabit noktaya doğrudan çözüm: sonsuz bir görevde durma ölçütü, görevin kendi işlemleriyle değişebilir olmalı.

## 3. Popülasyon düzeyinde zaman penceresi

31540873'ün bulgusu VA109/VA110'daki zaman penceresi kuralının **popülasyon düzeyindeki karşılığı**: etki, maruziyetten hemen sonra değil yıllar sonra görünüyor. Daha önce bu kural bireysel örnekleme penceresi (1h vs 24h) ve hücre içi sinyal fazları (0/30/180 dk, VA157) olarak görülmüştü.

## 4. Graf ve matris v96

| Ölçü | VA159 | VA160 |
|---|---|---|
| Kenar | 881 | **885** (+4) |
| Düğüm | 446 | 446 |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 46675.6 > iştah 23372.4 > hipotalamus 17512.0 > leptin 16910.9 > POMC-AgRP 12486.5 > inflamasyon 8247.8.

## 5. Dürüst kısıt

- 31540873 ekolojik/aggregate veri modeli; bireysel nedensellik kanıtı değil.
- 14 doğrulanmamış çift kalıyor; çoğu preprint kaynaklı.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

Dördüncü kural, üçüncüsünün başarısız olduğu yerde çalışıyor: ölçüt, eklenen kanıt tipiyle doğrudan ilişkili. Bu, ortaya iyi bir meta-kural çıkarıyor: **bir keşif kuralı, kendi uygulamasıyla falsifiye edilebilir olmalıdır**; aksi hâlde sonsuz bir görevde kalıcı ama anlamsız bir bayrak üretir.

## 7. VA44 → VA160 zinciri

VA44–VA159 → **VA160: doğrulanmamış-çift kuralı tanıtıldı ve ilk uygulamada 16→14 çift temizlendi; 31540873 gecikmeli şeker-obezite modeli eklendi; 885 kenar/446 düğüm; matris v96**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va160_dogrulanmamis_cift.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
