# VA580 — ChREBP kaynakça çeşitlendi (266. tur); matris v516

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-34 alt-ajan raporu yeniden doğrulandı; koruyucu ChREBP karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA579-kanonik-v504.csv'den sıfırdan hesaplandı. ChREBP 79-kaynak katmanındaydı. K13: scratch/k13-va580.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37085901 (2023, Cancer Metab)** | shChREBP | Hastalık **kötüleşti**, ChREBP korudu. |
| **36813915 (2023, Inflamm Res)** | ChREBP KO | Fruktoz malabsorpsiyonu, ishal. |
| **38880168 (2024, Life Sci)** | BAT KO | Lipogenik genler düştü. |

Sonuç: farklı kaynak **79 → 82**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6a48ee5ffeJzXC77LG773j64) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Bir **fruktoz**, bir **DNL** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
KO ve viral müdahale deneyseldir, öneri değil; DNL ölçülmeyen kayıt null olarak tutuldu. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA579 | VA580 |
|---|---|---|
| Kenar | 5404 | **5415** (+11) |
| Düğüm | 1719 | **1722** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
414 uygulamanın ardından rule 7, ChREBP'i 'hedefe uygun lipogenez faktörü' anlatısından çıkarıyor: azaltmak karaciğer hastalığını kötüleştiriyor, eksikliği bağırsakta fruktozu emilmez kılıyor ve kahverengi yağda lipogenik programı siliyor.

## 9. VA44 → VA580 zinciri
VA44–VA579 → **VA580: ChREBP kaynağa çıkarıldı; 79-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va580.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
