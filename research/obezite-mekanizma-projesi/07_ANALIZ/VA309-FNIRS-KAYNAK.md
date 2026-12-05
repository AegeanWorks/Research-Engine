# VA309 — fNIRS kaynakça çeşitlendi (9. tur); matris v245

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; zayıflatılmış gida yanıtı, WM null'u ve marjinal beslenme ilişkisi ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA308-kanonik-v233.csv dosyasından sıfırdan hesaplandı. 29-kaynak katmanında **fNIRS** (48 kenar) vardı; hedef fNIRS seçildi (son doğrudan hedef VA291'de 26→29 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va309.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **37982958** (2023, Eat Weight Disord) | Sağlıklı + overweight/obese, gida videosu | Gida uyaranları yürütücü PFC aktivasyonunu **azalttı**; overweight/obese grupta bastırma daha **zayıf** kaldı. |
| **39271707** (2024, NPJ Sci Food) | n=60 ergen, nitrat+kahvalti RCT | WM tüm kollarda iyilesti, **müdahale etkisi yok**; oksijenli Hb kahvalti bileşimine göre değişti. |
| **42454307** (2026, Front Public Health) | n=127 yasli, fNIRS+beslenme | Oxy-Hb kanalları MoCA-J modelini iyilestirdi; yag alimi **marjinal** negatif, protein kütlesi pozitif. |

Sonuç: farklı kaynak **29 → 32**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `fNIRS+food+eating+prefrontal`, `fNIRS+appetite+obesity`, `fNIRS+eating+no significant`, `fNIRS+satiation+food intake`, `NIRS+postprandial+appetite`, `fNIRS+BMI+children+food`, `fNIRS+obesity+inhibitory control`, `NIRS+weight loss+prefrontal+food`.
- **37982958** obezitede bastırma yanıtının zayıf olduğunu bildirdi → `MEASUREMENT_ABSENT`.
- **39271707** çalışma bellek üzerinde müdahale etkisi olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- 42545988, 42189484, 42018158, 41498449, 41407205, 41386336, 43027547, 40770924 zaten grafikte; 42435898/41209402 protokol, 42068457 derleme elendi.

## 4. Kopru ve sınırlar

- **Zayıflatılmış yanıt:** 37982958 gida uyaranlarına PFC yanıtının obezitede daha az bastırıldığını gösterdi → `mek:istah_davranis` köprüsü; `MEASUREMENT_ABSENT` ile kaydedildi.
- **Hemodinamik≠biliş:** 39271707 oksijenli Hb değişirken WM'de müdahale etkisi olmadığını gösterdi → `mek:CBF` köprüsü + `MEASUREMENT_ABSENT`.
- **Beslenme:** 42454307 yag alimi/MoCA-J ilişkisinin yalnızca marjinal olduğunu kaydetti → `mek:CBF` köprüsü; `PARTIAL_MEASUREMENT`.
- **Beşli açık:** insan PFC yüzey fNIRS; hipotalamus ve fruktoz ölçülmedi → beş bileşen bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (zayıf baskı, WM null'u, marjinal beslenme) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/hipotalamus yok) |
| Ö4 — PFC/kortikal ölçüm | **Tuttu** (üçü de prefrontal fNIRS) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 12 adayın 12'si EPMC'de doğrulandı; 10'u zaten grafikte, 2'si protokol/derleme elendi |

## 6. Dürüst kısıt

İnsan fNIRS çalışmaları (kohort/RCT); §A.4 korundu. Nitratlı içecek ve kahvalti kaynakta deneysel protokoldür, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v245

| Ölçü | VA308 | VA309 |
|---|---|---|
| Kenar | 1912 | **1923** (+11) |
| Düğüm | 906 | **909** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 158060.8 > iştah 94999.0 > hipotalamus 73795.9 > leptin 44324.8 > inflamasyon 32838.0 > POMC-AgRP 27722.8.

## 8. AIKit iç-işleyiş bulgusu

142 uygulamanın ardından rule 7, fNIRS için üç katmanı ayırıyor: gida uyaranına PFC baskısının obezitede zayıflaması, hemodinamik değişime karşın bilişsel etkinin yokluğu ve beslenme belirteçlerinin yalnızca marjinal ilişkisi. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA309 zinciri

VA44–VA308 → **VA309: fNIRS 29→32 kaynağa çıkarıldı (zayıf gida baskısı, WM null'u, marjinal beslenme; iştah/CBF köprüleri); 1923 kenar/909 düğüm; matris v245**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va309_fnirs_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
