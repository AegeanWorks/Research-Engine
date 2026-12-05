# VA291 — fNIRS kaynakça çeşitlendi (8. tur); matris v227

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; kilo durumu null'u, nörofeedback üstünlüğü null'u ve gida-algı katmanı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA290-kanonik-v215.csv dosyasından sıfırdan hesaplandı. 26-kaynak katmanında **fNIRS** (40 kenar) vardı; hedef fNIRS seçildi (son doğrudan hedef VA275'te 23→26 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va291.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **39418669** (2025, Appl Physiol Nutr Metab) | n=40, keton monoester RCT | BHB arttı, glukoz/dikkat girişimi azaldı; fNIRS nedensel yoğunluğu aracilar; etki **kilo durumundan bağımsız**. |
| **37964437** (2024, Psychol Med) | BED n=72, rtfNIRS-NF RCT | Tıkınırcasına yeme sikligi iyilesti **ama bekleme listesine üstünlük yok**; beyin aktivite degisimleri **sıfıra yakın**; etkiler küçük. |
| **43033711** (2026, Food Chem) | n=36 koku–tuzluluk fNIRS | Karisik koku prefrontal/temporal bölgeleri aktive etti, tek kokudan farkli bağlantıcılık. |

Sonuç: farklı kaynak **26 → 29**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `fNIRS+eating 2025-2026`, `fNIRS+food cue+obesity`, `fNIRS+appetite+no significant`, `NIRS+eating behavior+children` ve genisletilmis `satiety`, `BMI+PFC`, `obesity+cognitive`, `glucose/insulin+brain`, `food intake`, `craving`, `metabolic syndrome`.
- **37964437** nörofeedback'in bekleme listesine üstün olmadığını ve beyin aktivitesinin değişmediğini bildirdi → `MEASUREMENT_ABSENT`.
- **39418669** etkinin kilo durumuna bağlı olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- 42545988, 41498449, 40770924, 41407205, 41386336, 43020207, 42189484, 41495620 zaten grafikte; 42068457 derleme, 42435898 protokol elendi.
- Baskı ÖNCESİ (PMID'siz) 'food intake habits' ve 'hedonic taste' kayıtları elendi.

## 4. Kopru ve sınırlar

- **Kilo durumu null'u:** 39418669 keton etkisinin zayıf/obez fark etmeksizin aynı olduğunu gösterdi → 'obezitede metabolik yanıt farklıdır' beklentisine karşı kayıt.
- **Nörofeedback null'u:** 37964437 davranışsal iyileşme olmasına karşın NF'nin plasebo üstünlüğü olmadığını ve nöral değişimin ~0 olduğunu gösterdi → `MEASUREMENT_ABSENT`; tıkınırcasına yeme/iştah ölçümü → `mek:istah_davranis` köprüsü.
- **Gida algısı:** 43033711 koku kaynaklı tuzluluk artışının kortikal örüntülerini ölçtü → `PARTIAL_MEASUREMENT` (obezite doğrudan ölçülmedi).
- **Beşli açık:** insan PFC/kortikal fNIRS; hipotalamus ve fruktoz ölçülmedi → beş bileşen bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (NF üstünlüğü yok, nöral değişim ~0, kilo durumu null'u) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/hipotalamus yok) |
| Ö4 — PFC/kortikal ölçüm | **Tuttu** (üçü de kortikal yüzey fNIRS) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 12 adayın 12'si EPMC'de doğrulandı; 8'i zaten grafikte, 2'si derleme/protokol, 2'si baskı öncesi nedeniyle elendi |

## 6. Dürüst kısıt

İnsan RCT/kesitsel fNIRS çalışmaları; §A.4 korundu. Keton monoester ve nörofeedback kaynaklarda deneysel uygulamalardır, öneri değil. 43033711 obezite değil tuzluluk algısı ölçtü; merkezi fruktoz iddiası aktarılmadı. Ledger'a yazılmadı.

## 7. Graf ve matris v227

| Ölçü | VA290 | VA291 |
|---|---|---|
| Kenar | 1711 | **1720** (+9) |
| Düğüm | 852 | **855** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 145319.5 > iştah 80674.6 > hipotalamus 65684.4 > leptin 42154.3 > inflamasyon 28756.9 > POMC-AgRP 26407.1.

## 8. AIKit iç-işleyiş bulgusu

124 uygulamanın ardından rule 7, fNIRS için üç katmanı ayırıyor: metabolik iyileşmenin kilo durumundan bağımsızlığı, davranışsal iyileşmeye karşın nörofeedback'de nöral değişimin yokluğu ve gida-algının kortikal örüntüleri. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA291 zinciri

VA44–VA290 → **VA291: fNIRS 26→29 kaynağa çıkarıldı (kilo durumu null'u, NF üstünlüğü/nöral değişim null'u, gida-algı katmanı); 1720 kenar/855 düğüm; matris v227**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va291_fnirs_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
