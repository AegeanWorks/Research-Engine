# VA171 — GLUT5 düğümü kaynakça çeşitlendi; matris v107

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; karsit bulgu da kanıttır, abartılmaz ama silinmez de.

## 1. Hedef

Yedinci kural dördüncü kez uygulandı: `mek:GLUT5` (10 kenar, **7 farklı kaynak**). Altı kaynak EPMC core abstract ile doğrulandı — hepsinin özetinde açıkça **GLUT5 / SLC2A5** geçiyor:

| PMID | Tür | Bulgular |
|---|---|---|
| **40500435** | Fare | Yaşamın ilk döneminde yüksek fruktoz → mikroglial fagositoz bozukluğu; **GLUT5/SLC2A5 delesyonu bozukluğu tamamen geri çeviriyor** (nedensel kanıt) |
| **41408829** | Fare | Kahverengi yağ dokusunda fruktoz alımı **ChREBP ve GLUT5'ten bağımsız** → karsit/olumsuz bulgu |
| **37674366** | Derleme (2023) | GLUT5 yapısı, fonksiyonları, hastalıklar, potansiyel uygulamalar |
| **34884473** | Fare | SIM-A9 ve birincil mikroglia'da glukoz, **Slc2a5/GLUT5 ekspresyonunu** düzenliyor |
| **33008107** | Derleme (2020) | Koroid pleksus epitelinde GLUT5/GLUT8/GLUT9 fruktoz ve ürat taşıma |
| **28740135** | Maya | İnsan GLUT5 inhibitör/aktivatör tarama sistemi |

Sonuç: farklı kaynak sayısı **7 → 13**; 8 kenar eklendi.

## 2. Karsit bulgunun kaydı

41408829, GLUT5'in **gerekli olmadığı** bir dokuyu (kahverengi yağ) gösteriyor. Bu, "GLUT5 her yerde fruktoz alımını belirler" iddiasını yanlışlar nitelikte. Bunu yok saymak yerine `PARTIAL_MEASUREMENT` olarak ekledik — tıpkı VA168'deki 42082725 gibi. Bir düğümün kaynak çeşitliliği artarken karsit kanıtı da taşıması, grafın dürüstlüğünün parçası.

## 3. Bir ret daha

**43030183** (Caco-2 hücreleri), **42664326** (intestinal fruktoz katabolizması), **42658300** (birincil rat astrositleri) doğrulandı — ancak tam özetlerinde GLUT5/SLC2A5 geçmiyor. Fruktoz mekanizmasıyla ilgili olsalar da GLUT5 düğümüne bağlanmaları doğrudan değil; **eklenmediler**.

## 4. Graf ve matris v107

| Ölçü | VA170 | VA171 |
|---|---|---|
| Kenar | 938 | **946** (+8) |
| Düğüm | 468 | **474** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 51682.3 > iştah 25633.4 > hipotalamus 19900.6 > leptin 18573.3 > POMC-AgRP 13397.9 > inflamasyon 10953.2.

## 5. Dürüst kısıt

- 40500435, 41408829, 34884473 hayvan; 28740135 maya; 37674366 ve 33008107 derleme. İnsan birincil veri yok.
- 40500435'te GLUT5 delesyonu **mikroglia'ya özgü**; sistemik delesyon değil.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

Bu tur, seride ilk kez **nedensel** bir kayıt ekledi: 40500435'te GLUT5 delesyonu fenotipi tamamen geri çeviriyor. Çoğu önceki kenar korelasyonel veya derlemeydi. Aynı turda karsit bir bulguyu (41408829) da kaydettik. Ders: kaynak çeşitliliği arttıkça graf sadece "daha çok kanıt" değil, **daha iyi türden kanıt** da kazanabilir — ama yalnızca karsit olanı da aynı özenle tutarsak.

## 7. VA44 → VA171 zinciri

VA44–VA170 → **VA171: GLUT5 7→13 bağımsız kaynağa çıkarıldı, nedensel mikroglia delesyonu + karsit BAT bulgusu eklendi; 946 kenar/474 düğüm; matris v107**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va171_glut5_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
