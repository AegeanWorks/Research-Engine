# VA691 - tanycit kaynakca cesitlendi (380. tur); matris v627

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-53 alt-ajan raporu yeniden dogrulandi; merkezi FGF21 null'u ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA690-kanonik-v615.csv'den sifirdan hesaplandi. tanycit 98-kaynak katmanindaydi. K13: scratch/k13-va691.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34329773 (2021, Mol Metab)** | Rax | Yeni POMC nöronlari, kilo **azaldi**. |
| **36001982 (2022, Cell Rep)** | FGF21 | Hipotalamusta **yok**, metabolizma etkisiz. |
| **20531973 (2010, ASN Neuro)** | Glukokinaz | beta1 tanycitlerde. |

Sonuç: farklı kaynak **98 → 101**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4466d94ffeTGPlg3gF3UFo2j) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki hipotalamus/astrosit, bir POMC/iştah koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (null), O3 TUTTU, O4 TUTTU (sican/fare).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; glukoz dugumu eklenmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA690 | VA691 |
|---|---|---|
| Kenar | 6711 | **6724** (+13) |
| Düğüm | 2052 | **2055** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
525 uygulamanin ardindan rule 7, tanycit'i 'FGF21 tasiciyici' anlatisindan cikariyor: Rax hucreleri POMC uretiyor, merkezi FGF21 hipotalamusa girmiyor ve glukokinaz beta1 alt tipinde duruyor.

## 9. VA44 → VA691 zinciri
VA44-VA690 -> VA691: tanycit kaynaga cikarildi; 98-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va691.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
