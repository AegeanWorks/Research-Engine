# VA140 — 3. düşük-derece turu: SREBP-1c ve ACC; matris v76

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; denetim üçüncü kez çalıştı.

## 1. Hedefler ve bulgular

VA139'dan sonra en seyrek düğümler `mek:SREBP-1c` (3) ve `mek:ACC` (3) idi. Beş yeni kayıt doğrulandı:

| PMID | Bulgular |
|---|---|
| **43030109** | Erkek farelerde pubertal %10 sükroz; karaciğer **ACC ve AMPK fosforilasyonu doğrudan ölçüldü** |
| **42278450** | ccRCC'de **SREBP-aracılı ACLY, ACC, FASN, SCD1** yukarı regülasyonu |
| **42509861** | Sıçanlarda %20 fruktoz, jejunumda **SGLT1/GLUT2/GLUT5** ekspresyonunu artırıyor |
| 42737700 | MASLD'de DNL ve bioaktif lipidlerin insulin sinyalini bozması |
| 43027706 | Yüksek-yağlı sıçanlarda lipogenez gen ekspresyonu |

İki yeni köprü: `SREBP-1c → ACC` (42278450) ve `ACC → AMPK` (43030109). SREBP-1c derecesi **3 → 5**, ACC **3 → 7** çıktı.

⚠ 43030109 sükroz çalışması (fruktoz değil); 42509861 sıçan; 42278450/42737700 derleme. K12e korundu.

## 2. Graf ve matris v76

| Ölçü | VA139 | VA140 |
|---|---|---|
| Kenar | 713 | **725** (+12) |
| Düğüm | 366 | **371** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 33407.9 > hipotalamus 13731.3 > leptin 13158.4 > **iştah 9989.1** > POMC-AgRP 9980.4 > iddia2263 6586.6. İştah artık POMC-AgRP'nin önünde.

## 3. Dürüst kısıt

- 3/5 kayıt derleme/hayvan; biri sükroz (fruktoz-ağırlıklı değil).
- SREBP-1c hâlâ düşük dereceli (5); insan bağlamı zayıf — açık boşluk olarak kalıyor.
- §A.4 korundu; ledger'a yazılmadı.

## 4. AIKit iç-işleyiş bulgusu

Üçüncü uygulamada da düşük-derece denetimi çalıştı: grafik kendi en seyrek düğümlerini seçti, doğru terim bulundu, kenarlar eklendi. Ancak verim azalıyor — ilk turda NOX4'ü 1'den 7'ye çıkarmıştık, bu turda SREBP-1c sadece 5'e çıktı. **Azalan getiri**, kalan seyrek düğümlerin artık gerçekten daha az çalışılmış ya da daha zor erişilebilir olduğunu gösteriyor; yöntem sınırına yaklaşıyor. Bu, sonsuz bir görevin sonu değil, **yöntemin kendi sınırını raporlaması**.

## 5. VA44 → VA140 zinciri

VA44–VA139 → **VA140: SREBP→ACC→AMPK zinciri pekiştirildi, fruktoz→GLUT5 bağırsak kenarı eklendi; 725 kenar/371 düğüm; matris v76**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va140_srebp_acc.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
