# VA539 — fNIRS kaynakça çeşitlendi (228. tur); matris v475

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-28 alt-ajan raporu yeniden doğrulandı; cisimleşmiş tercih karşı-yönü ve bilişsel null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA538-kanonik-v463.csv'den sıfırdan hesaplandı. fNIRS 71-kaynak katmanındaydı. K13: scratch/k13-va539.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37572136 (2023, J Gastroenterol)** | Yağlı gıda | Tercih azaldı, PFC arttı. |
| **37107835 (2023, IJERPH)** | T2D egzersiz | Oksijenasyon düştü, bellek **null**. |
| **42111658 (2026, Front Behav Neurosci)** | Ekşi tat + Stroop | DLPFC arttı, girişim **null**. |

Sonuç: farklı kaynak **71 → 74**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6e2b747ffeae50Lgrbe8xtoI) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**gıda-cue/iştah** ve **CBF** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Görüntü ve tat uyarıları deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA538 | VA539 |
|---|---|---|
| Kenar | 4901 | **4913** (+12) |
| Düğüm | 1596 | **1599** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
372 uygulamanın ardından rule 7, fNIRS'i 'iştahın kortikal yansıması' anlatısından çıkarıyor: yağlı gıda tercihi düşerken yanıt artıyor, egzersiz oksijenasyonu düşürüyor ve tat uyarısı çatışma kontrolünü değiştirmeden DLPFC'yi yakıyor.

## 9. VA44 → VA539 zinciri
VA44–VA538 → **VA539: fNIRS kaynağa çıkarıldı; 71-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va539.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
