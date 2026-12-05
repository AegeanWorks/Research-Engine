# VA660 - CBF kaynakca cesitlendi (350. tur); matris v596

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-48 alt-ajan raporu yeniden dogrulandi; uc null/karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA659-kanonik-v584.csv'den sifirdan hesaplandi. CBF 93-kaynak katmanindaydi. K13: scratch/k13-va660.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37340286 (2024, Endocrine)** | T2DM ASL | Insulin ile hipoperfuzyon. |
| **36973931 (2023, J Nutr Health Aging)** | Obezite olcumleri | Alti sekizinde **null**. |
| **36072887 (2022, Front Hum Neurosci)** | FTO | Bolgesel artis, etkilesim **null**. |

Sonuç: farklı kaynak **93 → 96**; 7 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4f6e66effens8RBYrezrCYPO) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
RS_fMRI koprusu yalnizca 37340286'da.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (null/karsi-yon), O3 TUTTU, O4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel kohortlar, fruktoz olculmedi; nedensellik kurulmaz. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA659 | VA660 |
|---|---|---|
| Kenar | 6348 | **6355** (+7) |
| Düğüm | 1959 | **1962** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
494 uygulamanin ardindan rule 7, CBF'i 'tek obezite olcusu' anlatisindan cikariyor: insulin direnciyle dusuyor, sadece iki antropometrik olcum onemli ve genotip etkisi beklenenin tersine.

## 9. VA44 → VA660 zinciri
VA44-VA659 -> VA660: CBF kaynaga cikarildi; 93-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va660.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
