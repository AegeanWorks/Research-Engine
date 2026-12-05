# VA475 — CB1 kaynakça çeşitlendi (164. tur); matris v411

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-17 alt-ajan raporu yeniden doğrulandı; karşı-yön ve MC4R null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA474-kanonik-v399.csv'den sıfırdan hesaplandı. CB1 katmanındaydı (son doğrudan VA461). K13: scratch/k13-va475.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38994954 (2024, Cells)** | Mdr2 KO + JD5037 | Karaciğer hasarı **kötüleşti**. |
| **39318720 (2024, Gastro Hep Adv)** | Bağırsak CB1 + inkretin | THC CB1'den bağımsız etkiledi. |
| **29031713 (2017, Mol Metab)** | CB1 blokaj + leptin | MC4R KO'da etki **yok**. |

Sonuç: farklı kaynak **59 → 62**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd788fac7ffervf5sTxj5Y47BZ) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**bagirsak_beyin_ekseni/iştah** ve **hipotalamus/leptin/POMC-AgRP** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
CB1 antagonistleri deneyseldir, öneri değil; karaciğer hasarı merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA474 | VA475 |
|---|---|---|
| Kenar | 4039 | **4056** (+17) |
| Düğüm | 1404 | **1407** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
308 uygulamanın ardından rule 7, CB1'i 'blokajı güvenli metabolik çözüm' anlatısından çıkarıyor: blokaj bir karaciğer modelinde zararlı olabiliyor, kannabinoidler inkretini iki yolla baskılıyor ve hipotalamik leptin etkisi MC4R'e bağlı.

## 9. VA44 → VA475 zinciri
VA44–VA474 → **VA475: CB1 kaynağa çıkarıldı; 59-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va475.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
