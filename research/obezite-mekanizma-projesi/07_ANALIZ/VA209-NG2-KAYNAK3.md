# VA209 — NG2-glia kaynakça çeşitlendi (3. tur); matris v145

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; OPC biyolojisi merkezî iddiaya dolaylı bağlı.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:NG2_glia` 14 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET (birkaç 503 sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42902401** | Fare | Yaşlanmayla fibroblast birikimi, demiyelinize lezyonlarda **oligodendrosit onarımını dışlıyor** |
| **42600544** | **İnsan hOPC + fare** | Diosgenin, MMP-9/2 → TGFβ–Smad2/3 yoluyla mikroglia ve OPC'de remiyelinasyonu artırıyor |
| **43001639** | Sıçan + hücre | **P2X7–NLRP3** kompleksi OPC piroptozunu sürüyor; kostunolid P2X7'i modüle ediyor |

Sonuç: farklı kaynak sayısı **14 → 17**; 3 kenar eklendi.

## 2. Kapsam sınırı

Üç kaynağın hiçbiri **fruktoz veya metabolik yük test etmiyor** — saf OPC/remiyelinasyon biyolojisi. Bu, düğümün merkezî fruktoz iddiasına bağlantısını **dolaylı** kılıyor ve kapsam notu olarak kaydedildi. Serinin son 40 turdaki eğilimi bu: düşük kaynaklı düğümler büyürken içerik giderek spesifik hücre biyolojisine kayıyor.

Buna karşılık 42600544 ve 43001639 ilaç mekanizmaları içeriyor; §A.4 uyarınca bunlar **tedavi önerisi değil**, yalnızca mekanizma kanıtı olarak okundu.

## 3. Dürüst kısıt

- 42902401 ve 43001639 hayvan; 42600544 insan hOPC transplantı + fare modeli.
- Hiçbirinde fruktoz ölçümü yok.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v145

| Ölçü | VA208 | VA209 |
|---|---|---|
| Kenar | 1119 | **1122** (+3) |
| Düğüm | 606 | **609** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 86332.2 > iştah 39243.2 > hipotalamus 33104.7 > leptin 25244.1 > POMC-AgRP 17303.1 > inflamasyon 14697.4.

## 5. AIKit iç-işleyiş bulgusu

42 uygulamanın ardından rule 7 hâlâ üretken ama ürettiği kanıtın **türü** değişti: artık çoğunlukla "düğümün var olduğunu ve karmaşık bir biyolojiye sahip olduğunu" gösteren kayıtlar geliyor; merkezî iddiayı doğrudan destekleyen kayıtlar azalıyor. Bu bir kural hatası değil, kuralın uygulandığı alanın doğal sonucu. Raporlarda "N kaynak" demek yerine "hangi tür kanıt eklendi?" sorusunu sormak gerekiyor — aksi hâlde grafın büyümesi yanıltıcı olur.

## 6. VA44 → VA209 zinciri

VA44–VA208 → **VA209: NG2-glia 14→17 kaynağa çıkarıldı (yaşlanma/fibroblast, insan hOPC, P2X7-NLRP3 piroptoz; dolaylı bağlantı notu); 1122 kenar/609 düğüm; matris v145**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va209_ng2_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
