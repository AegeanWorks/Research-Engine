# VA636 — GLUT5 kaynakça çeşitlendi (327. tur); matris v572

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-44 alt-ajan raporu yeniden doğrulandı; iki null/karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA635-kanonik-v560.csv'den sıfırdan hesaplandı. GLUT5 89-kaynak katmanındaydı. K13: scratch/k13-va636.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **22827929 (2012, Mol Endocrinol)** | Adiposit | GLUT5 olgun hücrede **yok**. |
| **24918004 (2014, UEG J)** | İnsan intolerans | GLUT5 farkı **yok**. |
| **29669261 (2018, Metabolism)** | ChREBP KO | Yüksek fruktoza rağmen indüksiyon **yok**. |

Sonuç: farklı kaynak **89 → 92**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd635f592ffeunFWWdLjsr1Ixq) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz**, bir **KHK** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/insan/hücre).

## 6. Dürüst kısıt
Hücre ve hayvan modelleri deneyseldir, öneri değil; akış doğrudan ölçülmeyen kayıtlar null tutuldu. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA635 | VA636 |
|---|---|---|
| Kenar | 6058 | **6073** (+15) |
| Düğüm | 1887 | **1890** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
470 uygulamanın ardından rule 7, GLUT5'i 'diyetle artan sabit taşıyıcı' anlatısından çıkarıyor: yağ hücresinde farklılaşmadan sonra kayboluyor, insan intoleransında değişmiyor ve ChREBP olmadan yüksek fruktoza rağmen uyarılamıyor.

## 9. VA44 → VA636 zinciri
VA44–VA635 → **VA636: GLUT5 kaynağa çıkarıldı; 89-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va636.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
