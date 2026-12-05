# VA443 — ürik_asit kaynakça çeşitlendi (132. tur); matris v379

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-12 alt-ajan raporu yeniden doğrulandı; allopurinol null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA442-kanonik-v367.csv'den sıfırdan hesaplandı. 52-kaynak katmanında **ürik_asit** kaldı (son doğrudan VA426, 49→52). K13: scratch/k13-va443.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42545761 (2026, Kidney360)** | Allopurinol RCT, 71 donör | Ürat düştü AMA fayda yok. |
| **40641858 (2025, J Clin Med Res)** | Dotinurad kohort | Ürat düşüşü metabolik iyileşmeyle ilişkili. |
| **42940323 (2026, Foods)** | Resveratrol + fruktoz fare | Ürat düştü, mikrobiyota değişti. |

Sonuç: farklı kaynak **52 → 55**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7dea34effexkZBGvVcCBltVC) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/derleme/yedek adaylar elendi.

## 4. Kopru ve sınırlar
**fruktoz** ve **iltihap** köprüleri; KHK/DNL/endojen yol ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (allopurinol null'u), Ö3 TUTTU, Ö4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Allopurinol/dotinurad/resveratrol deneyseldir, öneri değil; ürat merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA442 | VA443 |
|---|---|---|
| Kenar | 3594 | **3605** (+11) |
| Düğüm | 1308 | **1311** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
276 uygulamanın ardından rule 7, ürik_asit'i 'fruktozun kaçınılmaz sonucu' anlatısından çıkarıyor: üratı düşürmek tek başına fayda vermiyor, URAT1 inhibisyonu sistemik belirtilerle ilişkileniyor ve fruktoz modelinde mikrobiyota aracılık ediyor.

## 9. VA44 → VA443 zinciri
VA44–VA442 → **VA443: ürik_asit 52→55 kaynağa çıkarıldı; 52-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va443_urik_asit_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
