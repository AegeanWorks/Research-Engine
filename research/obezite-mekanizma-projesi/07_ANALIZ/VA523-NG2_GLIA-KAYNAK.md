# VA523 — NG2_glia kaynakça çeşitlendi (212. tur); matris v459

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-25 alt-ajan raporu yeniden doğrulandı; OPC null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA522-kanonik-v447.csv'den sıfırdan hesaplandı. NG2_glia 68-kaynak katmanındaydı. K13: scratch/k13-va523.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39300502 (2024, Acta Neuropathol Commun)** | Trem2 KO | Yaşlanma miyelini kötüleşti. |
| **42224591 (2026, PNAS)** | GPIHBP1 | Olgun OL'de var, OPC'de **yok**. |
| **42897854 (2026, Glia)** | GSK3β | Nöronal etki glia'yı değiştirdi. |

Sonuç: farklı kaynak **68 → 71**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7198543ffeicWqwnxpuYb1hx) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**mikroglia/iltihap/astrosit** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (OPC null'u), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
KO ve transgenik modeller deneyseldir, öneri değil; lipid akışı ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA522 | VA523 |
|---|---|---|
| Kenar | 4712 | **4726** (+14) |
| Düğüm | 1548 | **1551** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
356 uygulamanın ardından rule 7, NG2_glia'yı 'öncü hücre havuzu' anlatısından çıkarıyor: TREM2 yaşlanmada onarımı destekliyor, olgun OL lipid yakalama işlevi OPC'de bulunmuyor ve nöronal GSK3β hücre dışından glia'yı yeniden şekillendiriyor.

## 9. VA44 → VA523 zinciri
VA44–VA522 → **VA523: NG2_glia kaynağa çıkarıldı; 68-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va523.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
