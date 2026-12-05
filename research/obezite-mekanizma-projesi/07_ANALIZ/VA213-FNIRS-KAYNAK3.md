# VA213 — fNIRS kaynakça çeşitlendi (3. tur); matris v149

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; aynı uyaranın indüksiyon ve art-tad fazları farklı sinyal veriyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:fNIRS` 14 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET (503/timeout sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42631037** | İnsan | fNIRS içecek astringency'si; **indüksiyon ve art-tad fazları** farklı frontal HbO yanıtları |
| **43005151** | İnsan, n=40 | Çok modlu EEG–fNIRS; **yaşlanmaya bağlı** nörovasküler kuplaj kompleksitesi değişimi |
| **41495620** | Derleme | fNIRS'in nörolojik bozukluklarda sistematik haritalaması + **teknik darboğazlar** |

Sonuç: farklı kaynak sayısı **14 → 17**; 4 kenar eklendi.

## 2. Zaman fazı ve ölçüm sınırı

42631037, aynı uyaranın (astringency) **indüksiyon** ve **art-tad** fazlarında farklı hemodinamik sinyal ürettiğini gösteriyor → `TEMPORAL_CONTEXT`. Bu, serinin "ne zaman ölçüldü?" sorusunun fNIRS kolundaki karşılığı (VA162–163, VA194, VA200, VA207'den sonra).

41495620 ise fNIRS'in teknik darboğazlarını derliyor → `PARTIAL_MEASUREMENT`. Böylece düğüm hem "ölçüm neyi yakalıyor?" (VA192) hem de "hangi fazda ölçüldü?" sorularını taşıyor.

## 3. Dürüst kısıt

- Hiçbir kayıt **fruktoz veya metabolik yük test etmiyor**; fNIRS yöntem/uygulama kanıtı, merkezî iddiaya dolaylı; kapsam notu kaydedildi.
- 41495620 derleme; 42631037 ve 43005151 insan.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v149

| Ölçü | VA212 | VA213 |
|---|---|---|
| Kenar | 1134 | **1138** (+4) |
| Düğüm | 618 | **621** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 88855.0 > iştah 41187.8 > hipotalamus 35092.8 > leptin 25896.5 > POMC-AgRP 17681.8 > inflamasyon 14961.7.

## 5. AIKit iç-işleyiş bulgusu

46 uygulamanın ardından, fNIRS düğümü üç turda üç farklı kanıt tipi kazandı: ilk turda insan metabolik çalışmalar (VA164), ikinci turda olumsuz tat testi (VA192), bu turda faz ayrımı ve teknik sınır. Bir düğümün anlamı, eklenen kaynakların tipiyle **katman katman** oluşuyor. "N kaynak" ifadesi bu katmanlaşmayı gizliyor; tip dağılımı asıl bilgi.

## 6. VA44 → VA213 zinciri

VA44–VA212 → **VA213: fNIRS 14→17 kaynağa çıkarıldı (faz_ayrımı, yaşlı nörovasküler kuplaj, teknik darboğaz PARTIAL; dolaylı bağlantı notu); 1138 kenar/621 düğüm; matris v149**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va213_fnirs_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
