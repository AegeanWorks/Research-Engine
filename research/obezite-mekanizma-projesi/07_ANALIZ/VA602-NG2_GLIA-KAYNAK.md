# VA602 — NG2_glia kaynakça çeşitlendi (292. tur); matris v538

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-38 alt-ajan raporu yeniden doğrulandı; obezite köreltmesi ve talepten bağımsız onarım karşı-yönleri ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA601-kanonik-v526.csv'den sıfırdan hesaplandı. NG2_glia 83-kaynak katmanındaydı. K13: scratch/k13-va602.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34260928 (2021, Cell Rep)** | Refeeding | OPC arttı, ob/ob'de **köreldi**. |
| **38583571 (2024, Mol Metab)** | Alms1 KO | Yağlı karaciğer, dişide hiperfaji. |
| **41570153 (2026, Science)** | OPC onarımı | Talep değiştir**medi**, yaş azalttı. |

Sonuç: farklı kaynak **83 → 86**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd67d6906ffejO7GH1wrHLfABr) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **hipotalamus**, bir **iltihap** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Genetik ve diyet modelleri deneyseldir, öneri değil; Pdgfra-Cre NG2'ye özgü değildir, OPC rolü çıkarımsaldır. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA601 | VA602 |
|---|---|---|
| Kenar | 5657 | **5671** (+14) |
| Düğüm | 1785 | **1788** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
436 uygulamanın ardından rule 7, NG2_glia'yı 'hasara göre onarılan hücre' anlatısından çıkarıyor: beslenme orta eminencede OPC'yi harekete geçiriyor ama obezite bunu köreltiyor, Alms1 kaybı OPC hattını yağlı karaciğere bağlıyor ve onarım talepten bağımsız sürüyor.

## 9. VA44 → VA602 zinciri
VA44–VA601 → **VA602: NG2_glia kaynağa çıkarıldı; 83-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va602.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
