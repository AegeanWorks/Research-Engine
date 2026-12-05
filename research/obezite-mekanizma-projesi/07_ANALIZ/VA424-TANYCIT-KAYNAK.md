# VA424 — tanycit kaynakça çeşitlendi (113. tur); matris v360

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-8 alt-ajan raporu yeniden doğrulandı; leptin/BBB taşıma mekanizmaları ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA423-kanonik-v348.csv'den sıfırdan hesaplandı. 49-kaynak katmanında **tanycit** vardı (son doğrudan VA406, 46→49). K13: scratch/k13-va424.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34325016 (2021, Mol Metab)** | GCK+ tanycit ablasyon | Enerji dengesi bozuldu, yağlılık arttı. |
| **34341568 (2021, Nat Metab)** | LepR-EGFR shuttle | Leptin girişi bloklandığında lipogenez/iştah arttı. |
| **35716660 (2022, Cell Metab)** | Tanycitik liraglutid taşımasi | BBB by-pass; blokaj ilaç etkisini yok etti. |

Sonuç: farklı kaynak **49 → 52**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd815a265ffeY4QRIOZFZ2rqRQ) EPMC core taraması; üç PMID yeniden doğrulandı. Çoğunlukla in-vitro olan yedek aday kullanılmadı.

## 4. Kopru ve sınırlar
**hipotalamus**, **leptin** ve **BBB** köprüleri; fruktoz ölçülmedi (beşli açık korundu).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (LepR kaybı/transsitoz blokajı karşı-yönü), Ö3 TUTTU, Ö4 TUTTU (fare tanycit).

## 6. Dürüst kısıt
Liraglutid deneysel bir ilaçtır, öneri değil; tanycit taşıması fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA423 | VA424 |
|---|---|---|
| Kenar | 3327 | **3342** (+15) |
| Düğüm | 1251 | **1254** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
257 uygulamanın ardından rule 7, tanycit'i 'beyin omurilik sıvısı hücresi' anlatısından çıkarıyor: glukokinazlı tanycitler enerji dengesini kuruyor, LepR-EGFR leptini taşıyıp lipogenezi baskılıyor ve aynı hücreler ilacı BBB'yi by-pass ederek hipotalamusa veriyor.

## 9. VA44 → VA424 zinciri
VA44–VA423 → **VA424: tanycit 49→52 kaynağa çıkarıldı; 49-kaynak katmanında hipotalamik_gliosis ve ürik_asit kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va424_tanycit_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
