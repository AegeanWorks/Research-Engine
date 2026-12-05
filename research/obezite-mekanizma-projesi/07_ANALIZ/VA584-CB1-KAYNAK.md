# VA584 — CB1 kaynakça çeşitlendi (272. tur); matris v520

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-35 alt-ajan raporu yeniden doğrulandı; CB1 ölçülmeyen kayıt null olarak tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA583-kanonik-v508.csv'den sıfırdan hesaplandı. CB1 80-kaynak katmanındaydı. K13: scratch/k13-va584.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39050819 (2024, Research)** | Rezistin | CB1R+ hücreler insülin direncini taşıdı. |
| **40368157 (2025, Metabolism)** | Periferik inhibitör | Yeme azalması **mütevazi**. |
| **39547267 (2025, J Nutr Biochem)** | Anne obezitesi | CB2 değişti, CB1 **ölçülmedi**. |

Sonuç: farklı kaynak **81 → 84**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd69ad8dcffeAREzGaUzJpi0nd) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**iştah** kısmi ve **bağırsak-beyin** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (CB1 null), Ö3 TUTTU, Ö4 TUTTU (insan/fare/sıçan).

## 6. Dürüst kısıt
İlaçlar deneyseldir, öneri değil; CB1 ölçülmeyen kayıt reseptör kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA583 | VA584 |
|---|---|---|
| Kenar | 5459 | **5470** (+11) |
| Düğüm | 1731 | **1734** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
418 uygulamanın ardından rule 7, CB1'i 'merkezi iştah reseptörü' anlatısından çıkarıyor: insan plaklarında rezistinle eşleşiyor, beyin dışındaki inhibitörler yemeği az değiştirerek metabolizmayı düzeltiyor ve anne obezitesinde bağırsakta CB2 değişirken CB1 hiç ölçülmüyor.

## 9. VA44 → VA584 zinciri
VA44–VA583 → **VA584: CB1 kaynağa çıkarıldı; 80-kaynak katmanında 7 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va584.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
