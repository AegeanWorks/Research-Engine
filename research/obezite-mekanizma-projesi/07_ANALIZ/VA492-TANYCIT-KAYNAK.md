# VA492 — tanycit kaynakça çeşitlendi (181. tur); matris v428

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-20 alt-ajan raporu yeniden doğrulandı; LepR null'u ve NPY/POMC ayrışması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA491-kanonik-v416.csv'den sıfırdan hesaplandı. tanycit 62-kaynak katmanındaydı. K13: scratch/k13-va492.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **30941008 (2019, Front Neurosci)** | Tanycit LepR KO | Leptin sinyali **değişmedi**. |
| **32528252 (2020, Front Cell Neurosci)** | CNTF | NPY > POMC, leptini artırdı. |
| **32936929 (2021, J Neurochem)** | FGF2/Cx43 | Purinerjik proliferasyon. |

Sonuç: farklı kaynak **62 → 65**; 18 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7631de2ffe16vmEr75uBgWX5) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, iki **leptin/BBB**, bir **CVO** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (LepR null'u), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
KO ve FGF2 deneyseldir, öneri değil; leptin dışı sinyaller fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA491 | VA492 |
|---|---|---|
| Kenar | 4290 | **4308** (+18) |
| Düğüm | 1455 | **1458** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
325 uygulamanın ardından rule 7, tanycit'i 'leptin taşıyıcısı' kesin anlatısından çıkarıyor: LepR silinince sinyal bozulmuyor, CNTF farklı hücreleri kullanıyor ve FGF2 bağlantı proteinleriyle çoğalmayı yönetiyor.

## 9. VA44 → VA492 zinciri
VA44–VA491 → **VA492: tanycit kaynağa çıkarıldı; 62-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va492.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
