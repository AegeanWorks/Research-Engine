# VA685 - ChREBP kaynakca cesitlendi (375. tur); matris v621

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-52 alt-ajan raporu yeniden dogrulandi; uc DNL koprusu korundu.

## 1. Denetim ve hedef seçimi
Denetim VA684-kanonik-v609.csv'den sifirdan hesaplandi. ChREBP 97-kaynak katmanindaki son dugumdu. K13: scratch/k13-va685.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41554412 (2026, Biochem Pharmacol)** | Kajanolakton | ChREBP/DNL baskilandi. |
| **42436161 (2026, npj Sci Food)** | Glukorafenin | Lipogenez azaldi. |
| **36759348 (2023, Diabetologia)** | Tcf7l2 | ChREBP O-GlcNAc degisti. |

Sonuç: farklı kaynak **97 → 100**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4614b9bffeIxvF8SntODOyhG) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc DNL koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare).

## 6. Dürüst kısıt
Bilesikler deneyseldir, oneri degildir; dogrudan DNL akisi olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA684 | VA685 |
|---|---|---|
| Kenar | 6643 | **6657** (+14) |
| Düğüm | 2034 | **2037** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
519 uygulamanin ardindan rule 7, ChREBP'i sabit lipogenez factoru anlatisindan cikariyor: iki bitki bileseni onu baskiliyor ve Tcf7l2 O-GlcNAc ile aktivitesini ayarliyor.

## 9. VA44 → VA685 zinciri
VA44-VA684 -> VA685: ChREBP kaynaga cikarildi; 97-kaynak katmani bosaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va685.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
