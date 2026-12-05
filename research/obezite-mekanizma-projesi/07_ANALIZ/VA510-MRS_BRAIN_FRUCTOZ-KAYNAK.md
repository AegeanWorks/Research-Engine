# VA510 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (199. tur); matris v446

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-23 alt-ajan raporu yeniden doğrulandı; fruktoz-özgülük sınırı korundu.

## 1. Denetim ve hedef seçimi
Denetim VA509-kanonik-v434.csv'den sıfırdan hesaplandı. MRS_BRAIN_FRUCTOZ 66-kaynak katmanındaydı. K13: scratch/k13-va510.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **31001674 (2019, Diabetologia)** | T1D beyin glutamat | HbA1c ile ilişkili. |
| **12149510 (2002, Pediatr Res)** | Oral keton | BBB geçişi MRS ile görüldü. |
| **16987249 (2006, J Neurochem)** | Kronik hipoglisemi | Beyin glukozu arttı. |

Sonuç: farklı kaynak **66 → 69**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7357a6cffe8DuQySX6Mqm1Sx) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Desteklenen PET/CBF/fruktoz köprüsü **yok**.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan).

## 6. Dürüst kısıt
Keton ve klamp deneyseldir, öneri değil; glutamat/glukoz sinyali fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA509 | VA510 |
|---|---|---|
| Kenar | 4538 | **4548** (+10) |
| Düğüm | 1509 | **1512** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
343 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'u büyütmeye devam ediyor ama fruktoz iddiasını genişletmiyor: glutamat hiperglisemiyi, keton alternatif yakıtı ve beyin glukozu kronik hipoglisemiyi yansıtıyor.

## 9. VA44 → VA510 zinciri
VA44–VA509 → **VA510: MRS_BRAIN_FRUCTOZ kaynağa çıkarıldı; 66-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va510.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
