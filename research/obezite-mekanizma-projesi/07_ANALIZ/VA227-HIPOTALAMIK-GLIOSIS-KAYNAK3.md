# VA227 — Hipotalamik gliosis kaynakça çeşitlendi (3. tur); matris v163

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; geri dönüşüm gerçek ama nedeni tartışmalı.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:hipotalamik_gliosis` 16 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **33741533** | Sıçan RYGB | **Kilo kaybından bağımsız** hipotalamik iltihap/ER stresi iyileşmesi; leptin sinyali, mikroglia reaktivitesi |
| **31695063** | Sıçan ARC RNA-seq | RYGB glial belirteçleri (Gfap/Aif1/Timp1) **geri çeviriyor** — ama kilo-eşleşmiş sham aynı imzayı gösteriyor |
| **37559092** | Sıçan 3xTg-AD | Hipotalamik iltihapta **cinsiyet farkları** |

Sonuç: farklı kaynak sayısı **16 → 19**; 5 kenar eklendi.

## 2. Çelişki

İki çalışma geri dönüşümü doğruluyor ama nedeni konusunda çelişiyor:

- 33741533 (2021), iyileşmenin **kilo kaybından bağımsız** olduğunu bildiriyor.
- 31695063 (2019), kilo-eşleşmiş sham grubunun **aynı geri dönüşüm imzasını** gösterdiğini — yani belirleyicinin cerrahi değil **kilo kaybı** olduğunu bildiriyor.

Bu yüzden 31695063 `PARTIAL_MEASUREMENT` olarak kaydedildi: gliosis geri dönüyor, ama **hangi müdahalenin** sağladığı belirsiz. Graf, çelişen iki kayıt aynı düğümde saklayarak tek bir "RYGB gliosis'i düzeltir" cümlesinin önüne geçiyor.

## 3. Cinsiyet

37559092 hipotalamik iltihabın cinsiyete göre değiştiğini gösteriyor → `PARTIAL_MEASUREMENT`. Bu, BB (VA221), mikroglia (VA220), astrosit (VA222) ve GLUT5'ten sonra cinsiyet boyutunun gliosis kolunda da görülmesi.

## 4. Dürüst kısıt

- İkisi sıçan, biri fare; insansal RYGB verisi yok.
- Cerrahi/model mekanizması; §A.4 tedavi önerisi değil.
- 37559092 Alzheimer modeli, obezite/fruktoz değil — bağlam farkı, kapsam notu.
- §A.4 korundu; ledger'a yazılmadı.

## 5. Graf ve matris v163

| Ölçü | VA226 | VA227 |
|---|---|---|
| Kenar | 1197 | **1202** (+5) |
| Düğüm | 660 | **663** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 102406.6 > iştah 45959.6 > hipotalamus 38215.3 > leptin 27970.4 > POMC-AgRP 18889.3 > inflamasyon 16793.0. Graf **1200 kenar** eşiğini aştı.

## 6. AIKit iç-işleyiş bulgusu

60 uygulamanın ardından rule 7, **çelişki** tipini de düzenli olarak kaydediyor: sadece karşı-yön (KHK, FGF21) değil, aynı yöndeki iki bulgunun **neden** farklı yorumlandığı da (`PARTIAL_MEASUREMENT`). Graf, literatürdeki ihtilafı silemez ama onu görünür kılar — "geri dönüşüm var mı?" sorusuna "var, ama kimin etkisiyle olduğu tartışmalı" yanıtı verilir.

## 7. VA44 → VA227 zinciri

VA44–VA226 → **VA227: hipotalamik gliosis 16→19 kaynağa çıkarıldı (RYGB geri dönüşümü, kilo-kaybı tartışması, cinsiyet farkları); 1202 kenar/663 düğüm; matris v163**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va227_gliosis_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
