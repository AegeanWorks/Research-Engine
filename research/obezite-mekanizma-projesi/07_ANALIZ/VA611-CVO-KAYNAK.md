# VA611 — CVO kaynakça çeşitlendi (299. tur); matris v547

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-40 alt-ajan raporu yeniden doğrulandı; susuzluk düğümü olmadığı için köprü kurulmadı, vasküler null ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA610-kanonik-v535.csv'den sıfırdan hesaplandı. CVO 84-kaynak katmanındaydı. K13: scratch/k13-va611.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39607925 (2024, Science)** | Kış uykusu | CVO sessiz, susuzluk **yok**. |
| **38805791 (2024, Auton Neurosci)** | Hipertonik tuz | SFO-OVLT bağlantısı arttı. |
| **37391028 (2023, Neuropharmacology)** | Exendin-4 | CVO'da birikti, damar **null**. |

Sonuç: farklı kaynak **84 → 87**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd663ef8dffexNxX8RvcMxRd2s) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**BBB/hipotalamus** köprüsü yalnızca 37391028'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sincap/insan/fare).

## 6. Dürüst kısıt
Hibernasyon ve ilaç haritalama deneyseldir, öneri değil; mek:susuzluk grafiğe eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA610 | VA611 |
|---|---|---|
| Kenar | 5767 | **5776** (+9) |
| Düğüm | 1812 | **1815** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
445 uygulamanın ardından rule 7, CVO'yu 'susuzluk merkezi' anlatısından çıkarıyor: kış uykusunda sinyal kapanıyor, insanda tuz yüklemesi bağlantıyı artırıyor ve GLP-1 analogları damarı değil CVO'ları işaretliyor.

## 9. VA44 → VA611 zinciri
VA44–VA610 → **VA611: CVO kaynağa çıkarıldı; 84-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va611.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
