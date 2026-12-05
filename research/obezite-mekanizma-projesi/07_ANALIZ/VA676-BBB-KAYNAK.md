# VA676 - BBB kaynakca cesitlendi (366. tur); matris v612

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-51 alt-ajan raporu yeniden dogrulandi; CBF null'u ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA675-kanonik-v600.csv'den sifirdan hesaplandi. BBB 96-kaynak katmanindaydi. K13: scratch/k13-va676.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41390724 (2025, Journal)** | Urat + amonyak | Bariyer **birlikte** bozuldu. |
| **42321883 (2026, Journal)** | Amiloid | Endotel insülin sinyali, CBF **null**. |
| **43064339 (2026, Journal)** | Multi-omik | Metabolizma ve bariyer birlikte. |

Sonuç: farklı kaynak **98 → 101**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd47e2f21ffevYNOjqYPCKgviW) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iltihap koprusu 41390724'te.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (null), O3 TUTTU, O4 TUTTU (fare/hucre/sican).

## 6. Dürüst kısıt
Hayvan ve hucre modelleri deneyseldir, oneri degildir; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA675 | VA676 |
|---|---|---|
| Kenar | 6544 | **6554** (+10) |
| Düğüm | 2007 | **2010** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
510 uygulamanin ardindan rule 7, BBB'yi 'tek hasar sonucu' anlatisindan cikariyor: urat ve amonyak birlikte etki ediyor, amiloid insülin sinyalini bozuyor ve omik veriler bariyeri metabolizmaya bagliyor.

## 9. VA44 → VA676 zinciri
VA44-VA675 -> VA676: BBB kaynaga cikarildi; 96-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va676.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
