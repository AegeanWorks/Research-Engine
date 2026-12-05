# VA574 — KHK kaynakça çeşitlendi (262. tur); matris v510

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-33 alt-ajan raporu yeniden doğrulandı; GLUT5 turuyla çakışan PMID değiştirildi, ilaç karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA573-kanonik-v498.csv'den sıfırdan hesaplandı. KHK 77-kaynak katmanındaydı. K13: scratch/k13-va574.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **24876114 (2014, JASN)** | KHK KO | Diabetik böbrek hasarı **azaldı**. |
| **42362764 (2026, Journal)** | MSG + KHK | İlaçlar sendromu geri çevirdi. |
| **33490936 (2021, JHEP Rep)** | KHK inhibitörü | İnsan karaciğerinde lipogenez düştü. |

Sonuç: farklı kaynak **79 → 82**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6b06b7dffebUHYf75wkwgMv5) EPMC core taraması; üç PMID yeniden doğrulandı, 26316589 GLUT5 turuna bırakıldı.

## 4. Kopru ve sınırlar
Üç **fruktoz**, bir **endojen fruktoz yolu**, bir **DNL** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan/insan).

## 6. Dürüst kısıt
KO ve ilaçlar deneyseldir, öneri değil; mGLuR5 glutamat reseptörüdür, GLUT5 köprüsü kurulmadı. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA573 | VA574 |
|---|---|---|
| Kenar | 5340 | **5353** (+13) |
| Düğüm | 1701 | **1704** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
408 uygulamanın ardından rule 7, KHK'i 'sadece diyet fruktozunu işleyen enzim' anlatısından çıkarıyor: endojen fruktoz üretimi diyabetik böbreği yaralıyor, MSG karaciğer KHK'sini yükseltiyor ve insan dokusunda inhibitör lipogenik akışı kesiyor.

## 9. VA44 → VA574 zinciri
VA44–VA573 → **VA574: KHK kaynağa çıkarıldı; 77-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va574.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
