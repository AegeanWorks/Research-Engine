# VA204 — Poliyol yolu kaynakça çeşitlendi (3. tur); matris v140

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; AKR1B1 genetiği insan nefropatisinde incelendi.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:poliyol_yolu` 13 kaynaklı en düşük gruptaydı. EPMC bu turda toplu sorgularda zaman aşımı verdi; tek kayıt HTTPS GET ile doğrulama yapıldı. Üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42353810** | **İnsan, n=578** | Yunan kohortu (190 DN + 150 T2DM + 238 kontrol); **AKR1B1 varyantları** ile diyabetik nefropati ilişkisi, genetik analiz + meta-analiz |
| **40837338** | Fare | Mikroglial **AKR1B1/poliyol yolu** diyabetik nöropatik ağrıda; aucubin mikroglial glikolizi tersine çeviriyor |
| **42386885** | İnsan SFB hücre | Glukozamin, **AKR1B1 ve SORD** poliyol yolunu reprogramlayarak anti-enflamatuar etki yapıyor |

Sonuç: farklı kaynak sayısı **13 → 16**; 3 kenar eklendi.

## 2. İnsan genetiği

42353810, düğümün daha önceki insan kanıtlarına (40321666 SORD epigenetiği, 42429375 mikroglia) bir genetik katman ekliyor: AKR1B1 varyantlarının diyabetik nefropatiyle ilişkisi. Bu, ALDOB/HFI genetiğiyle karşılaştırılabilir — poliyol yolu enzimlerinin insan hastalığındaki genetik rolü.

Önceki turda GLUT5 için SLC2A5 varyantlarının malabsorpsiyonu **açıklamadığı** gösterilmişti (35387598). Burada AKR1B1 için bir ilişki aranıyor; her iki durumda da genetik kanıt tek başına nedensellik kurmuyor ama düğümün kapsamını tanımlıyor.

## 3. Dürüst kısıt

- 42353810 korelasyonel genetik ilişki; nedensel değil.
- 40837338 ilaç (aucubin) mekanizması; §A.4 tedavi önerisi değil.
- 42386885 hücre kültürü, romatoid artrit bağlamı; fruktoz yüklemesi yok.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v140

| Ölçü | VA203 | VA204 |
|---|---|---|
| Kenar | 1101 | **1104** (+3) |
| Düğüm | 591 | **594** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 83205.3 > iştah 37242.2 > hipotalamus 31423.9 > leptin 23836.9 > POMC-AgRP 16875.9 > inflamasyon 13989.7.

## 5. AIKit iç-işleyiş bulgusu

Altyapı notu: EPMC toplu sorgular bu turda zaman aşımı verdi; doğrulama tek kayıt GET ile yapıldı. Kanıt aynı ama erişim yolu değişti — yöntem provenansa kaydedildi. 37 uygulama sonra kural hâlâ üretken; ama kayıtlar giderek daha spesifik dokulara (böbrek, mikroglia, sinoviyal fibroblast) yayılıyor. Düğüm büyürken merkezî fruktoz iddiasıyla bağlantısı giderek dolaylı hâle geliyor.

## 6. VA44 → VA204 zinciri

VA44–VA203 → **VA204: poliyol yolu 13→16 kaynağa çıkarıldı (insan AKR1B1 nefropati genetiği, mikroglial poliyol, sinoviyal reprogram); 1104 kenar/594 düğüm; matris v140**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va204_poliyol_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
