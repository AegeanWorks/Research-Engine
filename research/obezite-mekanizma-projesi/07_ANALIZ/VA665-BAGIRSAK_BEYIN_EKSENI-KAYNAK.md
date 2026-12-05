# VA665 - bagirsak_beyin_ekseni kaynakca cesitlendi (355. tur); matris v601

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-49 alt-ajan raporu yeniden dogrulandi; kurtarma null'u ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA664-kanonik-v589.csv'den sifirdan hesaplandi. bagirsak_beyin_ekseni 93-kaynak katmanindaydi. K13: scratch/k13-va665.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41651333 (2026, Eur J Pharmacol)** | FGF19 | Hipotalamik iltihap azaldi, leptin geri dondu. |
| **43106157 (2026, Gut Microbes)** | Probiyotik | Beyin metaboliti degisti, mikroglia **azaldi**. |
| **43068779 (2026, Brain Behav Immun)** | B vitamini | Diyet duzeltmesi **basarisiz**. |

Sonuç: farklı kaynak **93 → 96**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4c91889ffeD6kSicAfbaEu3v) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Hipotalamus ve iltihap koprupleri.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (null/karsi-yon), O3 TUTTU, O4 TUTTU (sican/fare).

## 6. Dürüst kısıt
Diyet ve probiyotik deneyseldir, oneri degildir; GLP-1 dugumu grafige eklenmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA664 | VA665 |
|---|---|---|
| Kenar | 6404 | **6417** (+13) |
| Düğüm | 1974 | **1977** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
499 uygulamanin ardindan rule 7, bagirsak-beyin eksenini 'mikrobiyota her zaman faydali' anlatisindan cikariyor: hormon merkezi leptini geri getiriyor, bakteri beyni degistiriyor ve besin duzeltmesi erken hasari kurtaramıyor.

## 9. VA44 → VA665 zinciri
VA44-VA664 -> VA665: bagirsak_beyin_ekseni kaynaga cikarildi; 93-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va665.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
