# VA203 — KHK kaynakça çeşitlendi (2. tur); matris v139

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; aynı hedefe iki müdahale farklı mekanizma kullanıyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:KHK` 13 kaynaklı en düşük gruptaydı. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **40358849** | **İnsan, n=65** | **İlk insan** KHK inhibitörü LY3522348 faz 1; güvenlik, farmakokinetik, farmakodinamik |
| **39418102** | Fare | KHK **knockdown vs inhibitör ayrışıyor**: siRNA DNL'yi azaltıyor, inhibitör yağ asidi oksidasyonunu artırıyor |
| **37892451** | Fare | Fruktokinaz eksikliği **iyi huylu/tercih edilir**; HFI'da endojen fruktoz poliyol yoluyla üretiliyor |

Sonuç: farklı kaynak sayısı **13 → 16**; 4 kenar eklendi.

## 2. "KHK baskılanması" tek bir şey değil

39418102 bu turun en önemli kaydı: aynı enzimi hedefleyen iki farklı müdahale **farklı metabolik yollar** kullanıyor. Genetik knockdown de novo lipogenezi azaltırken, farmakolojik inhibitör yağ asidi oksidasyonunu artırıyor. Yani "KHK'yı baskılamak" tek bir mekanizma değil; müdahale türüne göre sonuç değişiyor. `PARTIAL_MEASUREMENT` olarak kaydedildi.

Bu, serinin "aynı hedef, farklı devre" temasının (GLP1R NTS/AP, CB1 splanksnik/vagal, AMPK akut/kronik) bir başka örneği.

## 3. Dürüst kısıt

- 40358849 ilaç çalışması; §A.4 uyarınca mekanizma kanıtı, tedavi önerisi değil.
- 39418102 ve 37892451 hayvan.
- 39932807 (HFI ilaç inhibisyonu) doğrulandı ama core abstract'te veri yoktu, **eklenmedi**.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v139

| Ölçü | VA202 | VA203 |
|---|---|---|
| Kenar | 1097 | **1101** (+4) |
| Düğüm | 588 | **591** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 82219.5 > iştah 36747.1 > hipotalamus 31283.8 > leptin 23768.2 > POMC-AgRP 16794.4 > inflamasyon 13925.8.

## 5. AIKit iç-işleyiş bulgusu

36 uygulamanın ardından, kaynak yoğunluğu kuralının en değerli çıktısı hâlâ **ayrım**: tek bir düğüm etiketinin altında birden fazla mekanizma var ve her yeni kayıt bunlardan birini açığa çıkarıyor. Graf, bunları ayrı kenar tipleriyle tutarak "KHK → X" gibi tek yönlü bir özeti imkânsız kılıyor. Bu, iddianın zayıflaması değil, **doğru tanımlanması**.

## 6. VA44 → VA203 zinciri

VA44–VA202 → **VA203: KHK 13→16 kaynağa çıkarıldı (ilk insan inhibitör çalışması, knockdown/inhibitör ayrışması, benign eksiklik); 1101 kenar/591 düğüm; matris v139**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va203_khk_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
