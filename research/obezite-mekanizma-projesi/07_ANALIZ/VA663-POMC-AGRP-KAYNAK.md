# VA663 - POMC-AgRP kaynakca cesitlendi (353. tur); matris v599

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-48 alt-ajan raporu yeniden dogrulandi; POMC olcmeyen kayitlar null tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA662-kanonik-v587.csv'den sifirdan hesaplandi. POMC-AgRP 93-kaynak katmanindaydi. K13: scratch/k13-va663.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40432214 (2025, J Biomed Res)** | RAF1 | AgRP KO koruma,insulin **oreksijenik**. |
| **40857106 (2025, JCI)** | GIP | AgRP hizla **baskilandi**. |
| **41865318 (2026, Exp Brain Res)** | Liraglutide | POMC artti, NPY/AgRP **azaldi**. |

Sonuç: farklı kaynak **93 → 96**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4f65eeaffePKPOXlWSzSbF7F) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki hipotalamus, iki iştah koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/sican).

## 6. Dürüst kısıt
Genetik ve ilac deneyseldir, oneri degildir; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA662 | VA663 |
|---|---|---|
| Kenar | 6379 | **6393** (+14) |
| Düğüm | 1968 | **1971** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
497 uygulamanin ardindan rule 7, POMC-AgRP'yi 'iki nöron tarifi' anlatisindan cikariyor: RAF1 AgRP'de obezite suruyor, GIP devreyi hizla baskiliyor ve liraglutide POMC'yu yukseltiyor.

## 9. VA44 → VA663 zinciri
VA44-VA662 -> VA663: POMC-AgRP kaynaga cikarildi; 93-kaynak katmaninda 0 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va663.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
