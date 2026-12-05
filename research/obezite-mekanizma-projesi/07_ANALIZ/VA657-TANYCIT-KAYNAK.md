# VA657 - tanycit kaynakca cesitlendi (349. tur); matris v593

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-47 alt-ajan raporu yeniden dogrulandi; uc null/karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA656-kanonik-v581.csv'den sifirdan hesaplandi. tanycit 92-kaynak katmanindaydi. K13: scratch/k13-va657.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **30242838 (2018, J Comp Neurol)** | Prss56 | POMC ile **ters** iliski. |
| **39453953 (2024, PLoS One)** | Mevsim | Tip farki **null**. |
| **36356785 (2023, Neurochem Int)** | Sosyal izolasyon | Damar arayuzu degisti, PVN **null**. |

Sonuç: farklı kaynak **92 → 95**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd5124878ffeQx94DpkIuVoVXT) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc hipotalamus, bir BBB koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (sican/hamster/fare).

## 6. Dürüst kısıt
Mevsim ve izolasyon modelleri deneyseldir, oneri degildir; glukoz/keton dugumu eklenmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA656 | VA657 |
|---|---|---|
| Kenar | 6320 | **6333** (+13) |
| Düğüm | 1950 | **1953** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
491 uygulamanin ardindan rule 7, tanycit'i 'leptin tasiciyici' anlatisindan cikariyor: Prss56 POMC ile ters gidiyor, mevsimsel tiroit sistemi yapiyi degistiriyor ve erken izolasyon portal arayuzu yeniden sekillendiriyor.

## 9. VA44 → VA657 zinciri
VA44-VA656 -> VA657: tanycit kaynaga cikarildi; 92-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va657.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
