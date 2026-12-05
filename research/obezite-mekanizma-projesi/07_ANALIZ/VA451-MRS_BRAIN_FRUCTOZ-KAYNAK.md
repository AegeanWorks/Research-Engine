# VA451 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (140. tur); matris v387

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-13 alt-ajan raporu yeniden doğrulandı; fruktoz-özgülük sınırı ve glukoz kolu null'u korundu.

## 1. Denetim ve hedef seçimi
Denetim VA450-kanonik-v375.csv'den sıfırdan hesaplandı. 54-kaynak katmanında **MRS_BRAIN_FRUCTOZ** vardı (son doğrudan VA437, 51→54). K13: scratch/k13-va451.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40633732 (2025, Biol Psychiatry CNNI)** | Keton monoester + MRS | Keton etkili, glukoz kolu **null**. |
| **40163169 (2025, Neurochem Res)** | STZ T1D sıçan beyin MRS | Ketonlar nörotransmiterlerle ilişkili. |
| **42031083 (2026, NeuroImage)** | T2DM default mode MRS | HbA1c zıt yönlü ilişkiler. |

Sonuç: farklı kaynak **54 → 57**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7d09440ffeEYmcTq3NyG8Qot) EPMC core taraması; üç PMID yeniden doğrulandı. Karaciğer/ex-vivo/derleme adaylar elendi.

## 4. Kopru ve sınırlar
İki **PET_beyin_metabolizma** köprüsü (yöntemsel); hiçbir kayıt beyin fruktozu ölçmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (glukoz null'u), Ö3 TUTTU (fruktoz yok), Ö4 TUTTU (insan/sıçan beyni).

## 6. Dürüst kısıt
Keton takviyesi deneyseldir, öneri değil; keton/glutamat sinyali fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA450 | VA451 |
|---|---|---|
| Kenar | 3689 | **3701** (+12) |
| Düğüm | 1332 | **1335** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
284 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'u büyütmeye devam ediyor ama fruktoz iddiasını genişletmiyor: keton etkisi izokalorik glukozda görülmüyor, diyabetik beyin ketonları nörotransmiterlerle bağlanıyor ve HbA1c zıt yönlü metabolit ilişkileri veriyor.

## 9. VA44 → VA451 zinciri
VA44–VA450 → **VA451: MRS_BRAIN_FRUCTOZ 54→57 kaynağa çıkarıldı; 54-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va451_mrs_brain_fruktoz_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
