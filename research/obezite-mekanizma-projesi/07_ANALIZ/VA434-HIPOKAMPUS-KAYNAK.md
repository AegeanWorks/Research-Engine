# VA434 — hipokampus kaynakça çeşitlendi (123. tur); matris v370

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-10 alt-ajan raporu yeniden doğrulandı; leptin karşı-yönü ve hipokampal null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA433-kanonik-v358.csv'den sıfırdan hesaplandı. 50-kaynak katmanında **hipokampus** vardı (son doğrudan VA415, 47→50). K13: scratch/k13-va434.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40944384** (2025, Mol Nutr Food Res) | MONW sıçan + perinatal leptin | Transkriptom/bellek bozukluğu önlendi. |
| **38674862** (2024, Nutrients) | Anoreksi sıçan, JAK2/STAT3 | Ventral hipokampus sinyali ters döndü. |
| **41606910** (2025, Food Res Int) | Obez fare, keten tohumu + koşu | Glukoz düzeldi AMA hipokampus **değişmedi**. |

Sonuç: farklı kaynak **50 → 53**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7f8d827ffe7EJIX46696WcK6) EPMC core taraması; üç PMID yeniden doğrulandı. Derleme/Alzheimer modeli/zaten grafikteki adaylar elendi.

## 4. Kopru ve sınırlar
İki **leptin**, iki **iştah** köprüsü; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare).

## 6. Dürüst kısıt
Perinatal leptin ve egzersiz deneyseldir, öneri değil; korelasyonel ifade merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA433 | VA434 |
|---|---|---|
| Kenar | 3462 | **3475** (+13) |
| Düğüm | 1281 | **1284** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
267 uygulamanın ardından rule 7, hipokampus'u 'metabolik hasarın sabit hedefi' anlatısından çıkarıyor: perinatal leptin koruyor, ventral hipokampus sinyali iyileşme sırasında ters yöne geçiyor ve metabolik iyileşme hipokampal ölçümlere yansımayabiliyor.

## 9. VA44 → VA434 zinciri
VA44–VA433 → **VA434: hipokampus 50→53 kaynağa çıkarıldı; 50-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va434_hipokampus_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
