# VA407 — ChREBP kaynakça çeşitlendi (96. tur); matris v343

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-5 alt-ajan raporu yeniden doğrulandı; izoform null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA406-kanonik-v331.csv'den sıfırdan hesaplandı. 46-kaynak katmanında **ChREBP** vardı (son doğrudan VA391, 43→46). K13: scratch/k13-va407.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35041621** (2022, JCI Insight) | ChREBPβ KO | Çok az etki; BAT beyazlaşmasını **önlemedi** (karşı-yön). |
| **34784250** (2021, Sci Signal) | TRβ1/ChREBP hepatosit KO | Tiroid hormonu ChREBP aracılı DNL'yi uyardı, KO etkiyi bozdu. |
| **36432414** (2022, Nutrients) | 587 Meksika kadını, MLXIPL | rs3812316 x ALA alımı TG ilişkisi; doku mRNA. |

Sonuç: farklı kaynak **46 → 49**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd83aac64ffeI4XXaBD6BKL5GZ) EPMC core taraması; üç PMID yeniden doğrulandı. ChREBP ölçmeyen/derleme/protokol adaylar elendi.

## 4. Kopru ve sınırlar
İki **DNL** köprüsü; izoform null'u tek başına; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (ChREBPβ null'u), Ö3 TUTTU, Ö4 TUTTU (fare/insan karaciğer-adipoz).

## 6. Dürüst kısıt
CRISPR ve diyet etkileşimi deneyseldir, öneri değil; genotip ilişkisi nedensel değil. Ledger'a yazılmadı.

## 7. Graf ve matris v343
| Ölçü | VA406 | VA407 |
|---|---|---|
| Kenar | 3110 | **3120** (+10) |
| Düğüm | 1200 | **1203** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
240 uygulamanın ardından rule 7, ChREBP'i 'tek aktif izoform' anlatısından çıkarıyor: β izoformu büyük ölçüde gereksiz, tiroid sinyali ChREBP üzerinden lipogenezi yönetiyor ve insan varyantı diyet yağ asidiyle etkileşiyor.

## 9. VA44 → VA407 zinciri
VA44–VA406 → **VA407: ChREBP 46→49 kaynağa çıkarıldı; 3120 kenar/1203 düğüm; matris v343**; 46-kaynak katmanında 3 düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va407_chrebp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
