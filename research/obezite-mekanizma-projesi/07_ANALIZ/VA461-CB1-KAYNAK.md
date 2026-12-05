# VA461 — CB1 kaynakça çeşitlendi (150. tur); matris v397

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-15 alt-ajan raporu yeniden doğrulandı; kilo/iştah ayrışması ve hormon null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA460-kanonik-v385.csv'den sıfırdan hesaplandı. CB1 katmanındaydı (son doğrudan VA444). K13: scratch/k13-va461.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **15864349 (2005, JCI)** | Karaciğer CB1 KO | Obezite direnci, yeme aynı. |
| **11298451 (2001, Nature)** | Leptin/endokannabinoid | Hipotalamik eCB obezitede yüksek. |
| **41439716 (2025, PNAS)** | İnsan/sıçan esrar | Hiperfaji var, iştah hormonu aynı. |

Sonuç: farklı kaynak **56 → 59**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7a6f627ffeaaEE8ew8wqQNYu) EPMC core taraması; üç PMID yeniden doğrulandı. Rimonabant/derleme/ex-vivo adaylar elendi.

## 4. Kopru ve sınırlar
Bir **DNL**, üç **hipotalamus/iştah**, bir **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan/sıçan).

## 6. Dürüst kısıt
CB1 KO ve esrar deneyseldir, öneri değil; karaciğer DNL merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA460 | VA461 |
|---|---|---|
| Kenar | 3836 | **3853** (+17) |
| Düğüm | 1362 | **1365** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
294 uygulamanın ardından rule 7, CB1'i 'yalnızca iştah reseptörü' anlatısından çıkarıyor: karaciğer lipogenezi yeme değişmeden obeziteyi sürüyor, leptin hipotalamik eCB'yi düzenliyor ve esrar ödül değerini artırıp hormonları değiştirmiyor.

## 9. VA44 → VA461 zinciri
VA44–VA460 → **VA461: CB1 kaynağa çıkarıldı; 56-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va461_cb1_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
