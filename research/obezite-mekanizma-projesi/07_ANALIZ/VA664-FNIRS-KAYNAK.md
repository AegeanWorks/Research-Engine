# VA664 - fNIRS kaynakca cesitlendi (354. tur); matris v600

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-48 alt-ajan raporu yeniden dogrulandi; uc karsi-yon/null ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA663-kanonik-v588.csv'den sifirdan hesaplandi. fNIRS 93-kaynak katmanindaydi. K13: scratch/k13-va664.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34153324 (2021, Physiol Behav)** | Egzersiz | Performans iyilesti, O2Hb **azaldi**. |
| **22487250 (2012, Behav Brain Res)** | Glukoz | Ikili gorev maliyeti **esitlendi**. |
| **35275539 (2022, J Alzheimers Dis)** | Hipertansiyon | Obezite reaktiviteyi **baskiladi**. |

Sonuç: farklı kaynak **93 → 96**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4f6363effeyCp52Qxki4gEOO) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki CBF koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan).

## 6. Dürüst kısıt
Egzersiz ve glukoz deneyseldir, oneri degildir; CBF hemodinamik vekildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA663 | VA664 |
|---|---|---|
| Kenar | 6393 | **6404** (+11) |
| Düğüm | 1971 | **1974** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
498 uygulamanin ardindan rule 7, fNIRS'i 'performansla artan sinyal' anlatisindan cikariyor: egzersizde sinyal duserken performans artiyor, glukoz gorev dengesini sagliyor ve obezite damar yanitini koreltiyor.

## 9. VA44 → VA664 zinciri
VA44-VA663 -> VA664: fNIRS kaynaga cikarildi; 93-kaynak katmani bosaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va664.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
