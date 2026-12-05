# VA219 — ChREBP kaynakça çeşitlendi (4. tur); matris v155

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; ChREBP metabolik stresde çalışıyor, gebelikte değil.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:ChREBP` 15 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **41983435** | Fare | β-hücre ChREBP KO; **metabolik stres** (S961/HFD) altında proliferasyon, **gebelikte proliferasyon yok** |
| **42060612** | **İnsan LUAD hücre** | ChREBP-α/β izoformları; dominant-negatif ChREBP koloni oluşumunu ve migrasyonu azaltıyor |
| **40725179** | Fare DEN modeli | **4 / 12 / 36 hafta**; sistemik vs hepatosit-spesifik ChREBP KO, izoformlar |

Sonuç: farklı kaynak sayısı **15 → 18**; 5 kenar eklendi.

## 2. Bağlam ayrışması

41983435, aynı hücre tipinde (β-hücre) ChREBP'nin **metabolik stres** altında proliferasyonu sürdürdüğünü ama **gebelikte** aynı etkiyi göstermediğini buluyor. Yani ChREBP "β-hücre proliferasyonunu artırır" cümlesi bağlama bağlı. `PARTIAL_MEASUREMENT` olarak kaydedildi.

Serinin "aynı faktör farklı bağlamda farklı" teması bir kez daha: AMPK akut/kronik, CBF rezilyans/disfonksiyon, gliosis geri dönüşüm, şimdi ChREBP stres/gebelik.

40725179'daki 4/12/36 hafta tasarımı `TEMPORAL_CONTEXT` kenarı kazandırdı.

## 3. Dürüst kısıt

- 41983435 ve 40725179 hayvan; 42060612 hücre kültürü.
- Kanser/ilaç bağlamı; §A.4 tedavi önerisi değil, mekanizma kanıtı.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v155

| Ölçü | VA218 | VA219 |
|---|---|---|
| Kenar | 1161 | **1166** (+5) |
| Düğüm | 636 | **639** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 95635.7 > iştah 42687.8 > hipotalamus 36716.6 > leptin 26398.6 > POMC-AgRP 18168.7 > inflamasyon 15458.5.

## 5. AIKit iç-işleyiş bulgusu

52 uygulamanın ardından, belirsizlik tipleri yeni bir örnek daha kazandı: ChREBP'de **bağlam ayrışması** (stres vs gebelik). Düğüm artık çok sayıda mekanizmayı, doku, zaman ve bağlamı bir arada taşıyor. "ChREBP X yapar" diye tek cümle kurulamıyor — graf bunu ayrı kenar tipleriyle ifade ediyor. Kayıt sayısı arttıkça iddia basitleşmiyor, **ayrışıyor**; bu, grafin doğru davranışı.

## 6. VA44 → VA219 zinciri

VA44–VA218 → **VA219: ChREBP 15→18 kaynağa çıkarıldı (β-hücre stres/gebelik ayrışması PARTIAL, insan LUAD izoformları, 4/12/36 hafta karaciğer); 1166 kenar/639 düğüm; matris v155**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va219_chrebp_kaynak4.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
