# VA47 — Birleşik grafın yapısı: kopru dugumleri ve baglanmamış noktalar

**Tarih:** 2026-11-22
**Önceki:** VA46 birlesik grafi (3.638 kenar, 1.708 dugum, 11 bilesen). Bu rapor o grafin **karakterize edilmemis** kismini inceler: 10 kucuk bilesen ve dereceye ek olarak **betweenness merkeziligi** + **topluluk tespiti**.
**Kural:** Ledger'a yazmaz; VA46 CSV'sini okur.

**Ciktilar:**
- [`cikti/VA47-baglanmamis-bilesenler.csv`](cikti/VA47-baglanmamis-bilesenler.csv) — 10 bilesen
- [`cikti/VA47-kopru-dugumleri.csv`](cikti/VA47-kopru-dugumleri.csv) — betweenness siralaması (ilk 60)
- [`cikti/VA47-topluluklar.csv`](cikti/VA47-topluluklar.csv) — 60 topluluk
- [`betik/va47_yapi_analizi.py`](betik/va47_yapi_analizi.py) — deterministik jenerator (3 cikti da bit-for-bit tekrarlanabilir)

## 1. Hâlâ bağlanmamış noktalar — 10 küçük bilesen (56 dugum)

Her biri **tek bir "yetim" PMID + 4–7 iddia** seklinde; ana aga (C0, 1.652 dugum) baglanmiyor:

| Bilesen | Boyut | PMID | Iddialar | Özel |
|---|---|---|---|---|
| C1 | 8 | 22782848, 7565970 | 1042,1043,1045,1347,1348,1665 | |
| C2 | 6 | 30883194 | 1275,1399,1622,968,974 | |
| C3 | 6 | 34766696 | 1002,1017,1509,1577,1710 | |
| C4 | 6 | 42335027 | 1285,1545,1625,1806,979 | |
| **C5** | **5** | **21106594** | 432,791,798,800 | ✅ **zamanlararası PMID ama ana aga bagli değil** |
| C6 | 5 | 06366464 | 1294,1979,2012,2044 | |
| C7 | 5 | 31968118 | 1244,1246,1614,1797 | |
| C8 | 5 | 38644683 | 1121,1193,1556,1561 | |
| C9 | 5 | 40532872 | 1303,1605,1606,1789 | |
| C10 | 5 | 41739765 | 1038,1343,1662,1674 | |

**En önemli bulgu:** **C5**, VA45'in 6 zamanlararası PMID'inden biri olan **21106594**'u içeriyor — yani iki dönemi (1-481 ↔ 600-885) kendi içinde birleştiriyor ama **ana veri agina hiç baglanmiyor**. Bu, "kopru gibi görünüp aslında ayrı bir ada olan" tek nokta. Diger 9 bilesende ne VA44 ortak PMID'i ne de zamanlararası PMID var — saf yalıtık kümeler.

## 2. Gerçek köprü düğümleri — betweenness vs derece

Derece (kaç bağlantı) ile betweenness (kaç en kısa yolun üzerinde) farklı şeyler ölçer. İlk 11:

| Sıra | Düğüm | Betweenness | Derece | Derece sırası | Fark |
|---|---|---|---|---|---|
| 1 | `mek:leptin` | 494.026 | 679 | 2 | +1 |
| 2 | `mek:fruktoz` | 442.361 | 740 | 1 | −1 |
| 3 | `mek:POMC-AgRP` | 425.146 | 403 | 4 | +1 |
| 4 | `mek:hipotalamus` | 392.862 | 665 | 3 | −1 |
| 5 | `mek:inflamasyon` | 56.242 | 111 | 5 | 0 |
| **6** | **`iddia:929`** | **33.627** | **3** | **794** | **+788** |
| 7 | `PMID:38078870` | 19.465 | 11 | 14 | +7 |
| 8 | `mek:ER-stres` | 18.705 | 39 | 6 | −2 |
| **9** | **`iddia:1943`** | **18.040** | **2** | **866** | **+857** |
| 10 | `PMID:42360635` | 16.436 | 7 | 53 | +43 |
| 11 | `PMID:35441470` | 11.819 | 8 | 34 | +23 |

**İki ayrı köprü tipi:**

1. **Yüksek derece + yüksek betweenness** (ilk 5): leptin, fruktoz, POMC-AgRP, hipotalamus, inflamasyon. Bunlar hem çok bağlantılı hem çok yolun üzerinde — veriyi bir arada tutan **ortak sorular**. Sürpriz değil ama şimdi niceliksel olarak doğrulandı.
2. **Düşük derece + yüksek betweenness** (iddia 929, 1943 ve birkaç PMID): derece sıralamasında 794. ve 866. sırada olmalarına rağmen betweenness'ta 6. ve 9. sıradalar. **Derece merkezliği bu düğümleri tamamen gizliyordu.**

- **iddia 929** — ilaç kesilmesi sonrası metabolik rebound / C4S nöromatriks skarı; yalnızca 3 bağlantısına rağmen (PMID 35441470, 38078870 vb.) ayrı kümeleri birleştiren gerçek biryapısal kavşağı.
- **iddia 1943** — mastositozda DXA/kemik sonlanımı; 2 bağlantı ile 18.040 betweenness.

⚠ §A.4: ilaç adları (semaglutid, tirzepatid, retatrutid) yalnızca kaynak künyesidir, öneri değildir.

## 3. Topluluklar

Etiket-yayılımı ile **60 topluluk** bulundu. En büyükleri:

| Topluluk | Boyut | Örnek üyeler |
|---|---|---|
| 1 | 1.071 | PMID 19523445 (fruktoz→laktat), 00651001, 03247114 … |
| 2 | 209 | iddia 1044, 1046, 1089 … |
| 3 | 25 | PMID 23520469, 25943740, 38452767 … |
| 4 | 22 | **PMID 17728716** (zamanlararası), 22201683 … |
| 5 | 20 | PMID 15111494, 34341568, 41507035 … |
| 6 | 14 | PMID 03974139, iddia 1928–1976 |
| 7 | 13 | PMID 19665974, 36725979 … |
| **8** | **12** | **PMID 40316705**, 40452923, 41710159; iddia 1869, 2750, 2751, 2753, 2754 |

**Dikkat çekici:** VA44'ün "tek gerçek mekanistik köprüsü" olarak işaretlediği **PMID 40316705** (tanisit Cx43→ATP→adenozin→A1R→AgRP/NPY), ana toplulukta değil **12 düğümlük ayrı bir toplulukta** (C8). Yani bu literatürdeki en güçlü mekanizma, veri setinin geri kalanından yapısal olarak ayrı duruyor — tam da "insan köprüsü açık" bulgusuyla uyumlu.

## 4. VA44 → VA45 → VA46 → VA47 zinciri

| | VA44 | VA45 | VA46 | VA47 |
|---|---|---|---|---|
| Soru | iplikler var mı? | veri bağlı mı? | iplikler bağlı mı? | **kim gerçekten köprü, kim bağlı değil?** |
| Yöntem | ortak PMID | kenar listesi | BFS yolları | **Brandes betweenness + topluluk** |
| Sonuç | 5 iplik | %97 tek bileşen | 10/10 iplik çifti bağlı | **2 gizli köprü + 1 yanıltıcı ada + 60 topluluk** |

## 5. Kısıtlar

- Betweenness, **yapısal** önem ölçer; mekanizma kanıtı değildir (K12g).
- Topluluklar etiket-yayılımıdır; farklı algoritma farklı bölünme verebilir.
- 10 küçük bilesen "önemsiz" değil, **veri setinin kapsam dışı kalan adaları** olarak okunmalıdır.
- §A.4 korundu.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va47_yapi_analizi.py
```

VA46 CSV'sini okur; 3 cikti dosyasını deterministik olarak yeniden üretir. Ledger'a yazmaz.
