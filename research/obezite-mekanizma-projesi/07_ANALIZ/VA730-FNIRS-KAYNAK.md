# TRIAD_EVIDENCE; rule 7 application 564: fNIRS 105 -> 108 sources; 40938516 better performance with lower PFC oxygenation; 42339452 null reaction time and fitness-specific HbO2 - VA730 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA730 - fNIRS kaynakca cesitlendi (410. tur); matris v666

## 1. Denetim ve hedef seçimi
Denetim VA729-kanonik-v654.csv'den sifirdan hesaplandi. fNIRS 105-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va730.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41519701 (2026, BMC Pediatr)** | Futbol | PFC **artti**. |
| **40938516 (2025, Ann NY Acad Sci)** | Müzik | Daha iyi performans, **düşük** O2Hb. |
| **42339452 (2024, Front Cogn)** | Oturma | RT **null**, HbO2 sadece aktifte. |

Sonuç: farklı kaynak **105 → 108**; 6 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd36b83c6ffeUFat8MxPsPYpQh) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Kopru yok; yem/iştah dogrudan olculmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Egzersiz/biliş odaklı insan calismalari, metabolik ilgi dolaylidir; oneri degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA729 | VA730 |
|---|---|---|
| Kenar | 7147 | **7153** (+6) |
| Düğüm | 2169 | **2172** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; none supported

## 9. VA44 → VA730 zinciri
VA44-VA729 -> VA730: fNIRS kaynaga cikarildi; 105-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va730.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
