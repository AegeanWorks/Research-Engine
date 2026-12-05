# VA702 - POMC-AgRP kaynakca cesitlendi (392. tur); matris v638

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-55 alt-ajan raporu yeniden dogrulandi; yeme/glukoz ayrismasi ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA701-kanonik-v626.csv'den sifirdan hesaplandi. POMC-AgRP 100-kaynak katmanindaydi. K13: scratch/k13-va702.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42736279 (2026, Nat Commun)** | İnsan transkriptom | AgRP/POMC **ayri** reseptörler. |
| **39643082 (2025, Mol Metab)** | GPCR | Yeme ile glukoz **ayristi**. |
| **42902516 (2026, Adv Sci)** | POMC + korku | Tehdit altinda yeme **baskilandi**. |

Sonuç: farklı kaynak **100 → 103**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3f145c3ffe1eNMevilstxDdT) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc hipotalamus, iki iştah koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Transkriptom ve kemogenetik deneyseldir, oneri degildir; fruktoz olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA701 | VA702 |
|---|---|---|
| Kenar | 6831 | **6843** (+12) |
| Düğüm | 2085 | **2088** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
536 uygulamanin ardindan rule 7, POMC-AgRP'yi 'tek iştah devresi' anlatisindan cikariyor: insan nöronlari farkli reseptörler tasiyor, yeme ile glukoz ayri yollarla yonetiliyor ve POMC korku altinda yemeyi kesiyor.

## 9. VA44 → VA702 zinciri
VA44-VA701 -> VA702: POMC-AgRP kaynaga cikarildi; 100-kaynak katmani bosaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va702.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
