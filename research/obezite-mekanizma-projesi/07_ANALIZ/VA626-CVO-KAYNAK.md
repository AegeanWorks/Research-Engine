# VA626 — CVO kaynakça çeşitlendi (317. tur); matris v562

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-42 alt-ajan raporu yeniden doğrulandı; beyin geçişi null'u ve tansiyon null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA625-kanonik-v550.csv'den sıfırdan hesaplandı. CVO 87-kaynak katmanındaydı. K13: scratch/k13-va626.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40830598 (2025, Nat Metab)** | GLP1R/GIPR prob | CVO ötesine **geçmedi**. |
| **40089597 (2025, Sci Rep)** | Perinatal tuz | Tuz iştahı arttı, tansiyon **null**. |
| **41055205 (2025, eLife)** | DVC atlas | AP'de LepR+ hücre. |

Sonuç: farklı kaynak **89 → 92**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd64abdadffesdpkWS2atI73A5) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**BBB**, **hipotalamus**, **leptin**, **iştah** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan/çoğu tür).

## 6. Dürüst kısıt
Boya prob ve atlas deneyseldir, öneri değil; susuzluk düğümü grafiğe eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA625 | VA626 |
|---|---|---|
| Kenar | 5936 | **5951** (+15) |
| Düğüm | 1857 | **1860** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
460 uygulamanın ardından rule 7, CVO'yu 'ilaçların beyne giriş kapısı' anlatısından çıkarıyor: prob yalnızca CVO'yu işaretliyor, erken tuz maruziyeti iştahı programlayıp tansiyonu değiştirmiyor ve area postrema leptini algılayan hücreleri barındırıyor.

## 9. VA44 → VA626 zinciri
VA44–VA625 → **VA626: CVO kaynağa çıkarıldı; 87-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va626.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
