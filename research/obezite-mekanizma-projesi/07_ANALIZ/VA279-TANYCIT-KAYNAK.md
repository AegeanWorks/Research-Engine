# VA279 — Tanycit kaynakça çeşitlendi (3. tur); matris v215

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; metabolik duruma bağımlılık, FGFR1 morfolojisi ve G6pt/iştah koprusti ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA278-kanonik-v203.csv dosyasından sıfırdan hesaplandı. 24-kaynak katmanında **tanycit** (35 kenar) ve kısa zincirli yağ asidi kaldı; hedef tanycit seçildi (son doğrudan hedef VA260). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va279.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42350670** (2026, Diabetologia) | İnsan pankreas adacığı + fare tanycit GLP-1R KD | Liraglutide'nin insulin salgilama etkisi normal koşulda **tanycit aracili hipotalamik erisime bağlı**; 12 haftalık HFD'de doğrudan adacık etkisi tanycit'ten **bağımsız** geri geldi. |
| **39087621** (2024, Eur J Neurosci) | Fare Fgfr1 cKO, HFD/NFD | Kısa β tanycit ve bozulmuş glukoz toleransı **ama ek kilo alımı yok**; FGF21/FGF2 tanycit proliferasyonunu uyarır. |
| **38641253** (2024) | Fare tanycit G6pt knockdown (AAV-shG6PT) | Kilo, WAT, lipogenez genleri, yemek alımı, ARC c-Fos ve **Npy mRNA azaldı**; tanycitler hipoglisemide G6Pase sistemiyle glukoz salgılıyor. |

Sonuç: farklı kaynak **24 → 27**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `tanycyte+obesity 2024-2026`, `tanycyte+leptin+median eminence`, `tanycyte+glucose sensing`, `tanycyte+GLP-1+food intake`, `tanycyte+not+body weight`, `tanycyte ablation+no effect`, `tanycyte+sex differences`, `tanycyte+human+appetite`.
- **42350670** HFD sonrası tanycit GLP-1R'in gerekmediğini gösterdi → `MEASUREMENT_ABSENT` (duruma bağlı).
- **39087621** glukoz toleransı bozulurken kilo artışı olmadığını kaydetti → ters yön.
- Baskı ÖNCESI (PMID'siz) 'tanycytic ciliary calcium' ve 'annexinA1 EV' kayıtları elendi.
- 41807678, 40316705, 39047908, 32173924, 41945430, 36949050, 35198055 zaten grafikte.

## 4. Kopru ve sınırlar

- **Duruma bağımlılık:** 42350670 aynı tanycit yolunun sağlıklıda gerekli, obezitede gereksiz olabileceğini gösterdi → tek yönlü 'tanycit her zaman şart' anlatısı kırıldı.
- **FGF21 köprüsü:** 39087621 FGFR1'in tanycit morfolojisini belirlediğini ve FGF21/FGF2'nin proliferasyonu uyardığını bildirdi → `mek:FGF21` köprüsü; ek kilo alımı olmaması ayrı kayıt.
- **Merkezi iştah köprüleri:** 38641253 doğrudan hipotalamik tanycitte G6pt'yi baskılayıp yemek alımı, c-Fos ve Npy'yi ölçtü → `mek:G6PC`, `mek:istah_davranis` ve `mek:POMC-AgRP` köprüleri.
- **Beşli açık:** tanycit hipotalamusun median eminensinde; ölçümler glukoz/GLP-1/G6P. Fruktoz ölçülmedi → insan + hipotalamus + tanycit + fruktoz + iştah/leptin beşlisi açık (K12e korundu).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (42350670 HFD'de gereksiz; 39087621 kilo alımı yok) |
| Ö3 — beşli açık | **Tuttu** (fruktoz ölçümü yok) |
| Ö4 — fare/median eminens | **Tuttu** (tümü hipotalamik tanycit; insan adacık kısmı hariç) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 7'si zaten grafikte, 2'si baskı öncesi nedeniyle elendi |

## 6. Dürüst kısıt

Fare merkezi manipülasyonlar ve insan adacık deneyleri; §A.4 korundu. Liraglutide/ketojenik koşullar kaynaklarda deneysel/ilgisel bağlamdır, öneri değil. Tanycit hipotalamik olsa da fruktoz bu kayıtların hiçbirinde ölçülmedi; merkezi fruktoz iddiası aktarılmadı. Ledger'a yazılmadı.

## 7. Graf ve matris v215

| Ölçü | VA278 | VA279 |
|---|---|---|
| Kenar | 1581 | **1592** (+11) |
| Düğüm | 816 | **819** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 140064.7 > iştah 73980.0 > hipotalamus 59308.0 > leptin 38549.2 > POMC-AgRP 25459.7 > inflamasyon 23940.2.

## 8. AIKit iç-işleyiş bulgusu

112 uygulamanın ardından rule 7, tanyciti tek bir 'hipotalamik besin sensörü' anlatısından çıkarıyor: GLP-1R katkısı metabolik duruma göre değişiyor, FGFR1 morfolojiyi kuruyor ama kilo artışını belirlemiyor ve G6pt baskısı doğrudan iştah/Npy devresini değiştiriyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA279 zinciri

VA44–VA278 → **VA279: tanycit 24→27 kaynağa çıkarıldı (duruma bağlı GLP-1R, FGFR1/FGF21 morfolojisi, G6pt→G6PC/iştah/POMC-AgRP köprüleri); 1592 kenar/819 düğüm; matris v215**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va279_tanycit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
