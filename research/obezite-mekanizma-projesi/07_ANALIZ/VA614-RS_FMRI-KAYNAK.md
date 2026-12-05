# VA614 — RS_fMRI kaynakça çeşitlendi (302. tur); matris v550

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-40 alt-ajan raporu yeniden doğrulandı; üç null/karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA613-kanonik-v538.csv'den sıfırdan hesaplandı. RS_fMRI 84-kaynak katmanındaydı. K13: scratch/k13-va614.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42811891 (2026, J Integr Neurosci)** | Elektroakupunktur | Bağlantı azaldı, düzeltilmiş **null**. |
| **38001311 (2024, Neuroradiology)** | Prader-Willi | Ağ içi/ağlar arası **zıt** yön. |
| **40878593 (2025, Diabetes Obes Metab)** | Obezite cerrahisi | MLP öngördü, klasik yöntem **yetersiz**. |

Sonuç: farklı kaynak **84 → 87**; 6 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6638803ffeGWJUx76il474Ip) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Desteklenen CBF/iştah/hipotalamus köprüsü **yok**.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Pilot ve kesitsel tasarım, iştah ölçümü yok; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA613 | VA614 |
|---|---|---|
| Kenar | 5797 | **5803** (+6) |
| Düğüm | 1821 | **1824** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
448 uygulamanın ardından rule 7, RS_fMRI'i 'tek bir bağlantı imzası' anlatısından çıkarıyor: müdahale bağlantıyı azaltabiliyor, PWS'te ağ içi ve ağlar arası yönler zıtlaşıyor ve bariyatrik sonuç klasik yöntemin kaçırdığı sinyallerde görünüyor.

## 9. VA44 → VA614 zinciri
VA44–VA613 → **VA614: RS_fMRI kaynağa çıkarıldı; 84-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va614.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
