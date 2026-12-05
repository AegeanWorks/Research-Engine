# VA650 - KHK kaynakca cesitlendi (341. tur); matris v586

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-46 alt-ajan raporu yeniden dogrulandi; kardiyak koruyucu karsi-yon ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA649-kanonik-v574.csv'den sifirdan hesaplandi. KHK 91-kaynak katmanindaydi. K13: scratch/k13-va650.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38200154 (2024, Exp Mol Med)** | KHK-A | Endojen fruktoz metastazi surdu. |
| **35777901 (2022, J Adv Res)** | KHK-C | Fruktoz koruyucu oldu. |
| **34252535 (2021, Cell Signal)** | KHK-A | Podosit hipertrofisi azaldi. |

Sonuç: farklı kaynak **92 → 95**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd52d5181ffezZ2WxIuN9fMjp6) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc fruktoz, bir endojen fruktoz yolu, bir GLUT5 koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/hucre/sican).

## 6. Dürüst kısıt
Hayvan ve hucre modelleri deneyseldir, oneri degildir; F1P akisi dogrudan olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA649 | VA650 |
|---|---|---|
| Kenar | 6239 | **6255** (+16) |
| Düğüm | 1929 | **1932** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
484 uygulamanin ardindan rule 7, KHK'i tek yonlu hastalik enzimi anlatisindan cikariyor: endojen fruktoz kanseri suruyor, ayni enzim kalpte koruyor ve bobrekte iltihabi tasiyor.

## 9. VA44 → VA650 zinciri
VA44-VA649 -> VA650: KHK kaynaga cikarildi; 91-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va650.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
