# VA129 — Tanycit köprüleri: G6PC ve leptin artık aynı devrede; matris v65

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; çoğu kayıt hayvan/derleme, insan kanıtı değil.

## 1. Yeni kaynak taraması

`fructose + tanycyte/GLUT2 + hypothalamus` ve `circumventricular organ + feeding` sorguları **7 yeni kayıt** verdi; tamamı EPMC core abstract ile doğrulandı.

## 2. Üç ana köprü

| Köprü | Kaynak | Anlamı |
|---|---|---|
| **`mek:G6PC → mek:tanycit`** | PMID 41476944 — G6Pase sistemi astrosit ve tanycitlerde; "`In tanycytes, G6Pase is essential for promoting food…`" | VA123'te karaciğer odaklı eklenen G6PC düğümü ilk kez CNS hücrelerine bağlandı |
| **`mek:leptin → mek:tanycit → mek:POMC-AgRP`** | PMID 36949050 — median eminence tanycitleri pencere kapillere uzanıp **leptin** dahil metabolik sinyallere yanıt veriyor; PMID 35198055 / 28623340 — tanycit monokarboksilatları POMC nöronlarını etkiliyor, GK baskılanması yem davranışını değiştiriyor | VA128'de çözülen BBB istisnası ile leptin algısı **aynı devrede** birleşti |
| **`mek:istah_davranis ← mek:tanycit`** | 35198055, 28623340, 25859240 | Tanycit sinyali doğrudan yem davranışına bağlandı |

Ek olarak PMID 34063911 (leptin sinyal eksikliği → beyin ultrastrüktürel yeniden modelling, dişi fare) ve 30983961 (GKRP/GK tanycit lokalizasyonu) bağlandı.

## 3. Neden önemli

Daha önce haritada iki ayrı dünya vardı: (a) karaciğer merkezli şeker/enerji metabolizması (KHK, ChREBP, G6PC, DNL), (b) hipotalamus/iştah/leptin. VA128'de BBB istisnası, VA129'da ise **tanycit** bu iki dünyayı birbirine bağlayan ortak arayüz oldu. Kan kaynaklı metabolic sinyal → pencereli kapiller → tanycit → POMC/AgRP → iştah zinciri artık grafiğin bir parçası.

⚠ 7 kaydın 5'i sıçan/fare, 2'si derleme. **İnsan tanycit kanıtı bu turda yok**; K12e korundu.

## 4. Graf ve matris v65

| Ölçü | VA128 | VA129 |
|---|---|---|
| Kenar | 570 | **590** (+20) |
| Düğüm | 315 | **322** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 27186.9 > hipotalamus 10499.3 > leptin 10342.0 > POMC-AgRP 8382.2 > iştah 6428.1 > iddia2263 5764.4. Hipotalamus ile leptin arasındaki fark 157 puana indi — yine kenar seçimine duyarlı.

## 5. Dürüst kısıt

- Core abstract düzeyi; tam metin değil.
- 3 köprü kenarı (`VA129-kopuler.csv`) aynı kaynaklardan geliyor; bağımsız çoğaltma sınırlı.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

VA123'te G6PC'yi karaciğer literatüründen eklemiştik; VA129'da aynı düğümün beyin glia'sında da kritik olduğunu gördük. Bir düğümün **hangi organ bağlamında** kurulduğu, onun hangi bağlantıları görebileceğini belirliyor. Tek bağlamlı düğümler, başka kaynak hattı açılana kadar yanlış yerleştirilmiş gibi duruyor.

## 7. VA44 → VA129 zinciri

VA44–VA128 → **VA129: tanycit arayüzü G6PC ve leptin'i POMC/iştah devresine bağladı; 7 doğrulama, 20 kenar; 590 kenar/322 düğüm; matris v65**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va129_tanycit_kopru.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
