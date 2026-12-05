# VA689 - RS_fMRI kaynakca cesitlendi (378. tur); matris v625

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-53 alt-ajan raporu yeniden dogrulandi; uc karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA688-kanonik-v613.csv'den sifirdan hesaplandi. RS_fMRI 98-kaynak katmanindaydi. K13: scratch/k13-va689.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **26645739 (2016, J Psychiatry Neurosci)** | PWS | Striatum-hipotalamus, iştah. |
| **29596854 (2019, Horm Behav)** | Insulin | IR seviyesine gore **ters**. |
| **30062852 (2018, Hum Brain Mapp)** | Bariyatrik | Baglanti **azaldi**. |

Sonuç: farklı kaynak **98 → 101**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd446ce63ffenvjafRxxMp0BsU) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Bir hipotalamus, uc iştah koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel ve kucuk kohortlar; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA688 | VA689 |
|---|---|---|
| Kenar | 6691 | **6702** (+11) |
| Düğüm | 2046 | **2049** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
523 uygulamanin ardindan rule 7, RS_fMRI'i 'artan baglanti = daha kotu' anlatisindan cikariyor: PWS'te azalan koupling yeme takip ediyor, insülin direnci yonu ceviriyor ve cerrahi baglantiyi dusuruyor.

## 9. VA44 → VA689 zinciri
VA44-VA688 -> VA689: RS_fMRI kaynaga cikarildi; 98-kaynak katmaninda 6 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va689.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
