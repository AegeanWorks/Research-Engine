# VA705 - tanycit kaynakca cesitlendi (395. tur); matris v641

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-56 alt-ajan raporu yeniden dogrulandi; astrosit ve DMH karsi-yonlari ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA704-kanonik-v629.csv'den sifirdan hesaplandi. tanycit 101-kaynak katmanindaydi. K13: scratch/k13-va705.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39903117 (2025, PNAS)** | T3 sinyali | Tanycitte **artti**, astrositte sinirlandi. |
| **40113020 (2025, FRBM)** | Shh | ARC hasari **onarildi**. |
| **38690647 (2024, J Exp Biol)** | Uyanma | Tanycit **_once** aktiv, DMH null. |

Sonuç: farklı kaynak **101 → 104**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3d6c3d7ffeXsBNrQnvn1qeEf) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Hipotalamus, astrosit, POMC-AgRP, CVO ve BBB koprupleri; glukoz dugumu eklenmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/hamster).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; leptin tasima dogrudan olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA704 | VA705 |
|---|---|---|
| Kenar | 6863 | **6877** (+14) |
| Düğüm | 2094 | **2097** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
539 uygulamanin ardindan rule 7, tanycit'i 'sadece bariyer hucresi' anlatisindan cikariyor: ayni tiroid sinyali astrositte sinirlenirken tanycitte büyüyor, hasar sonrasi AgRP devresini geri getiriyor ve uyanmada klasik merkezlerden once isiklanıyor.

## 9. VA44 → VA705 zinciri
VA44-VA704 -> VA705: tanycit kaynaga cikarildi; 101-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va705.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
