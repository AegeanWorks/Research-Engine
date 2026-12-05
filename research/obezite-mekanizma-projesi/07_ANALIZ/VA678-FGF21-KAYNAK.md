# VA678 - FGF21 kaynakca cesitlendi (368. tur); matris v614

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-51 alt-ajan raporu yeniden dogrulandi; endojen olcum null'u ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA677-kanonik-v602.csv'den sifirdan hesaplandi. FGF21 96-kaynak katmanindaydi. K13: scratch/k13-va678.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40377893 (2025, Eur J Clin Invest)** | Bariyatrik | Yuksek FGF21 **zor** kilo kaybi. |
| **41330377 (2025, Cell Rep Med)** | Dusuk protein | FGF21 kismi sorumlu. |
| **42901161 (2026, Mol Cell)** | Transgen | Endojen **olculmedi**. |

Sonuç: farklı kaynak **96 → 99**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd47dbd85ffezYJ0XPs3kGcmw3) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Desteklenen kopru yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Diyet ve gen terapisi deneyseldir, oneri degildir; tutarli kohort kucuktür. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA677 | VA678 |
|---|---|---|
| Kenar | 6561 | **6569** (+8) |
| Düğüm | 2013 | **2016** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
512 uygulamanin ardindan rule 7, FGF21'i 'iyi seyir gostergesi' anlatisindan cikariyor: yuksek seviye kotu kilo sonucu ongoruyor, dusuk protein iyi geliyor ve transgen endojen olcum olmadan calisiyor.

## 9. VA44 → VA678 zinciri
VA44-VA677 -> VA678: FGF21 kaynaga cikarildi; 96-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va678.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
