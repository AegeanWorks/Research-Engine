# TRIAD_EVIDENCE; rule 7 application 567: tanycit 107 -> 110 sources; 23524969 astrocytic D2 contribution refuted; 23804023 beta tanycyte and parenchyma null - VA739 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA739 - tanycit kaynakca cesitlendi (413. tur); matris v675

## 1. Denetim ve hedef seçimi
Denetim VA738-kanonik-v663.csv'den sifirdan hesaplandi. tanycit 107-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va739.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **23524969 (2013, JCI)** | D2 KO | Astrosit **değil**, tanycit. |
| **28883467 (2017, Nat Commun)** | Ga q/11 | HPT yaniti **artti**. |
| **23804023 (2013, Nat Commun)** | Alfa tanycit | Beta **nörosferik degil**. |

Sonuç: farklı kaynak **108 → 111**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd33e36a3ffe7Jf03ozMbYnx4k) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Uc hipotalamus, bir astrosit koprusu; BBB/CVO/leptin koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan deneyseldir, oneri degildir; median eminence damarlari BBB kaniti degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA738 | VA739 |
|---|---|---|
| Kenar | 7245 | **7255** (+10) |
| Düğüm | 2196 | **2199** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; all -> hypothalamus; 23804023 -> astrocyte

## 9. VA44 → VA739 zinciri
VA44-VA738 -> VA739: tanycit kaynaga cikarildi; 107-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va739.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
