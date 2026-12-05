# VA476 — FGF21 kaynakça çeşitlendi (165. tur); matris v412

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-17 alt-ajan raporu yeniden doğrulandı; glukoz karşı-yönü ve KO null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA475-kanonik-v400.csv'den sıfırdan hesaplandı. FGF21 katmanındaydı (son doğrudan VA462). K13: scratch/k13-va476.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **25685689 (2015, Mol Metab)** | İnsan fruktoz yükü | FGF21 3.4 kat arttı, glukoz etkisiz. |
| **24733293 (2014, PLoS One)** | Hepatosit glukagon | mRNA artmadan sekresyon arttı. |
| **35303074 (2022, Endocrinology)** | Karaciğer FGF21 KO | Glukoz/lipoliz **değişmedi**. |

Sonuç: farklı kaynak **59 → 62**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd788d3e7ffejuGqO6V6D6tMD7) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz**, **AMPK** ve bir **DNL null** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan/fare).

## 6. Dürüst kısıt
Fruktoz yükü ve genetik KO deneyseldir, öneri değil; plazma FGF21 merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA475 | VA476 |
|---|---|---|
| Kenar | 4056 | **4066** (+10) |
| Düğüm | 1407 | **1410** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
309 uygulamanın ardından rule 7, FGF21'i 'stres hepatokini' anlatısından çıkarıyor: fruktoz/glukoz ayrışıyor, sekresyon mRNA olmadan artıyor ve akut kayıp hiçbir metabolik sonuç vermiyor.

## 9. VA44 → VA476 zinciri
VA44–VA475 → **VA476: FGF21 kaynağa çıkarıldı; 59-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va476.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
