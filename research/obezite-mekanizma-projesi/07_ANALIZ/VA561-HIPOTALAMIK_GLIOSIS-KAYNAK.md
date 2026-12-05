# VA561 — hipotalamik_gliosis kaynakça çeşitlendi (248. tur); matris v497

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-31 alt-ajan raporu yeniden doğrulandı; gliosis olmadan metabolik bozulma null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA560-kanonik-v485.csv'den sıfırdan hesaplandı. hipotalamik_gliosis 75-kaynak katmanındaydı. K13: scratch/k13-va561.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38159883 (2024, Mol Metab)** | Anne batı diyeti | Erkekte gliosis, sonra **daha iyi** glukoz. |
| **34848489 (2022, Diabetes Care)** | İnsan MBH T2 | Bozulmayı öngördü, kontrol bölge **null**. |
| **40762619 (2025, Diabetes)** | Kraniyal ışın | Gliosis **yok**, metabolik bozukluk var. |

Sonuç: farklı kaynak **75 → 78**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6c29d13ffehgRQe4MALPgQlC) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, iki **astrosit**, birer **mikroglia/iltihap/leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
T2 vekil ölçümdür; ışınlama deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA560 | VA561 |
|---|---|---|
| Kenar | 5171 | **5186** (+15) |
| Düğüm | 1662 | **1665** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
395 uygulamanın ardından rule 7, hipotalamik gliosis'i 'metabolik hasarın zorunlu eşlikçisi' anlatısından çıkarıyor: anne diyeti programming tersine koruyabiliyor, insan T2 ilerleyen glukoz bozulmasını izliyor ve ışınlama gliosis olmadan hastalık yaratıyor.

## 9. VA44 → VA561 zinciri
VA44–VA560 → **VA561: hipotalamik_gliosis kaynağa çıkarıldı; 75-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va561.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
