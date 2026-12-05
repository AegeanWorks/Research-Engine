# VA474 — ürik_asit kaynakça çeşitlendi (163. tur); matris v410

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-17 alt-ajan raporu yeniden doğrulandı; yağ asidi ve karaciğer null'ları ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA473-kanonik-v398.csv'den sıfırdan hesaplandı. ürik_asit katmanındaydı (son doğrudan VA458). K13: scratch/k13-va474.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35879786 (2022, Arthritis Res Ther)** | Ürat düşürme + lipoliz | Serbest yağ asitleri düştü. |
| **34487756 (2021, Diabetes Res Clin Pract)** | Endojen fruktoz/KHK | Ürat ile ilişkili, korelasyonel. |
| **37497724 (2024, Clin Exp Rheumatol)** | Gut + FibroScan | Yağ uratla **ilişkili değil**. |

Sonuç: farklı kaynak **58 → 61**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd78923e6ffehVIl8mPXtHd6OA) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**iltihap/DNL**, **endojen_fruktoz_yolu/fruktoz/KHK** köprüleri ve bir DNL null'u.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/hücre).

## 6. Dürüst kısıt
Ürat düşürücü ilaçlar deneyseldir, öneri değil; korelasyon nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA473 | VA474 |
|---|---|---|
| Kenar | 4023 | **4039** (+16) |
| Düğüm | 1401 | **1404** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
307 uygulamanın ardından rule 7, ürik_asit'i 'fruktozun sabit sonucu' anlatısından çıkarıyor: ürat düşünce lipoliz azalıyor, endojen fruktoz sadece korelasyonel ve gut yağlanması ürattan bağımsız görünüyor.

## 9. VA44 → VA474 zinciri
VA44–VA473 → **VA474: ürik_asit kaynağa çıkarıldı; 58-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va474.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
