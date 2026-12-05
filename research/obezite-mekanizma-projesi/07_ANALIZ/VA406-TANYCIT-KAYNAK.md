# VA406 — tanycit kaynakça çeşitlendi (95. tur); matris v342

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-4 tanycit raporu EPMC ve köprü düğümü doğrulamasıyla işlendi; iki null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA403-kanonik-v330.csv'den sıfırdan hesaplandı. 45-kaynak katmanında **tanycit** kaldı (son doğrudan VA389, 42→45). K13: scratch/k13-va406.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **32513737** (2020, PNAS) | Tanycit CatCh | NPY/AgRP + POMC ATP ile depolarize; hipofaji sadece besli/fazda. |
| **34931084** (2021, Nat Metab) | Tanycit insulin R KO | Sistemik IR AMA yeme/enerji **normal**; ghrelin etkisi kayıp, leptin korundu. |
| **40422228** (2025, Cells) | ME Trhde KO | Bazal HPT **değişmedi**, vimentin+ tanycit örtüsü arttı. |

Sonuç: farklı kaynak **45 → 48**; 21 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd843dddcffemPuxiIDzdVZm3e) EPMC core taraması; üç PMID ve purinergik köprü düğümü ana oturumda doğrulandı. Derleme/protokol/yedek adaylar elendi.

## 4. Kopru ve sınırlar
POMC-AgRP, hipotalamus, purinergik ATP, BBB, leptin ve CVO köprüleri; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (yeme/enerji ve HPT null'ları), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan 3V/ME).

## 6. Dürüst kısıt
Optogenetik/viral manipülasyonlar deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v342
| Ölçü | VA403 | VA406 |
|---|---|---|
| Kenar | 3089 | **3110** (+21) |
| Düğüm | 1197 | **1200** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
239 uygulamanın ardından rule 7, tanycit'i 'kan-beyin bariyeri taşıyıcısı' anlatısından çıkarıyor: tanycit uyarımı durum-bağlı hipofaji yaratıyor, insulin reseptörü kaybı yemeyi değiştirmeden sistemik direnç yapıyor ve TRH-enzim kaybı bazal tiroid eksenini korumuyor.

## 9. VA44 → VA406 zinciri
VA44–VA403 → **VA406: tanycit 45→48 kaynağa çıkarıldı; 3110 kenar/1200 düğüm; matris v342**; 45-kaynak katmanı artık boş.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va406_tanycit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
