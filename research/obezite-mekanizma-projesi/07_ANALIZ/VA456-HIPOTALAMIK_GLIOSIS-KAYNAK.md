# VA456 — hipotalamik_gliosis kaynakça çeşitlendi (145. tur); matris v392

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-14 alt-ajan raporu yeniden doğrulandı; cinsiyet ayrışması ve IL-6 null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA455-kanonik-v380.csv'den sıfırdan hesaplandı. 55-kaynak katmanında **hipotalamik_gliosis** vardı (son doğrudan VA441, 52→55). K13: scratch/k13-va456.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **32297553 (2022, Nutr Neurosci)** | HFHS, cinsiyet | Dişi astrosit azaldı, erkek mikroglia arttı. |
| **29991652 (2018, J Lipid Res)** | Düşük HDL/apoA-I | Gliosis arttı, HDL geri döndürdü. |
| **26453898 (2015, J Neuroendocrinol)** | Neonatal nikotin | Bölgesel gliosis AMA IL-6 **aynı**. |

Sonuç: farklı kaynak **55 → 58**; 21 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7b5fdceffepZuYNZ3ZcMhExW) EPMC core taraması; üç PMID yeniden doğrulandı. İn-vitro/insan MRI/derleme adaylar elendi.

## 4. Kopru ve sınırlar
Üç **astrosit/hipotalamus/iltihap**, iki **mikroglia**, bir **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (cinsiyet/IL-6 null'ları), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Nikotin/diyet müdahaleleri deneyseldir, öneri değil; gliosis tek başına nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA455 | VA456 |
|---|---|---|
| Kenar | 3764 | **3785** (+21) |
| Düğüm | 1347 | **1350** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
289 uygulamanın ardından rule 7, hipotalamik gliosis'i 'tek bir hasar yanıtı' anlatısından çıkarıyor: aynı diyet cinsiyete göre farklı hücreyi etkiliyor, HDL gliosisi geri döndürüyor ve nikotin bölgesel gliosis yapıp IL-6'yı değiştirmiyor.

## 9. VA44 → VA456 zinciri
VA44–VA455 → **VA456: hipotalamik_gliosis 55→58 kaynağa çıkarıldı; 55-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va456_hipotalamik_gliosis_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
