# VA554 — NG2_glia kaynakça çeşitlendi (243. tur); matris v490

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-30 alt-ajan raporu yeniden doğrulandı; katabolik/anolik ve yaşlanma karşı-yönleri ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA553-kanonik-v478.csv'den sıfırdan hesaplandı. NG2_glia 74-kaynak katmanındaydı. K13: scratch/k13-va554.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37194589 (2023, Yi Chuan)** | Ketojenik diyet | ME'de OPC arttı, FAO şart. |
| **31816440 (2020, BBA Mol Basis)** | HFD | OPC tükendi, oksidatif stres. |
| **39438481 (2024, npj Aging)** | Yaşlanma | Senesans, mikroglia komşuluğu. |

Sonuç: farklı kaynak **74 → 77**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6cd0947ffejic6qQBtpIWSrq) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus** ve **mikroglia/iltihap** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Diyet ve yaşlanma modelleri deneyseldir, öneri değil; FAO DNL ile aynı anlama gelmez. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA553 | VA554 |
|---|---|---|
| Kenar | 5084 | **5099** (+15) |
| Düğüm | 1641 | **1644** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
388 uygulamanın ardından rule 7, NG2_glia'yı 'miyelin onarım hücresi' anlatısından çıkarıyor: ketojenik diyet hipotalamik nişte OPC'leri çoğaltıyor, yüksek yağlı diyet tüketiyor ve yaşlanma onları mikroglia yanında senescent hale getiriyor.

## 9. VA44 → VA554 zinciri
VA44–VA553 → **VA554: NG2_glia kaynağa çıkarıldı; 74-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va554.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
