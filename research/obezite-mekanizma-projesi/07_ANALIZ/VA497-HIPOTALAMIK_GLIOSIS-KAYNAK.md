# VA497 — hipotalamik_gliosis kaynakça çeşitlendi (186. tur); matris v433

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-21 alt-ajan raporu yeniden doğrulandı; sitokin null'u ve gliosis-iltihap ayrışması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA496-kanonik-v421.csv'den sıfırdan hesaplandı. hipotalamik_gliosis 63-kaynak katmanındaydı. K13: scratch/k13-va497.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **33230896 (2021, FASEB J)** | Pegleptin/antagonist | Gliosis arttı/azaldı. |
| **31803004 (2019, Front Neurosci)** | ARK astrosit | Leptin sempatik yanıtı. |
| **31726089 (2020, J Chem Neuroanat)** | Yüzme | GFAP azaldı, sitokin **aynı**. |

Sonuç: farklı kaynak **63 → 66**; 19 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7505fecffe5Tq6djMPrlqxM2) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/astrosit**, iki **leptin**, bir **iltihap null** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (sitokin null'u), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Leptin analogları ve yüzme deneyseldir, öneri değil; hücre sayısı GFAP aktivasyonu değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA496 | VA497 |
|---|---|---|
| Kenar | 4359 | **4378** (+19) |
| Düğüm | 1470 | **1473** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
330 uygulamanın ardından rule 7, hipotalamik gliosis'i 'iltihabın göstergesi' anlatısından çıkarıyor: leptin gliosisi iki yönlü değiştiriyor, astrositler sempatik yanıta aracılık ediyor ve egzersiz GFAP'ı sitokinleri değiştirmeden azaltıyor.

## 9. VA44 → VA497 zinciri
VA44–VA496 → **VA497: hipotalamik_gliosis kaynağa çıkarıldı; 64-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va497.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
