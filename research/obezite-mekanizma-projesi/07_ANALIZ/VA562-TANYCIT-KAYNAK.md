# VA562 — tanycit kaynakça çeşitlendi (249. tur); matris v498

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-31 alt-ajan raporu yeniden doğrulandı; tanycit null'u ve mek:glukoz köprüsünün grafiğe eklenmemesi ayrı tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA561-kanonik-v486.csv'den sıfırdan hesaplandı. tanycit 75-kaynak katmanındaydı. K13: scratch/k13-va562.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **21987367 (2012, Glia)** | Glukoz + Cx43 | Hücre içi Ca arttı. |
| **23649873 (2013, J Comp Neurol)** | CVO bariyer | Tanycit benzeri hücreler bariyer kurdu. |
| **34058263 (2021, Neurosci Res)** | Leptin | Astrosit çoğaldı, tanycit **sessiz**. |

Sonuç: farklı kaynak **76 → 79**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6c2818affeXX2Nr0sQsow5Ln) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus**, **BBB/CVO**, **leptin/astrosit** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (hücre/fare).

## 6. Dürüst kısıt
Kültür ve fare modelleri deneyseldir, öneri değil; grafiğe yeni düğüm eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA561 | VA562 |
|---|---|---|
| Kenar | 5186 | **5198** (+12) |
| Düğüm | 1665 | **1668** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
396 uygulamanın ardından rule 7, tanycit'i 'leptin taşıyıcısı' anlatısından çıkarıyor: glukoz ATP sinyaliyle çalışıyor, CVO'larda bariyer kuruyor ve leptin tanycit benzeri hücreleri etkilemeden astrosit benzeri olanları çoğaltıyor.

## 9. VA44 → VA562 zinciri
VA44–VA561 → **VA562: tanycit kaynağa çıkarıldı; 75-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va562.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
