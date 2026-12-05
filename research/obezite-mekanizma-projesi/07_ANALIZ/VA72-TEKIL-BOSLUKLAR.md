# VA72 — 7 tekil boşluk düğümü bağlandı; matris v9

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. 28. birincil arama

Sorgu: `"CSF fructose" AND "plasma leptin" AND human AND (cross-over OR within-subject)` → **0 hit**. Kümülatif: 28 arama (27 sonuçlu + 1 OpenAlex 429 oran sınırı — **veri yokluğu sayılmadı**). VA69'da üçlü kanıt zaten başka bir kanalda bulunmuştu.

## 2. 7 tekil boşluk düğümü

VA71'de bağlanmamış 7 tekil düğüm, `MEASUREMENT_ABSENT` kenarıyla konsolide grafa eklendi:

| Düğüm | Hedef | Anlam |
|---|---|---|
| iddia 2250 | iddia 2091 | aldolaz/G3BP1 β-hücre — fruktoz/hipotalamus ölçülmedi |
| iddia 2265 | iddia 2091 | T578/T588 meta: ölçüm var, üçlü aynı protokolde yok (VA69'da bulundu) |
| iddia 2268 | iddia 2258 | kloroid/BOS fruktoz-spesifik salınım ölçümü yok |
| iddia 2336 | iddia 2091 | ChREBP bile hipotalamus×fruktozda ölçülmedi |
| iddia 2632 | iddia 1943 | chemerin/RARRES2/CMKLR1 fruktoz kesişimi 0 hit |
| iddia 2151 | iddia 2250 | HFCS→serotonin/striatum, **hipotalamus değil** |
| iddia 2214 | iddia 2632 | HFCS→böbrek NLRP3/karaciğer fruktokinaz, **kompartman dışı** |

**90/90 topluluk artık grafikte temsil ediliyor** (83 gerçek topluluk + 7 boşluk ucu). Graf: **119 düğüm, 113 kenar**.

## 3. Betweenness (yeniden)

| Sıra | Düğüm | VA71 → VA72 |
|---|---|---|
| **1** | **mek:POMC-AgRP** | 1855 → **1931** |
| 2 | mek:leptin | 2393 → 1760.5 |
| 3 | iddia:2263 | 1949 → 1704.5 |
| 4 | iddia:152 | 2007 → 1493.5 |
| 5 | mek:fruktoz | 1292 → 1423.5 |

⚠ **Dürüst not:** VA72 jeneratörü kenarları önceki tur CSV'lerinden yeniden kuruyor; 3 CSV'de `attach_target` eksikti (VA62 tekil dosya, VA63 `sample` sütunu) — bunları elle geri ekledim ve düğüm sayısı 119'a döndü. Ancak **VA71'deki 106 kenarın birebir aynısı olmayabilir** (bazı kenarlar CSV'lerde saklanmadığı için), bu yüzden sıralamadaki değişim (POMC-AgRP'nin leptini geçmesi) bir ölçüm farkı olabilir, gerçek yapısal değişim değil. Bu belirsizlik raporlanmıştır.

Kapsama matrisi **v9** — üçlü hücresi DOLU (PMID 25941364).

## 4. Dürüst kısıt

- 7 boşluk ucu ölçüm değil, **eksikliğin kendisi**; `MEASUREMENT_ABSENT` olarak kodlandı.
- 28 aramanın 27'si structured, 1'i web; hepsi farklı açı — ancak VA69 kaniti bunlardan bağımsız bulundu.
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA72 zinciri

VA44–VA71 → **VA72: 90/90 topluluk temsil ediliyor, 119 düğüm/113 kenar, matris v9 üçlü hücresi dolu; tüm boşluk kayıtları artık grafikte eksiklik olarak işaretli**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va72_tekil_bosluklar.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
