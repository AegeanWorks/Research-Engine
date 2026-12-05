# VA428 — CBF kaynakça çeşitlendi (117. tur); matris v364

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-9 alt-ajan raporu yeniden doğrulandı; keton ters-yönü ve perfüzyon null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA427-kanonik-v352.csv'den sıfırdan hesaplandı. 50-kaynak katmanında **CBF** vardı (son köprü VA414, 49→50). K13: scratch/k13-va428.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40214756 (2025, Diabetologia)** | T2D, ASL + PET | Perfüzyon ve glukoz alımı düştü, HOMA-IR ile ters. |
| **42263845 (2026, Metabolism)** | Keton monoester RCT | İnsülin-CBF yanıtı **beklenenin tersine** değişti. |
| **42473186 (2026, J Cereb Blood Flow Metab)** | Beyin MRS, 47 insan | Beyin glukozu atrofiyi öngördü AMA perfüzyon **yok**. |

Sonuç: farklı kaynak **50 → 53**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd80555ffffe5ndKVrnxEN35nX) EPMC core taraması; üç PMID yeniden doğrulandı. SSRI/zayıf köprü/protokol/derleme adaylar elendi.

## 4. Kopru ve sınırlar
Üç **PET_beyin_metabolizma** köprüsü (ASL/pCASL/MRS glukoz); iştah/leptin ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (keton karşı-yönü, perfüzyon null'u), Ö3 TUTTU, Ö4 TUTTU (insan serebral).

## 6. Dürüst kısıt
Keton takviyesi deneyseldir, öneri değil; perfusion ölçümü olmayan kayıt CBF kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA428 | VA428 |
|---|---|---|
| Kenar | 3389 | **3397** (+8) |
| Düğüm | 1263 | **1266** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
261 uygulamanın ardından rule 7, CBF'i 'insülin direncinde azalan bir akış' anlatısından çıkarıyor: ketoz beklenenin tersine bir yanıt veriyor ve beyin glukozunu ölçen çalışma hiç perfüzyon almıyor.

## 9. VA44 → VA428 zinciri
VA44–VA427 → **VA428: CBF 50→53 kaynağa çıkarıldı; 50-kaynak katmanında 7 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va428_cbf_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
