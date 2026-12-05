# VA648 - BBB kaynakca cesitlendi (339. tur); matris v584

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-46 alt-ajan raporu yeniden dogrulandi; merkezi/cevresel karsi-yon ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA647-kanonik-v572.csv'den sifirdan hesaplandi. BBB 91-kaynak katmanindaydi. K13: scratch/k13-va648.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42498078 (2026, Metabolism)** | Setmelanotid | ICAM1/JIP1 baskilandi. |
| **42083907 (2026, JCBFM)** | Senesans | Kismi bariyer onarimi. |
| **41478465 (2026, Brain Behav Immun)** | Insulin R | Merkezi/cevresel zit. |

Sonuç: farklı kaynak **91 → 94**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd52db9a2ffeBLz6FKfHnoAwiU) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Desteklenen hipotalamus/tanycit/leptin/RS_fMRI koprusu yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA647 | VA648 |
|---|---|---|
| Kenar | 6215 | **6224** (+9) |
| Düğüm | 1923 | **1926** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
482 uygulamanin ardindan rule 7, BBB'yi gecirgenligin tek olcusu anlatisindan cikariyor: MC4R sinyali sikı baglantıyı koruyor, hucre yasanmasini temizlemek kismen onariyor ve insulin baskisinin yeri sonucu ters ceviriyor.

## 9. VA44 → VA648 zinciri
VA44-VA647 -> VA648: BBB kaynaga cikarildi; 91-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va648.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
