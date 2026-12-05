# VA675 - tanycit kaynakca cesitlendi (365. tur); matris v611

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-51 alt-ajan raporu yeniden dogrulandi; gecirgenlik karsi-yonu ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA674-kanonik-v599.csv'den sifirdan hesaplandi. tanycit 95-kaynak katmanindaki son dugumdu. K13: scratch/k13-va675.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **20127760 (2010, J Comp Neurol)** | Tight junction | Arkuat tanycitler **gecirgen**. |
| **23554498 (2013, J Neurosci)** | Fgf10 | Yeni nöron/astrosit, leptin yaniti. |
| **23939786 (2014, J Comp Neurol)** | Rax | Bariyer degisti, davranis **null**. |

Sonuç: farklı kaynak **95 → 98**; 19 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd47e6a5dffeiqZkeVD0U3e5mc) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc hipotalamus, iki BBB, bir CVO/leptin/astrosit koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; glukoz dugumu grafige eklenmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA674 | VA675 |
|---|---|---|
| Kenar | 6525 | **6544** (+19) |
| Düğüm | 2004 | **2007** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
509 uygulamanin ardindan rule 7, tanycit'i 'tek bariyer' anlatisindan cikariyor: bolgeye gore gecirgenlik degisiyor, yeni nöron uretiyor ve Rax bariyeri kuruyor.

## 9. VA44 → VA675 zinciri
VA44-VA674 -> VA675: tanycit kaynaga cikarildi; 95-kaynak katmani bosaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va675.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
