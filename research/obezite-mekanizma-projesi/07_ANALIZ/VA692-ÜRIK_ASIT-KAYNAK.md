# VA692 - urik_asit kaynakca cesitlendi (381. tur); matris v628

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-53 alt-ajan raporu yeniden dogrulandi; kardiyak null ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA691-kanonik-v616.csv'den sifirdan hesaplandi. urik_asit 98-kaynak katmanindaydi. K13: scratch/k13-va692.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42730317 (2026, Journal)** | Hiperurisemi | Hiperinsülinizm ile ilişkili. |
| **41387231 (2025, Exp Dermatol)** | Saç kökü | Fruktoz üratı **artırdı**. |
| **42513636 (2026, Journal)** | Kardiyak | **Null**, yük kardiyometabolik. |

Sonuç: farklı kaynak **98 → 101**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4463e64ffe1nkoVEujitTuUP) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Fruktoz/endojen fruktoz/iltihap koprupleri 41387231'de.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (null), O3 TUTTU, O4 TUTTU (insan).

## 6. Dürüst kısıt
Gözlemsel ve ex vivo, öneri değildir; fruktoz doku düzeyindedir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA691 | VA692 |
|---|---|---|
| Kenar | 6724 | **6733** (+9) |
| Düğüm | 2055 | **2058** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
526 uygulamanin ardindan rule 7, urik_asit'i 'kardiyovasküler risk belirteci' anlatisindan cikariyor: insan dokusunda fruktoz yerel ürat uretiyor ve kardiyak sonuc null kaliyor.

## 9. VA44 → VA692 zinciri
VA44-VA691 -> VA692: urik_asit kaynaga cikarildi; 98-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va692.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
