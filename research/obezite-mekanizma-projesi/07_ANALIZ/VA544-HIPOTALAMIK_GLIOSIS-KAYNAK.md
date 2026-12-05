# VA544 — hipotalamik_gliosis kaynakça çeşitlendi (233. tur); matris v480

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-28 alt-ajan raporu yeniden doğrulandı; bariyatrik geri-dönüş ve global null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA543-kanonik-v468.csv'den sıfırdan hesaplandı. hipotalamik_gliosis 72-kaynak katmanındaydı. K13: scratch/k13-va544.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **23548614 (2013, AJP Endo)** | HFD + T2 | MBH'ye özgü gliosis. |
| **31201362 (2020, Int J Obes)** | Tüp mide | T2 **azaldı**. |
| **36914703 (2023, Sci Rep)** | Glimfatik | Yalnız hipotalamusta arttı. |

Sonuç: farklı kaynak **72 → 75**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6e1664bffeBqjlPt68IGeznT) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, iki **astrosit/iltihap**, bir **mikroglia** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Cerrahi ve diyet deneyseldir, öneri değil; T2 vekil ölçümdür, fruktoz ve leptin ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA543 | VA544 |
|---|---|---|
| Kenar | 4973 | **4990** (+17) |
| Düğüm | 1611 | **1614** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
377 uygulamanın ardından rule 7, hipotalamik gliosis'i 'tek yönlü hasar' anlatısından çıkarıyor: T2 haritası histolojiyle doğrulanıyor, kilo kaybı göstergeri geri çeviriyor ve glimfatik artış yalnızca hipotalamusa özgü kalırken genel akış null kalıyor.

## 9. VA44 → VA544 zinciri
VA44–VA543 → **VA544: hipotalamik_gliosis kaynağa çıkarıldı; 72-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va544.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
