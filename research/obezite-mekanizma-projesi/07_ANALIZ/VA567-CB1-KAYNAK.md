# VA567 — CB1 kaynakça çeşitlendi (256. tur); matris v503

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-32 alt-ajan raporu yeniden doğrulandı; antagonist kompansasyonu ve 2-AG null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA566-kanonik-v491.csv'den sıfırdan hesaplandı. CB1 77-kaynak katmanındaydı. K13: scratch/k13-va567.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40738463 (2025, Brain Res)** | AgRP + CB1 | Antagonist yemeği **artırdı**. |
| **42306226 (2026, J Endocr Soc)** | MAGL inhibitörü | CB1R düştü, fibroz düzeldi. |
| **40806101 (2025, Nutrients)** | Prediyabet | AEA arttı, 2-AG **null**. |

Sonuç: farklı kaynak **77 → 80**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6b86794ffeV5xX3gidaUlgbk) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus/iştah** köprüsü yalnızca 40738463'te.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Agonist ve inhibitör deneyseldir, öneri değil; plazma AEA merkezi CB1 kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA566 | VA567 |
|---|---|---|
| Kenar | 5246 | **5257** (+11) |
| Düğüm | 1680 | **1683** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
400 uygulamanın ardından rule 7, CB1'i 'tek bir oreksijenik devre' anlatısından çıkarıyor: AgRP yokken antagonist yemeyi artırıyor, karaciğer MAGL baskısı CB1R'i düşürüyor ve insan prediyabetinde yalnızca AEA yükseliyor.

## 9. VA44 → VA567 zinciri
VA44–VA566 → **VA567: CB1 kaynağa çıkarıldı; 77-kaynak katmanında 8 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va567.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
