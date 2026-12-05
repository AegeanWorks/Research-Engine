# VA579 — BBB kaynakça çeşitlendi (265. tur); matris v515

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-34 alt-ajan raporu yeniden doğrulandı; hücre-tipi ayrışması ve bariyer/lipid null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA578-kanonik-v503.csv'den sıfırdan hesaplandı. BBB 79-kaynak katmanındaydı. K13: scratch/k13-va579.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41352005 (2025, Biomed Pharmacother)** | İnsan BBB hücreleri | Oksisterol etkisi hücreye özgü. |
| **40600293 (2025, J Agric Food Chem)** | Triptofan | Klaidün geri geldi, FFAR3 şart. |
| **42746205 (2026, Front Pharmacol)** | APOC3 siRNA | Lipid düştü, kaçak **null**. |

Sonuç: farklı kaynak **79 → 82**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6a4ae99ffe33Xi6JyGKijkNl) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iltihap** köprüsü; hipotalamus/leptin/fruktoz desteklenmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan hücresi/fare).

## 6. Dürüst kısıt
Hücre kültürü ve diyet deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA578 | VA579 |
|---|---|---|
| Kenar | 5393 | **5404** (+11) |
| Düğüm | 1716 | **1719** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
413 uygulamanın ardından rule 7, BBB'yi 'tek bir bariyer' anlatısından çıkarıyor: oksisteroller endotelde ve perisitte farklı çalışıyor, triptofan sıkı bağlantıları endotelyal FFAR3 ile kuruyor ve lipid düşürmek bariyer sızıntısını onarmıyor.

## 9. VA44 → VA579 zinciri
VA44–VA578 → **VA579: BBB kaynağa çıkarıldı; 79-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va579.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
