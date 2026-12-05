# VA174 — Hipokampus kaynakça çeşitlendi; matris v110

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; izokalorik tasarım, "fruktoz etkisi" iddiasını güçlendirir.

## 1. Hedef

Yedinci kural yedinci kez uygulandı: `mek:hipokampus` (14 kenar, **9 farklı kaynak**). Beş kaynak EPMC core abstract ile doğrulandı — hepsi hipokampusu doğrudan ölçüyor:

| PMID | Tür | Bulgular |
|---|---|---|
| **41076980** | Fare | Yüksek yağlı/fruktozlu diyet; **kesitsel + boylamsal MRI** (14 hafta, 6 ay); arka hipokampusta hacim azalması |
| **40018732** | Sıçan | HFHF + STZ T2D modeli; **3 / 6 / 9 / 12 ay** multimodal MRI, bölgesel beyin azalmaları |
| **42936480** | Fare 5xFAD | Fruktoz, hipokampus/hipotalamusta **C3** ve mikroglia iltihabi genlerini artırıyor; DHA/NR tersine çeviriyor |
| **42446595** | Sıçan | Anne **izokalorik** glukoz vs fruktoz diyeti, dorsal–ventral hipokampus olgunlaşması |
| **42195997** | Fare | HFFD **14 hafta**, polisakkarit müdahalesi, bağırsak–karaciğer–beyin ekseni |

Sonuç: farklı kaynak sayısı **9 → 14**; 8 kenar eklendi (4'ü `ANIMAL_MECHANISM`, 2'si `TEMPORAL_CONTEXT`, 2'si yeniden kullanım/kanıt).

## 2. İzokalorik tasarımın önemi

42446595, glukoz ve fruktozu **izokalorik** (eşit kalorili) olarak veriyor. Bu, "fruktoz grubu daha fazla kalori aldı, etki bundan" karıştırıcısını kontrol ediyor. Seride fruktoz etkisi iddiası için en güçlü tasarım özelliklerinden biri bu; kaydın bu yönü `VA174-yapi.csv`'de ayrıca işaretlendi.

Ayrıca 42446595 grafte zaten vardı (`mek:fruktoz`'a `ANIMAL_MECHANISM`) ama hipokampus düğümüne kenarı yoktu — meşru yeniden kullanım (VA172'deki 37907746 ile aynı disiplin).

## 3. Graf ve matris v110

| Ölçü | VA173 | VA174 |
|---|---|---|
| Kenar | 958 | **966** (+8) |
| Düğüm | 484 | **488** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 55623.5 > iştah 26739.7 > hipotalamus 20351.0 > leptin 19371.3 > POMC-AgRP 13787.4 > inflamasyon 10804.7.

## 4. Dürüst kısıt

- Beş yeni kaynağın **tamamı hayvan**; insan birincil hipokampus verisi bu turda eklenmedi.
- 42936480 ve 42195997 müdahale içeriyor (DHA/NR, polisakkarit) — bunlar **mekanizma kanıtı**, tedavi önerisi değil (§A.4).
- 41076980'de etki "arka hipokampus" ile sınırlı; yaygın hipokampal atrofi iddiası değil.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Yedinci kural yedi uygulamada da çalıştı. Bu tur farklı bir öğretti: **kaynak sayısını artırmak bazen iddianın kalitesini de artırır** — 42446595'in izokalorik tasarımı ve 41076980/40018732'nin boylamsal MRI'ları, yalnızca "bir çalışma daha" değil, daha iyi kontrol edilmiş kanıt. Ama hepsi hâlâ hayvan; insan boyutu eksik. Kaynak çeşitliliği, tür çeşitliliğinin yerine geçmez.

## 6. VA44 → VA174 zinciri

VA44–VA173 → **VA174: hipokampus 9→14 bağımsız kaynağa çıkarıldı (izokalorik kontrol + boylamsal MRI); 966 kenar/488 düğüm; matris v110**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va174_hipokampus_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
