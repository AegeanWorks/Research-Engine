# VA130 — İnsan tanycit kanıtı geldi; bariyer dinamik; matris v66

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; iPSC/postmortem kanıt, canlı insan protokolü değil.

## 1. VA129'daki boşluk kapatıldı

VA129 "insan tanycit kanıtı bu turda yok" demişti. Bu tur **iki insan kaynağı** doğrulandı:

| PMID | Tür | Kanıt |
|---|---|---|
| **42259293** | İNSAN (iPSC'den türetilmiş) | ARC nöronları ve β2-tanycitler üretildi; kültürler **leptin**, GLP-1, ghrelin'e yanıt verdi |
| **42180652** | İNSAN (postmortem doku) + fare | AD hastalarının tanycitlerinde parçalanmış uzantılar ve transkriptom değişimi; tanycitler BOS→kan Tau taşıyor |

⚠ Bunlar **in vitro insan hücreleri** ve **postmortem doku** — canlı insan protokolü değil. K12e aktarımı yapılmadı; ancak "insan tanycit literatürü hiç yok" ifadesi artık geçerli değil.

## 2. Bariyer statik değil

**PMID 42562142** (fare): median eminence'da erişkin oligodendrogenez, **blood–hypothalamus barrier geçirgenliğini** ve hipotalamik glukoz algısını düzenliyor. Yani VA128'de "pencereli kapiller var" diye kurduğumuz bariyer modeli **dinamik** — geçirgenlik hücre düzeyinde ayarlanıyor.

Diğer doğrulamalar: 42323316 (nöron–tanycit synaptoid bağlantıları), 41613416 (HUGS silia–tanycit temasları), 41691203 (tanycitlerde VEGFR, kan/BOS bariyeri).

## 3. Graf ve matris v66

| Ölçü | VA129 | VA130 |
|---|---|---|
| Kenar | 590 | **603** (+13) |
| Düğüm | 322 | **328** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 27600.7 > hipotalamus 11091.5 > leptin 10884.8 > POMC-AgRP 8586.8 > iştah 6634.1 > iddia2263 5852.8. Hipotalamus ile leptin farkı 207 puata çıktı.

## 4. Dürüst kısıt

- Core abstract düzeyi; tam metin değil.
- iPSC kültürleri ve postmortem doku, canlı fizyolojinin yerini almaz.
- 42562142, 42323316, 41613416 fare; `ANIMAL_MECHANISM`.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

VA129'da "insan kanıtı yok" dedik; bu, literatürde yokluğu değil **o turun sorgu kapsamını** anlatıyordu. Doğru terimlerle (`human tanycyte`, `iPSC`) yapılan yeni sorgu iki insan kaynağı birden getirdi. Bu, serinin tekrar eden deseni: her "yok" ifadesi, aslında "henüz o kaynak hattını açmadık" anlamına geliyor.

## 6. VA44 → VA130 zinciri

VA44–VA129 → **VA130: insan tanycit kanıtı (iPSC + postmortem) ve dinamik kan–hipotalamus bariyeri eklendi; 603 kenar/328 düğüm; matris v66**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va130_insan_tanycit.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
