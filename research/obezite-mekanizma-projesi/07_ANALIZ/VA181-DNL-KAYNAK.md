# VA181 — DNL düğümü kaynakça çeşitlendi; matris v117

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; ≥8 eşiğindeki son 5-kaynaklı düğüm temizlendi.

## 1. Hedef

Yedinci kural on dördüncü kez uygulandı: `mek:DNL` (de novo lipogenez, 9 kenar, **5 farklı kaynak**). Altı kaynak EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **42094865** | **İnsan, n=31** | Çift-kör, paralel-kol **10 hafta** glukoz vs fruktoz içeceği; fruktoz-özgü plazma metabolit değişimleri |
| **41698947** | İnsan + fare | GCN5, SREBP1c promotorunu asetilleyerek **DNL**'yi sürüklüyor (MASLD) |
| **40499904** | Fare | ASO ile substrat akısı kısıtlaması; kontrol farelerde DNL'de **azalma eğilimi ama anlamsız** |
| **40604307** | Derleme | DNL ölçümü ve dört çözülmemiş paradoks: zamanlama, asetil-CoA ve NADPH kaynakları |
| **30246717** | İnsan HepG2 | Fruktoz ER stresi/XBP-1 üzerinden ChREBP/SREBP1c ve lipojenik enzimleri artırıyor |
| **41408829** | Fare | Kahverengi yağ dokusu fruktoz alımı **DNL'yi artırmıyor** (grafte zaten vardı) |

Sonuç: farklı kaynak sayısı **5 → 11** (6 yeni); 7 kenar eklendi.

## 2. İki olumsuz sonuç

40499904'te DNL düşüş eğilimi var ama istatistiksel olarak anlamsız; 41408829'da fruktoz alımına karşın DNL artmıyor. İkisi de `PARTIAL_MEASUREMENT` olarak kaydedildi. İkincisi aynı zamanda **yeniden kullanım**: VA171'de GLUT5 düğümüne bağlanmıştı, şimdi DNL düğümüne de bağlandı — aynı makale iki düğümde olumsuz sonucu temsil ediyor.

Bu, serinin olumsuz sonuç birikimini sürdürüyor: graf artık **33 `PARTIAL_MEASUREMENT`** kenarı taşıyor.

## 3. Graf ve matris v117

| Ölçü | VA180 | VA181 |
|---|---|---|
| Kenar | 1002 | **1009** (+7) |
| Düğüm | 514 | **519** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 65063.5 > iştah 29730.8 > hipotalamus 22203.0 > leptin 20175.5 > POMC-AgRP 14625.9 > inflamasyon 11545.3.

## 4. Dürüst kısıt

- 42094865 insan birincil ama **keşifsel metabolomik**; n=31 ve nominal düzeltilmiş p değerleri.
- 41698947 ve 40499904 hayvan; 30246717 hücre kültürü; 40604307 derleme.
- 42094865'in etkisi §A.4 uyarınca **diyet önerisi değil**, yalnızca maruziyet karşılaştırması.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Yedinci kural, ≥8 eşiğinde 4 ve 5 kaynaklı tüm düğümleri temizledi; artık bu eşikte yeni hedef yok. On dört uygulamanın özeti: kural hiçbir zaman "kanıt ekle" demedi, her zaman "bu düğümün iddiası kaç bağımsız kaynağa dayanıyor?" diye sordu. Cevap bazen yeni destek (VA162–164), bazen meşru hipotez (VA161), bazen de **karşı kanıt** (VA177, VA178, bu tur) oldu. Bir keşif kuralının olgunluğu, ürettiği cevapların çeşitliliğinde.

## 6. VA44 → VA181 zinciri

VA44–VA180 → **VA181: DNL 5→11 kaynağa çıkarıldı (10 haftalık insan fruktoz-glukoz trialı + iki olumsuz sonuç PARTIAL_MEASUREMENT ile); ≥8 eşiğindeki 4 ve 5 kaynaklı katmanlar tamamlandı; 1009 kenar/519 düğüm; matris v117**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va181_dnl_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
