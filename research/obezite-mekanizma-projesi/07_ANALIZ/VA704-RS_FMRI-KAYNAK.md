# VA704 - RS_fMRI kaynakca cesitlendi (394. tur); matris v640

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-56 alt-ajan raporu yeniden dogrulandi; normallestirme/negatif korelasyon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA703-kanonik-v628.csv'den sifirdan hesaplandi. RS_fMRI 101-kaynak katmanindaydi. K13: scratch/k13-va704.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **33950216 (2021, JCEM)** | VSG | Putamen baglantisi **normallesti**. |
| **41110647 (2025, NeuroImage)** | HOMA-IR | Baglanti **azaldi**. |
| **42063965 (2026, Front Neurosci)** | PWS | Yerel artis, global **azalis**. |

Sonuç: farklı kaynak **101 → 104**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3d6f54bffepKEwit7vgHoqku) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Tek iştah koprusu 33950216'da; CBF ve gida-cue koprusu kurulmadi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel kohortlar; fruktoz ve leptin olculmedi; PWS'te iştah skoru yok. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA703 | VA704 |
|---|---|---|
| Kenar | 6853 | **6863** (+10) |
| Düğüm | 2091 | **2094** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
538 uygulamanin ardindan rule 7, dinlenme durumu fMRI'ı 'tek bir baglanti imzasi' anlatisindan cikariyor: cerrahi asiri baglantiyi düzeltiyor, insulin direnci baglantıyı dusuruyor ve PWS'te yerel/global yonler ayrışıyor.

## 9. VA44 → VA704 zinciri
VA44-VA703 -> VA704: RS_fMRI kaynaga cikarildi; 101-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va704.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
