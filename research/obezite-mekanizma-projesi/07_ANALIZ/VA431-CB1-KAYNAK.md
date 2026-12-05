# VA431 — CB1 kaynakça çeşitlendi (120. tur); matris v367

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-10 alt-ajan raporu yeniden doğrulandı; CB1 normalleşmesi ve 2-AG karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA430-kanonik-v355.csv'den sıfırdan hesaplandı. 50-kaynak katmanında **CB1** vardı (son doğrudan VA411, 47→50). K13: scratch/k13-va431.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40135380** (2025, Phytother Res) | Fare, kahve kabuğu polifenolü | CB1-seramid DNL eksenini baskıladı. |
| **41883411** (2026, Front Nutr) | Dişi sıçan, kenevir yağı | CB1 aşırı ifadesini normalleştirdi. |
| **42298563** (2026, Lipids Health Dis) | İnsan, sleeve gastrektomi | 2-AG arttı AMA metabolizma düzeldi. |

Sonuç: farklı kaynak **50 → 53**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7f94768ffeLHr8TQZhDCYwCi) EPMC core taraması; üç PMID yeniden doğrulandı. Hipertansiyon/ödül/NAE/derleme/zaten grafikteki adaylar elendi.

## 4. Kopru ve sınırlar
Üç **DNL**, bir **fruktoz/sükroz**, bir **iştah** köprüsü; merkezi ölçüm bazılarında yok.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan/insan).

## 6. Dürüst kısıt
Polifenol/kenevir yağı deneyseldir, öneri değil; karaciğer CB1 merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA430 | VA431 |
|---|---|---|
| Kenar | 3420 | **3436** (+16) |
| Düğüm | 1272 | **1275** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
264 uygulamanın ardından rule 7, CB1'i 'blokajı her zaman faydalı reseptör' anlatısından çıkarıyor: kenevir yağı aşırı ifadeyi düzeltiyor, insan zayıflamasında 2-AG yükseliyor ve etki karaciğer kompartmanında yoğunlaşıyor.

## 9. VA44 → VA431 zinciri
VA44–VA430 → **VA431: CB1 50→53 kaynağa çıkarıldı; 50-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va431_cb1_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
