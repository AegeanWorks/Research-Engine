# VA61 — 10 yeni sorgu, 0 üçlü; "yakın kaçan" insan protokolü bağlandı

**Tarih:** 2026-11-22
**Soru:** VA59'un 12 sorgusuna ek olarak 10 yeni açıdan insan üçlüsü arandı; bulunamazsa bir sonraki nokta bağlanacak.
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz. Yeni bulunan kaynak **ledger'da yok**, `PMID:42323164` olarak işaretlendi.

**Çıktılar:** `VA61-yakin-kacan.csv`, `VA61-matris-v2.csv`, `VA61-yapi.csv`; jenerator `betik/va61_yakin-kacan-protokol.py` (3 çıktı bit-for-bit deterministik).

## 1. Arama — 10 yeni sorgu, 0 üçlü

Açılar: `within-subject fructose+leptin/ghrelin+brain`, `satiety hormones+neuroimaging`, `sorbitol+CSF+leptin`, `fructose challenge+fMRI/MRS`, `hypothalamic insulin+MRI`, `POMC+plasma`, `BDNF+leptin human trial`, `CSF+ghrelin/leptin/insulin`, `TITLE_ABS fructose+leptin+brain`, `intragastric fructose+leptin+brain`.

Kontrol edilen en yakın adaylar:
- **42269609** (2026): fruktoz → AgRP nöron aktivitesi **farelerde**, PYY/Y2 vagal yol; **insan yok, leptin yok**.
- **41781320** (2026): hyperpolarized fruktoz MR **fare karaciğerinde**; beyin/iştah yok.
- **42323164** (2026): **30 sağlıklı insanda** randomize crossover, hipotalamik CBF (MRI) + iştah derecelendirmesi + insulin/glukoz — **ama sükroz/LNCS, fruktoz YOK, leptin YOK**.

Kümülatif: T578/T588 + VA59 (12) + VA61 (10) = **22 sorgu, 0 üçlü çalışma**.

## 2. "Yakın kaçan" protokol matrisi ve haritaya eklendi

**42323164** gerçek bir insan protokolü: hipotalamus ölçümü ile iştah ölçümü **aynı öznelerde, aynı protokolde** yapılmış. Yani matristeki "aynı protokol" fikrinin uygulanabilir olduğunu gösteriyor — ama fruktoz yerine sükroz/süksüraloz/stevia ile ve leptinsiz.

`VA61-matris-v2.csv` 5. satır:

| Kaynak | CNS-fruktoz/poliyol | İştah | Leptin/GLP-1 | Aynı protokol |
|---|---|---|---|---|
| **PMID 42323164** (yeni, ledger'da yok) | ölçülmedi | **MEASURED** | ölçülmedi | **kısmen** — hipotalamus+ iştah var, **fruktoz/leptin yok** |

Haritaya `NEAR_MISS_PROTOCOL` kenarıyla (iddia 2263'e) bağlandı. Bu kenar ne kanıt ne eksiklik kodlar; **"yapılabilir ama yapılmamış"** durumunu kodlar.

## 3. Yeniden ölçüm

Harita: 23 düğüm, 23 kenar (11 EVIDENCE_LINK + 7 MEASUREMENT_ABSENT + 4 PARTIAL_MEASUREMENT + 1 NEAR_MISS_PROTOCOL).

| Sıra | Düğüm | Betweenness (VA60 → VA61) |
|---|---|---|
| 1 | **iddia:2263** | 141 → **162** |
| 2 | mek:leptin | 134 → 145 |
| 3 | iddia:152 | 110 → 117 |

Yakın-kaçan protokol eklendiğinde **boşluk kaydı daha da merkezileşti** (162): elimizde aynı protokolde hipotalamus+iştah ölçen bir insan çalışması var, ama doğru şeker (fruktoz) ve doğru hormon (leptin) olmadan — eksik hücre bir kez daha görünür oldu.

## 4. Dürüst yorum

- 42323164 ledger'a **eklenmedi** (bu tur ledger'a hiçbir şey yazılmadı); yalnızca analiz haritasında `PMID:` önekiyle temsil ediliyor.
- Sükroz ≠ fruktoz: bu çalışma K12g gereği fruktoz katmanına aktarılamaz.
- 22 sorguluk arama T578/T588'deki null'u defalarca tekrarladı; **yeni bir EVIDENCE_LINK yok**.
- K12e/K12g: ayrı çalışmaların birleştirilmesi yasak. §A.4 korundu.

## 5. VA44 → VA61 zinciri

VA44–VA59 → VA60 kapsama matrisi (4/12 dolu) → **VA61 10 yeni sorgu (0 üçlü) + 42323164 yakın-kaçan insan protokolü `NEAR_MISS_PROTOCOL` olarak bağlandı; iddia 2263 betweenness 162 ile 1. merkez, T578/T588 açık**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va61_yakin-kacan-protokol.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
