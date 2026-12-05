# VA531 — POMC-AgRP kaynakça çeşitlendi (220. tur); matris v467

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-26 alt-ajan raporu yeniden doğrulandı; klinik ayrım null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA530-kanonik-v455.csv'den sıfırdan hesaplandı. POMC-AgRP 70-kaynak katmanındaydı. K13: scratch/k13-va531.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42703509 (2026, J Endocr Soc)** | Çocuk obezite | Hipotalamik ile yaygın **aynı**. |
| **42236905 (2026, Commun Biol)** | GL/GM KO | POMC arttı, yeme azaldı. |
| **43068809 (2026, Metabolism)** | Anne batı diyeti | PVH metilasyonu obeziteyi programladı. |

Sonuç: farklı kaynak **70 → 73**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd70c4385ffe2sSFsg13xiJLXz) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/leptin/iştah** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (klinik null), Ö3 TUTTU, Ö4 TUTTU (insan/fare).

## 6. Dürüst kısıt
KO ve diyet deneyseldir, öneri değil; peptit ölçümü merkezi ifade değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA530 | VA531 |
|---|---|---|
| Kenar | 4805 | **4821** (+16) |
| Düğüm | 1572 | **1575** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
364 uygulamanın ardından rule 7, POMC-AgRP'yi 'iştahı açıklayan devre' anlatısından çıkarıyor: klinik hormon paneli hipotalamik obeziteyi ayırt edemiyor, nörosekretuar proteinler POMC'yu artırıyor ve anne diyeti devreyi epigenetik olarak programlıyor.

## 9. VA44 → VA531 zinciri
VA44–VA530 → **VA531: POMC-AgRP kaynağa çıkarıldı; 70-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va531.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
