# VA449 — ChREBP kaynakça çeşitlendi (138. tur); matris v385

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-13 alt-ajan raporu yeniden doğrulandı; negatif geri besleme ve koruyucu karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA448-kanonik-v373.csv'den sıfırdan hesaplandı. 54-kaynak katmanında **ChREBP** vardı (son doğrudan VA429, 50→54). K13: scratch/k13-va449.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40073115 (2025, Sci Adv)** | MLX fosforilasyonu | G6P ChoRE bağlanmasını baskılıyor. |
| **39626011 (2024, Sci Signal)** | Them1, BAT/BeAT | ChREBP'in kendi lipogenezini frenliyor. |
| **39885014 (2025, Diabetologia)** | CD4 T + böbrek | ChREBP ekseni koruyucu çıktı. |

Sonuç: farklı kaynak **54 → 57**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7d0e522ffeONLna0Ke3ihl1l) EPMC core taraması; üç PMID yeniden doğrulandı. Docking/derleme/yayınlanmış adaylar elendi.

## 4. Kopru ve sınırlar
İki **DNL**, bir **iltihap** köprüsü; fruktoz doğrudan ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (negatif geri besleme, koruyucu karşı-yön), Ö3 TUTTU, Ö4 TUTTU (moleküler/fare).

## 6. Dürüst kısıt
Genetik manipülasyon deneyseldir, öneri değil; moleküler mekanizma merkezi iştah iddiası değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA448 | VA449 |
|---|---|---|
| Kenar | 3664 | **3675** (+11) |
| Düğüm | 1326 | **1329** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
282 uygulamanın ardından rule 7, ChREBP'i 'şekeri yağa çeviren anahtar' anlatısından çıkarıyor: kendi aktivitesi G6P ile baskılanıyor, indüklediği Them1 lipogenezi frenliyor ve bağışıklık hücresinde koruyucu rol üstleniyor.

## 9. VA44 → VA449 zinciri
VA44–VA448 → **VA449: ChREBP 54→57 kaynağa çıkarıldı; 54-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va449_chrebp_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
