# VA532 — RS_fMRI kaynakça çeşitlendi (221. tur); matris v468

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-26 alt-ajan raporu yeniden doğrulandı; ağ null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA531-kanonik-v456.csv'den sıfırdan hesaplandı. RS_fMRI 70-kaynak katmanındaydı. K13: scratch/k13-va532.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40734944 (2025, Front Neuroimaging)** | T2DM + MRI | İştah devresi değişti. |
| **41937185 (2026, J Neurodev Disord)** | Prader-Willi | Ghrelin ile FC ilişkili. |
| **42299365 (2026, Diabetes Metab Syndr Obes)** | Yeni başlangıçlı T2DM | Ağ analizi **null**. |

Sonuç: farklı kaynak **70 → 73**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd70bf748ffeqGa3kTnoa6jdbs) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **iştah**, bir **CBF** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (ağ null'u), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel tasarım ve kesin olmayan ağ bulguları nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA531 | VA532 |
|---|---|---|
| Kenar | 4821 | **4831** (+10) |
| Düğüm | 1575 | **1578** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
365 uygulamanın ardından rule 7, RS_fMRI'i 'tutarlı hastalık imzası' anlatısından çıkarıyor: T2DM iştah devresini değiştiriyor, PWS bebeklerinde ghrelin bağlantıyı izliyor ve yeni başlangıçlı olgularda ağ testi anlamlı bağlantı bulamıyor.

## 9. VA44 → VA532 zinciri
VA44–VA531 → **VA532: RS_fMRI kaynağa çıkarıldı; 70-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va532.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
