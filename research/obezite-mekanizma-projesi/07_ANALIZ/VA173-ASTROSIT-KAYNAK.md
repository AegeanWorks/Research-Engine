# VA173 — Astrosit düğümü kaynakça çeşitlendi; matris v109

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; ilk insan birincil astrosit kaydı bile konusunda sınırlandırılır.

## 1. Hedef

Yedinci kural altıncı kez uygulandı: `mek:astrosit` (11 kenar, **8 farklı kaynak**). Beş kaynak EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **40055943** | **İnsan postmortem** | Prader-Willi sendromu SCN'sinde **GFAP+ astrositlerde** ve AVP nöronlarında seçici değişim |
| **41082168** | Derleme | Hipotalamik astrositler besin/hormon/sirkadiyen sinyalleri algılıyor |
| **42332783** | Derleme | Astrosit–nöron metabolik kupleri, laktat mekik, yaşlanma |
| **42037991** | Derleme | Obezite adipose–brain ekseni; hipotalamus/hipokampusta astrosit reaktivitesi |
| **42188030** | Derleme | PPP/PFK1; astrosit–nöron glikoliz ayrımı (astrosit merkezli değil) |

Sonuç: farklı kaynak sayısı **8 → 13**; 5 kenar eklendi.

## 2. İlk insan kaydın sınırı

40055943 bu düğümün **ilk insan birincil kaydı** — ama:

- Prader-Willi sendromu hastaları; fruktoz yüklemesi veya obezite müdahalesi **yok**.
- SCN (sirkadiyen çekirdek), hipotalamusun enerji-dengesi bölgeleri **değil**.
- Postmortem gözlem; nedensel değil.

Bu yüzden `EVIDENCE_LINK` olarak eklendi, raporda ve `VA173-yapi.csv`'de açıkça sınırlandırıldı. "İnsan astrosit kanıtı var" ifadesi doğru, ama "fruktoz insan astrositini değiştirir" ifadesi bu kayıtla **desteklenmiyor**.

## 3. Tekrar eden ret

**42782771** (T2D hipotalamusu snRNA-seq) ikinci kez reddedildi — bu tur astrosit düğümü için de arandı, ama özette "astrocyte" geçmiyor. Aynı kaynak VA170'de mikroglia için, şimdi astrosit için uygun değil; iki ayrı düğüm için aynı disiplin uygulandı.

## 4. Graf ve matris v109

| Ölçü | VA172 | VA173 |
|---|---|---|
| Kenar | 953 | **958** (+5) |
| Düğüm | 479 | **484** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 53945.2 > iştah 26487.9 > hipotalamus 20256.7 > leptin 19261.1 > POMC-AgRP 13677.9 > inflamasyon 10699.3.

## 5. Dürüst kısıt

- Dört yeni kaynak derleme; tek birincil veri postmortem PWS.
- 42188030 astrosit merkezli olmadığı için yalnızca `REVIEW_LINK` aldı.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

Yedinci kural altı uygulamada da çalıştı. Ama tekrar eden bir örüntü var: **yeni kaynak sayısı arttıkça, kaynağın merkezî iddiayla olan mesafesi de artıyor**. 40055943 insan astrosit verisi ama PWS/SCN; 42188030 glikoliz derlemesi ama nöron merkezli. Kaynakları saymak kolay, ilgiyi ölçmek zor. Graf, "var" ile "bu iddiaya delalet eder" arasındaki ayrımı kayıt düzeyinde korumalı.

## 7. VA44 → VA173 zinciri

VA44–VA172 → **VA173: astrosit 8→13 bağımsız kaynağa çıkarıldı (ilk insan postmortem kayıt PWS/SCN ile sınırlandı); 958 kenar/484 düğüm; matris v109**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va173_astrosit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
