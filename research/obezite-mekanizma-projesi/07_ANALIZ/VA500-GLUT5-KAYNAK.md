# VA500 — GLUT5 kaynakça çeşitlendi (189. tur); matris v436

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-21 alt-ajan raporu yeniden doğrulandı; SGLT1 karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA499-kanonik-v424.csv'den sıfırdan hesaplandı. GLUT5 64-kaynak katmanındaydı. K13: scratch/k13-va500.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **32051337 (2020, JCI Insight)** | Akciğer kanseri GLUT5 | Yağ asidi sentezi arttı. |
| **36157482 (2022, Genes Dis)** | Kolanjiosarkom | GLUT5 susturması büyümeyi azalttı. |
| **34381987 (2021, Metab Open)** | d-alloz | GLUT5 artmasına rağmen SGLT1 şart. |

Sonuç: farklı kaynak **64 → 67**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd74f9f11ffe1hYd7xnLBIT8aj) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz**, bir **DNL**, bir **KHK** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (SGLT1 karşı-yönü), Ö3 TUTTU, Ö4 TUTTU (fare/insan/sıçan).

## 6. Dürüst kısıt
Tümör modelleri ve inhibitörler deneyseldir, öneri değil; tümör GLUT5'i merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA499 | VA500 |
|---|---|---|
| Kenar | 4403 | **4417** (+14) |
| Düğüm | 1479 | **1482** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
333 uygulamanın ardından rule 7, GLUT5'i 'fruktoz emiliminin tek yolu' anlatısından çıkarıyor: tümörlerde yağ sentezini besliyor, susturulması büyümeyi azaltıyor ama bir şeker emiliminde SGLT1 GLUT5'i alt ediyor.

## 9. VA44 → VA500 zinciri
VA44–VA499 → **VA500: GLUT5 kaynağa çıkarıldı; 64-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va500.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
