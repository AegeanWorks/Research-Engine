# VA701 - FGF21 kaynakca cesitlendi (391. tur); matris v637

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-55 alt-ajan raporu yeniden dogrulandi; iki insan null/karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA700-kanonik-v625.csv'den sifirdan hesaplandi. FGF21 100-kaynak katmanindaydi. K13: scratch/k13-va701.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41928890 (2026, Front Endocrinol)** | Metformin | GDF15 artti, FGF21 **ayni**. |
| **41097237 (2025, Nutrients)** | Açlık FGF21 | Daha fazla **açlık**. |
| **37086297 (2023, Mol Biol Rep)** | Fruktoz | Karaciger FGF21 **azaldi**. |

Sonuç: farklı kaynak **100 → 103**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3f18017ffeYN2l8VO5Ja0Voh) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iştah ve fruktoz koprupleri.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/sican).

## 6. Dürüst kısıt
Klinik kohort ve diyet deneyseldir, oneri degildir; fruktoz doku düzeyindedir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA700 | VA701 |
|---|---|---|
| Kenar | 6823 | **6831** (+8) |
| Düğüm | 2082 | **2085** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
535 uygulamanin ardindan rule 7, FGF21'i 'istah baskilayan koruyucu hormon' anlatisindan cikariyor: metformin onu degistirmiyor, yuksek seviyesi daha fazla aclikla geliyor ve fruktoz uretimi azaltiyor.

## 9. VA44 → VA701 zinciri
VA44-VA700 -> VA701: FGF21 kaynaga cikarildi; 100-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va701.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
