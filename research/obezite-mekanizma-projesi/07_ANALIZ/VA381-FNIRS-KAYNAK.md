# VA381 — fNIRS kaynakça çeşitlendi (70. tur); matris v317

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; yöntemsel doğrulama, mediatif belirsizlik ve CVR null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA380-kanonik-v305.csv dosyasından sıfırdan hesaplandı. 41-kaynak katmanında **fNIRS** (77 kenar) vardı; hedef fNIRS seçildi (alfabetik ilk; son doğrudan hedef VA363'te 38→41 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va381.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42869198** (2026, NeuroImage) | 10 kişi, eşzamanlı fNIRS/fMRI | HbO/HbR BOLD, CBF, CMRO2 ile uyumlu; HbR ilişkisi yüksek eşleşmede **güçlendi**. |
| **42939307** (2026, Brain Sci) | 15 kişi, HIIE/MICE crossover | Oxy-Hb, BDNF, laktat arttı AMA kesin sonuç **yok** (küçük örnek). |
| **43090839** (2026, J Clin Med) | 35 COPD + 10 kontrol, NIRS CVR | Asetazolamid CVR/CRC'de grup **farkı yok**. |

Sonuç: farklı kaynak **41 → 44**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `fNIRS+food+appetite+prefrontal`, `fNIRS+obesity+children+executive`, `NIRS+metabolic syndrome+brain`; K5 no-difference/not-significant/no-change sorguları.
- **43090839** COPD ve kontrollerde CVR farkı olmadığını verdi → `MEASUREMENT_ABSENT`.
- **42939307** küçük örnek ve çoklu analiz nedeniyle kesin aracılık iddiasından kaçındı → `PARTIAL_MEASUREMENT`.
- **42869198** fNIRS'in hemodinamik/metabolik parametreler için vekil olabileceğini gösterdi → yöntemsel kapsam.
- 42545988, 39277924, 38779512, 42189484, 37982958, 42449279 zaten grafikte; derlemeler/protokoller elendi.

## 4. Kopru ve sınırlar

- **Yöntem:** 42869198 fNIRS kromoforlarını kalibre fMRI akış/metabolizmasına bağladı → CBF/beyin-metabolizma görüntüleme köprüleri.
- **Egzersiz:** 42939307 prefrontal oksijenasyonu, BDNF ve laktatı birlikte ölçtü; nedensel sonuç yok.
- **Damar:** 43090839 NIRS CVR'nin COPD'de değişmediğini kaydetti → CBF köprüsü + null.
- **Beşli açık:** insan kortikal yüzey fNIRS; hipotalamus + fNIRS + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (CVR null'u; mediatif belirsizlik; HbR eşleşme artışı) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — insan prefrontal/kortikal | **Tuttu** (üçü de insan NIRS/fNIRS) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan kortikal spektroskopi çalışmaları; §A.4 korundu. Asetazolamid deneysel uygulamadır, öneri değil; 42939307'nin küçük örneği ve sistemik fNIRS katkıları açıkça belirtildi. Ledger'a yazılmadı.

## 7. Graf ve matris v317

| Ölçü | VA380 | VA381 |
|---|---|---|
| Kenar | 2770 | **2780** (+10) |
| Düğüm | 1122 | **1125** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 230256.3 > iştah 150388.6 > hipotalamus 108673.4 > inflamasyon 56124.8 > leptin 53929.3 > CBF 41990.1.

## 8. AIKit iç-işleyiş bulgusu

214 uygulamanın ardından rule 7, fNIRS'i tek bir 'obezitede azalan prefrontal aktivasyon' anlatısından çıkarıyor: sinyal kalibre fMRI akış/metabolizmasını izliyor, egzersiz sonrası oksijenasyon artışı aracılık iddiasına dönüşmüyor ve COPD'de vasküler reaktivite korunuyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA381 zinciri

VA44–VA380 → **VA381: fNIRS 41→44 kaynağa çıkarıldı (yöntemsel doğrulama, mediatif belirsizlik, CVR null'u; CBF/görüntüleme köprüleri); 2780 kenar/1125 düğüm; matris v317**. 41-kaynak katmanında yalnızca poliyol_yolu kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va381_fnirs_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
