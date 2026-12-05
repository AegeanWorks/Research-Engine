# VA609 — BBB kaynakça çeşitlendi (297. tur); matris v545

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-39 alt-ajan raporu yeniden doğrulandı; insan hücresi/fare karşı-yönü ve nedensel null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA608-kanonik-v533.csv'den sıfırdan hesaplandı. BBB 84-kaynak katmanındaydı. K13: scratch/k13-va609.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41604331 (2026, Exp Physiol)** | İnsan sEV | TEER düştü, müdahale **null**. |
| **39457000 (2024, IJMS)** | HFD sıçan | Hipotalamik hasar, nedensellik **yok**. |
| **42620892 (2026, Front Pharmacol)** | İrisin | Sıkı bağlantı geri geldi, blok **geri çevirdi**. |

Sonuç: farklı kaynak **84 → 87**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd66edf7effeTb9uM8tPASKWEC) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus** köprüsü yalnızca 39457000'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan hücresi/sıçan/fare).

## 6. Dürüst kısıt
İn-vitro TEER ve hayvan modelleri deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA608 | VA609 |
|---|---|---|
| Kenar | 5744 | **5756** (+12) |
| Düğüm | 1806 | **1809** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
443 uygulamanın ardından rule 7, BBB'yi 'geçirgenlik tek ölçüdür' anlatısından çıkarıyor: yağ dokusu vezikülleri endoteli zayıflatıyor, yüksek yağlı sıçanda davranış ile bariyer birlikte değişip nedensellik kurulamıyor ve irisin reseptör üzerinden onarım sağlıyor.

## 9. VA44 → VA609 zinciri
VA44–VA608 → **VA609: BBB kaynağa çıkarıldı; 84-kaynak katmanında 6 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va609.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
