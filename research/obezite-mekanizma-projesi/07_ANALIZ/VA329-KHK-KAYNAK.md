# VA329 — KHK kaynakça çeşitlendi (18. tur); matris v265

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; yaslanma/KHK KO koruması, izoform özgüllüğü ve beslenme durumu ayırımı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA328-kanonik-v253.csv dosyasından sıfırdan hesaplandı. 33-kaynak katmanında **KHK** (52 kenar) vardı; hedef KHK seçildi (alfabetik ilk; son doğrudan hedef VA310'da 30→33 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va329.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **27465991** (2016, Am J Physiol Renal Physiol) | Fare, 2 yıl normal diyet | WT'de yaslanma ile albuminuri/glomerul hasarı; KHK KO **korundu** (eNOS Ser1177 yüksek). |
| **29533924** (2018, J Clin Invest) | Fare, kalıtsal fruktoz intoleransı | Khk yokluğu/inhibisyonu hypoglysemi ve karaciğer/bağırsak hasarını önledi; **KHK-C koruyucu, KHK-A değil**. |
| **41781320** (2026, ACS Chem Biol) | Fare, hiperpolarize ¹³C-fruktoz MRS | Aç/beklemış karaciğerde KHK aracılı F1P üzerinden direkt glukoneogenezi ayırt etti. |

Sonuç: farklı kaynak **33 → 36**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

Yedi ayrı sorgu: `KHK inhibitor+fructose+mice+liver`, `KHK+knockout+not+body weight`, `KHK+human+polymorphism+metabolic`, `KHK-C+mice+HFD+KO`, `KHK-A+fructose+cancer`, `fructokinase deficiency+human`, `KHK inhibitor+randomized trial`.
- **29533924** koruma yalnızca KHK-C izoformunda görüldü → karşı-yön/izoform özgüllüğü.
- **27465991** düşük fruktozlu normal diyette bile KHK KO'nun korunduğunu gösterdi → karşı-yön.
- **41781320** sinyalin beslenme durumuna göre değiştiğini verdi → `TEMPORAL_CONTEXT`.
- 42910225, 43016920, 41555787, 42336330, 41214144, 42178306, 41408829, 40186919, 40358849 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- ** Yaslanma:** 27465991 yaşa bağlı böbrek hasarını 'normal dejenerasyon' yerine metabolik bir süreç olarak sundu → `TEMPORAL_CONTEXT` + fruktoz köprüsü.
- **İzoform:** 29533924 yalnızca KHK-C'nin koruyucu olduğunu gösterdi → `PARTIAL_MEASUREMENT` + fruktoz köprüsü.
- **MRS:** 41781320 KHK'nın F1P üretimini beslenme durumuna göre ölçtü → `TEMPORAL_CONTEXT` + fruktoz köprüsü; yöntemsel, nedensellik kurmaz.
- **Beşli açık:** fare böbrek/karaciğer ve in vivo MRS; hipotalamus + KHK + fruktoz + iştah/leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (izoform özgüllüğü; düşük fruktoz diyette KO koruması) |
| Ö3 — beşli açık | **Tuttu** (merkezi/iştah ölçümü yok) |
| Ö4 — karaciğer/bağırsak/böbrek | **Tuttu** (böbrek, karaciğer/bağırsak, karaciğer MRS) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 9'u zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare modelleri ve in vivo MRS; §A.4 korundu. Genetic KO ve farmakolojik inhibitörler deneysel uygulamalardır, öneri değil; MRS gözlemsel ölçümdür. Ledger'a yazılmadı.

## 7. Graf ve matris v265

| Ölçü | VA328 | VA329 |
|---|---|---|
| Kenar | 2124 | **2137** (+13) |
| Düğüm | 966 | **969** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 176110.1 > iştah 109932.0 > hipotalamus 82826.9 > leptin 47263.1 > inflamasyon 37663.6 > POMC-AgRP 29798.6.

## 8. AIKit iç-işleyiş bulgusu

162 uygulamanın ardından rule 7, KHK'yi tek bir 'fruktoz hasarını başlatan enzim' anlatısından çıkarıyor: yaşlanan böbrekte KO koruyor, HFI'de yalnızca C izoformu kurtarıyor ve MRS sinyali açlık durumuna göre değişiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA329 zinciri

VA44–VA328 → **VA329: KHK 33→36 kaynağa çıkarıldı (yaslanma KO koruması, izoform özgüllüğü, MRS beslenme durumu; fruktoz/TEMPORAL_CONTEXT); 2137 kenar/969 düğüm; matris v265**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va329_khk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
