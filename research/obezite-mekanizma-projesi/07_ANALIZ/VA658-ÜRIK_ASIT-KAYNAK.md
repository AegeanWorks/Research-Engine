# VA658 - urik_asit kaynakca cesitlendi (348. tur); matris v595

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-47 alt-ajan raporu yeniden dogrulandi; birincil null ile ikincil pozitif ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA657-kanonik-v583.csv'den sifirdan hesaplandi. urik_asit 92-kaynak katmanindaydi. K13: scratch/k13-va658.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42826806 (2027, J Ethnopharmacol)** | Bitki | Urat %63 dustu, iltihap azaldi. |
| **42860231 (2027, J Ethnopharmacol)** | Gardenia | Atilim artti, PPARg bagimli. |
| **43068965 (2026, Renal Fail)** | Ürat ilaçlari | eGFR **null**, ikincil pozitif. |

Sonuç: farklı kaynak **92 → 95**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd5121d12ffeRcJhUBrwdd6rbl) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki iltihap koprusu; diger kopru desteklenmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (null/karsi-yon), O3 TUTTU, O4 TUTTU (fare/sican/insan).

## 6. Dürüst kısıt
Bitki ekstreleri ve ilaclar deneyseldir, oneri degildir; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA657 | VA658 |
|---|---|---|
| Kenar | 6333 | **6342** (+9) |
| Düğüm | 1953 | **1956** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
492 uygulamanin ardindan rule 7, urik_asit'i 'tek bir hedef' anlatisindan cikariyor: bitki uretimi ve iltihabi azaltiyor, digeri bobrek atilimini arttiriyor ve kohortta birincil sonuc null kalip ikincil sinyaller pozitif cikiyor.

## 9. VA44 → VA658 zinciri
VA44-VA657 -> VA658: urik_asit kaynaga cikarildi; 92-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va658.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
