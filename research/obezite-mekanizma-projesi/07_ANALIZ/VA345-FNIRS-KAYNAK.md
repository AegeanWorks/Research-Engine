# VA345 — fNIRS kaynakça çeşitlendi (34. tur); matris v281

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; strateji karşı-yönü, eşit yoğunluk farkı ve cinsiyet null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA344-kanonik-v269.csv dosyasından sıfırdan hesaplandı. 35-kaynak katmanında **fNIRS** (63 kenar) vardı; hedef fNIRS seçildi (alfabetik ilk; son doğrudan hedef VA327'de 32→35 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va345.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **38021247** (2023, Front Hum Neurosci) | BED + fazla kilolu/obez, EEG/rtfNIRS-GD | “Imagination/Behavior/Thought” başarıyı artırdı; **“Concentration” öznel başarıyı azalttı**. |
| **43069238** (2026, NPJ Sci Food) | Üç tanen, eşit astringency + EEG/fNIRS | Eşit yoğunlukta **farklı** beyin yanıtı; ventromedial PFC kanal 6'da oksijenasyon. |
| **42449279** (2026, BMC Psychiatry) | tPBM RCT, yetişkin ADHD | Prefrontal oksijenasyon/doğru reddetme arttı **AMA** cinsiyet farkı yok. |

Sonuç: farklı kaynak **35 → 38**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `fNIRS+food cue+prefrontal+obesity`, `fNIRS+eating+appetite+human`, `fNIRS+not+prefrontal+food+response`.
- **38021247** “Concentration” stratejisinin öznel başarıyı azalttığını verdi → karşı-yön.
- **43069238** eşit duyusal yoğunlukta farklı kortikal yanıt gösterdi → karşı-yön.
- **42449279** cinsiyet farkı olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- 42018158, 41498449, 34215149, 33371197, 31798434, 42545988, 42189484, 37512521 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Yeme ipucu:** 38021247 zihinsel stratejilerin nöral geri bildirim başarısını belirlediğini gösterdi → `mek:istah_davranis`, `mek:fMRI_food_cue` köprüleri.
- **Tat:** 43069238 aynı algısal yoğunluğun farklı prefrontal sinyaller ürettiğini verdi → `PARTIAL_MEASUREMENT` + bölge özgüllüğü.
- **Cinsiyet null'u:** 42449279 fNIRS oksijenasyonunu artırırken cinsiyet farkı bulmadı → `MEASUREMENT_ABSENT`.
- **Beşli açık:** insan prefrontal fNIRS; hipotalamus derin yapı, fruktoz/leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (Concentration olumsuz; eşit yoğunluk farkı; cinsiyet null'u) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — prefrontal/kortikal | **Tuttu** (üçü de insan fNIRS) |
| En çok yanlış çıkmasını beklediğim Ö1 | **Kısmen yanlış** — dar literatüre karşın üç birincil bulundu |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan fNIRS çalışmaları; §A.4 korundu. Neurofeedback, tDCS/tPBM ve tanen tadımı deneysel protokollerdir, öneri değil; 42449279 ADHD çalışmasıdır, obezite iddiası taşımaz. Ledger'a yazılmadı.

## 7. Graf ve matris v281

| Ölçü | VA344 | VA345 |
|---|---|---|
| Kenar | 2317 | **2326** (+9) |
| Düğüm | 1014 | **1017** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 192037.5 > iştah 120498.1 > hipotalamus 92997.3 > leptin 49642.4 > inflamasyon 43315.7 > CBF 33438.0.

## 8. AIKit iç-işleyiş bulgusu

178 uygulamanın ardından rule 7, fNIRS'u tek bir 'prefrontal kontrol' anlatısından çıkarıyor: odaklanma stratejisi geri bildirimde işe yaramıyor, eşit tat yoğunluğu farklı sinyal veriyor ve oksijenasyon artışı cinsiyet farkı göstermiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA345 zinciri

VA44–VA344 → **VA345: fNIRS 35→38 kaynağa çıkarıldı (strateji karşı-yönü, tat özgüllüğü, cinsiyet null'u; iştah/fMRI köprüleri); 2326 kenar/1017 düğüm; matris v281**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va345_fnirs_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
