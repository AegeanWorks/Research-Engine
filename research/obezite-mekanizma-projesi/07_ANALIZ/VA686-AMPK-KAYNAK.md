# VA686 - AMPK kaynakca cesitlendi (376. tur); matris v622

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-53 alt-ajan raporu yeniden dogrulandi; AMPK bagimsiz etki null'u ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA685-kanonik-v610.csv'den sifirdan hesaplandi. AMPK 98-kaynak katmanindaydi. K13: scratch/k13-va686.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42893482 (2026, Adv Sci)** | CBX2 | CaMKK2/AMPK DNL'yi **baskiladi**. |
| **42952933 (2026, Phenomics)** | NNMT | AMPK geri geldi, yag azaldi. |
| **41294864 (2025, Cells)** | AICAR | AMPK **olmadan** etki. |

Sonuç: farklı kaynak **98 → 101**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4475b18ffeFbYe3Djam0gKt2) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki DNL koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/hucre).

## 6. Dürüst kısıt
Genetik ve ilac deneyseldir, oneri degildir; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA685 | VA686 |
|---|---|---|
| Kenar | 6657 | **6666** (+9) |
| Düğüm | 2037 | **2040** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
520 uygulamanin ardindan rule 7, AMPK'i 'her etkinin orta yolu' anlatisindan cikariyor: kromatin ve toksikant cevabinda calisiyor ama AICAR AMPK olmadan da etki ediyor.

## 9. VA44 → VA686 zinciri
VA44-VA685 -> VA686: AMPK kaynaga cikarildi; 98-kaynak katmaninda 6 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va686.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
