# VA521 — CVO kaynakça çeşitlendi (210. tur); matris v457

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-25 alt-ajan raporu yeniden doğrulandı; ob/ob erişkin null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA520-kanonik-v445.csv'den sıfırdan hesaplandı. CVO 68-kaynak katmanındaydı. K13: scratch/k13-va521.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **36963496 (2023, J Biol Chem)** | AP glukoz algısı | HFD yanıtı köreltti. |
| **29250032 (2017, Front Endocrinol)** | Amilin/leptin | Eriskin ob/ob'ta fark **yok**. |
| **27688997 (2016, Mol Metab)** | Amilin nörojenez | Antagonist blokladı. |

Sonuç: farklı kaynak **68 → 71**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd71a02e6ffehznGoCVsW5atQz) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **BBB**, bir **leptin/hipotalamus**, bir **iştah** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare).

## 6. Dürüst kısıt
Lezyon ve antagonist deneyseldir, öneri değil; CVO şeker yanıtı merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA520 | VA521 |
|---|---|---|
| Kenar | 4682 | **4697** (+15) |
| Düğüm | 1542 | **1545** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
354 uygulamanın ardından rule 7, CVO'yu 'sabit sensör' anlatısından çıkarıyor: yağlı diyet area postrema glukoz algısını köreltiyor, leptin/amlin gelişimde etkili olup erişkin ob/ob'da telafi ediliyor ve amilin yeni nöron üretiyor.

## 9. VA44 → VA521 zinciri
VA44–VA520 → **VA521: CVO kaynağa çıkarıldı; 68-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va521.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
