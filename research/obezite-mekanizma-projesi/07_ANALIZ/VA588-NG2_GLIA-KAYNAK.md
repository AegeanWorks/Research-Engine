# VA588 — NG2_glia kaynakça çeşitlendi (278. tur); matris v524

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-36 alt-ajan raporu yeniden doğrulandı; homeostatik/disease-associated ayrımı ve yağ asidi oksidasyonu DNL'den ayrı tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA587-kanonik-v512.csv'den sıfırdan hesaplandı. NG2_glia 80-kaynak katmanındaydı. K13: scratch/k13-va588.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **31518022 (2020, Glia)** | NG2 tüketimi | Homeostatik mikroglia **silindi**. |
| **38804500 (2024, Aging Cell)** | Kuprizone | Senesan OPC arttı, yapı aynı. |
| **41420072 (2026, Glia)** | İnsan OPC | MCL1 / ACSL1 şart. |

Sonuç: farklı kaynak **80 → 83**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd691509affepkJaYjKCYxuxbh) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**mikroglia** ve **iltihap** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Genetik ve ilaç modelleri deneyseldir, öneri değil; beta oksidasyon DNL değildir, DNL köprüsü kurulmadı. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA587 | VA588 |
|---|---|---|
| Kenar | 5501 | **5513** (+12) |
| Düğüm | 1743 | **1746** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
422 uygulamanın ardından rule 7, NG2_glia'yı 'pasif öncü hücre' anlatısından çıkarıyor: mikroglianın kimliğini koruyor, demiyelinasyonda yaşlanıyor ve insan模型inde yağ asidi oksidasyonuyla morfogenezi yönetiyor.

## 9. VA44 → VA588 zinciri
VA44–VA587 → **VA588: NG2_glia kaynağa çıkarıldı; 80-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va588.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
