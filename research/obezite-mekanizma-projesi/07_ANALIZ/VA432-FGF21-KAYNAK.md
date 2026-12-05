# VA432 — FGF21 kaynakça çeşitlendi (121. tur); matris v368

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-10 alt-ajan raporu yeniden doğrulandı; serum/TG karşı-yönü ve merkezi KLB null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA431-kanonik-v356.csv'den sıfırdan hesaplandı. 50-kaynak katmanında **FGF21** vardı (son doğrudan VA412, 47→50). K13: scratch/k13-va432.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39611214** (2025, Diabetes Obes Metab) | 159 obez çocuk, GCKR MR | TG ile serum FGF21 arttı (karşı-yön). |
| **33411693** (2021, JCI Insight) | Karaciğer/nöron KLB KO | Merkezi KLB lipid sonucu için gerekli değil. |
| **31668386** (2019, Mol Metab) | FGF21 KO + LGG, %30 fruktoz | Faydalar KO'da kayboldu; 5. ve 12. hafta zıt. |

Sonuç: farklı kaynak **50 → 53**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7f92c70ffeQXp1UsSEBDEwF4) EPMC core taraması; üç PMID yeniden doğrulandı. Derleme/protokol/VA412 kayıtları elendi.

## 4. Kopru ve sınırlar
Üç **DNL** köprüsü, bir **fruktoz**, bir **ChREBP** köprüsü; hipotalamus ölçümü null.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/fare).

## 6. Dürüst kısıt
MR genetik araçtır, müdahale değil; probiyotik deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA431 | VA432 |
|---|---|---|
| Kenar | 3436 | **3450** (+14) |
| Düğüm | 1275 | **1278** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
265 uygulamanın ardından rule 7, FGF21'i 'lipogenezi baskılayan koruyucu hormon' anlatısından çıkarıyor: obezitede TG ile birlikte yükseliyor, merkezi KLB lipid etkilerinde gereksiz ve fruktoz karaciğerinde fayda yalnızca FGF21 varsa görülüyor.

## 9. VA44 → VA432 zinciri
VA44–VA431 → **VA432: FGF21 50→53 kaynağa çıkarıldı; 50-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va432_fgf21_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
