# VA595 — RS_fMRI kaynakça çeşitlendi (281. tur); matris v531

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-37 alt-ajan raporu yeniden doğrulandı; verimlilik karşı-yönü ve dolaylı iştah null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA594-kanonik-v519.csv'den sıfırdan hesaplandı. RS_fMRI 81-kaynak katmanındaydı. K13: scratch/k13-va595.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **27804899 (2017, Psychol Med)** | Obezite + graf | Verimlilik **azaldı**. |
| **28487570 (2017, Sci Rep)** | Burun içi insülin | Hipotalamik FC açlıkla bağlandı. |
| **28747648 (2017, Sci Rep)** | RYGB | Saliens bağlantısı zayıfladı, yeme **dolaylı**. |

Sonuç: farklı kaynak **81 → 84**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd687d95effe9EP94JLbJUrBt7) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus/iştah** köprüleri 28487570'de, iştah null'u 28747648'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel ve küçük kohortlar, iştah çıkarımı dolaylı; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA594 | VA595 |
|---|---|---|
| Kenar | 5580 | **5588** (+8) |
| Düğüm | 1764 | **1767** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
429 uygulamanın ardından rule 7, RS_fMRI'i 'tutarlı hastalık imzası' anlatısından çıkarıyor: obezitede ağ verimliliği düşüyor, insülin hipotalamik bağlantıyı açlığa bağlıyor ve cerrahi saliens devresini zayıflatırken yeme davranışı yalnızca çıkarılıyor.

## 9. VA44 → VA595 zinciri
VA44–VA594 → **VA595: RS_fMRI kaynağa çıkarıldı; 81-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va595.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
