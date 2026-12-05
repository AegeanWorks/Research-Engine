# VA275 — fNIRS kaynakça çeşitlendi (7. tur); matris v211

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; yöntem ihtiyatı, karşı-yön ve duygusal valans ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA274-kanonik-v199.csv dosyasından sıfırdan hesaplandı. 23 kaynaklı mek grubunda **fNIRS** (34 kenar) vardı; hedef fNIRS seçildi (son doğrudan hedef VA268). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va275.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **38779512** (2024, Front Neurosci) | İnsan n=15, aç/glukoz yüklenmesi | Taşınabilir fNIRS PFC aktivitesi kan glukozuyla **r=0.995** (p<0.000) ilişkili; 10 özellik + PCA/KNN. |
| **37633356** (2023, Brain Res) | İnsan n=64, RCT crossover | 10 g palatinoz, glukozdan **daha kısa** DVT tepki süresi verdi; fNIRS serebral kan akımı ölçüldü. |
| **41386336** (2026, Appetite) | İnsan n=21, lezzetli/lezzetsiz yemek | Sol DLPFC duygusal valansı izledi; pozitif/negatif valans **ayrı altbölgelerde** kodlandı. |

Sonuç: farklı kaynak **23 → 26**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `fNIRS+food+eating`, `fNIRS+appetite+elderly`, `fNIRS+obesity+PFC`, `near-infrared+eating+obesity`, `fNIRS+craving/food addiction`, `fNIRS+BMI+eating`, `fNIRS+glucose/insulin+brain`, `fNIRS+no significant+food` ve `fNIRS+did not+prefrontal`.
- **42068457** sistematik derleme — birincil kaynak değil, elendi.
- **42435898** şiddetli obezite + yeme bağımlılığında fNIRS nörofeedback **protokolü** — sonuç verisi yok, elendi.
- `doi 10.64898/...` baskı ÖNCESİ — elendi.
- 42545988, 42189484, 40770924, 36995567, 33375315 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Yöntem ihtiyatı:** 38779512 n=15'lik kesif örnekte özellik seçimi sonrası olağanüstü yüksek r bildirdi → `PARTIAL_MEASUREMENT`; tek başına doğrulama sayılmadı.
- **Karşı-yön:** 37633356 yavaş salınan palatinozun hızlı glukozu bilişsel/serebral kan akımı açısından geride bırakmadığını gösterdi → basit 'glukoz yuklemesi iyileştirir' anlatısına karşı kayıt; `mek:CBF` köprüsü.
- **Valans ayrımı:** 41386336 pozitif ve negatif duygusal valansın aynı yoğunlukta değil **farklı DLPFC altbölgelerinde** kodlandığını gösterdi → `mek:istah_davranis` köprüsü.
- **Beşli açık:** üçü de kortikal fNIRS; fNIRS hipotalamusu görmez. İnsan + hipotalamus + fNIRS + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Kısmen tuttu** (38779512 yöntem ihtiyatı; 37633356 palatinoz karşı-yönü; kesif bir 'sinyal değişmedi' sonucu bulunamadı) |
| Ö3 — beşli açık | **Tuttu** (tümü kortikal) |
| Ö4 — PFC/kortikal ölçüm | **Tuttu** (CBF ve iştah köprüleri ölçüme dayalı) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 8 adayın 8'i EPMC'de doğrulandı; 5'i zaten grafikte, 2'si derleme/protokol, 1'i baskı öncesi nedeniyle elendi |

## 6. Dürüst kısıt

İnsan kortikal çalışmaları; glukoz/palatinoz ve yemek valansı, fruktoz değil. §A.4 korundu. 38779512'nin r=0.995 değeri kesif örnek ve özellik seçimi bağlamında yorumlandı; bağımsız bir CGM doğrulaması değil. Ledger'a yazılmadı.

## 7. Graf ve matris v211

| Ölçü | VA274 | VA275 |
|---|---|---|
| Kenar | 1546 | **1554** (+8) |
| Düğüm | 804 | **807** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 136930.4 > iştah 71436.7 > hipotalamus 58317.6 > leptin 37532.4 > POMC-AgRP 24957.5 > inflamasyon 23119.6.

## 8. AIKit iç-işleyiş bulgusu

108 uygulamanın ardından rule 7, fNIRS için üç katmanı ayırıyor: taşınabilir cihazın metabolik sinyali yakalaması (ama kesif örnekte), yavaş şekerin hızlı şekeri yenmesi ve yemek valansının ayrı prefrontal devrelerde kodlanması. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA275 zinciri

VA44–VA274 → **VA275: fNIRS 23→26 kaynağa çıkarıldı (yöntem ihtiyatı, palatinoz karşı-yönü, DLPFC valans ayrımı; CBF/iştah köprüleri); 1554 kenar/807 düğüm; matris v211**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va275_fnirs_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
