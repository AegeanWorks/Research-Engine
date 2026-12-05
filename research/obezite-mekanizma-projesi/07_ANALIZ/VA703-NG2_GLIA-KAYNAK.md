# VA703 - NG2_glia kaynakca cesitlendi (393. tur); matris v639

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-56 alt-ajan raporu yeniden dogrulandi; uc karsi-yon/null ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA702-kanonik-v627.csv'den sifirdan hesaplandi. NG2_glia 101-kaynak katmanindaydi. K13: scratch/k13-va703.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42196494 (2026, IJMS)** | APLNR | NG2 ile demiyelinasyonda **ters** iliski. |
| **41927490 (2026, eNeuro)** | Makak yaslanma | OPC **dogrusal olmayan** seyir. |
| **42580340 (2026, Neuron)** | sDLK1 | Mikroglia tuketimi sinyali **sildi**. |

Sonuç: farklı kaynak **101 → 104**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3d72ae4ffeMc8DbDQg2DGecI) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki mikroglia, bir iltihap koprusu; DNL/AMPK koprusu kurulmadi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/makak/iPSC).

## 6. Dürüst kısıt
Cuprizone ve iPSC deneyseldir, oneri degildir; NG2 proteini 42580340'te olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA702 | VA703 |
|---|---|---|
| Kenar | 6843 | **6853** (+10) |
| Düğüm | 2088 | **2091** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
537 uygulamanin ardindan rule 7, NG2 glia'yı 'tek bir hasar hucresi' anlatisindan cikariyor: apelin sinyali evreye gore yon degistiriyor, yaslanma dogrusal degil ve salam mikroglia DLK1'i yolu kapatıyor.

## 9. VA44 → VA703 zinciri
VA44-VA702 -> VA703: NG2_glia kaynaga cikarildi; 101-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va703.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
