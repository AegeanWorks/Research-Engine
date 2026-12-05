# VA62 — CT.gov v2 araması ve 2. büyük topluluğun bağlanması

**Tarih:** 2026-11-22
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Yeni kanal: ClinicalTrials.gov v2 API

| Sorgu | Toplam | Üçlü |
|---|---|---|
| `AREA[InterventionName]fructose AND AREA[OutcomeMeasureTitle]leptin AND AREA[OutcomeMeasureTitle](appetite OR hypothalamic OR brain)` | **0** | YOK |
| `fructose AND (fMRI OR "magnetic resonance" OR hypothalamic)` | 65 | YOK — en yakınlar karaciğer/kas MRS, egzersiz, gebelik |

Kümülatif: T578/T588 + VA59 (12) + VA61 (10) + VA62 (2 CT.gov) = **24 arama, 0 üçlü çalışma**. NCT01866215 fruktoz+¹H-MRS ölçüyor ama **kas** vastus lateralis'ta; NCT04674033 anne sütü fruktoz/leptin + bebek MR ölçüyor ama **aynı öznelerde CNS fruktoz+iştah üçlüsü değil**.

## 2. Fallback — karakterize edilmemiş 2. büyük topluluk bağlandı

VA56'nın 90 topluluğundan C2 (216 düğüm) hiç karakterize edilmemişti:

| Özellik | Değer |
|---|---|
| Düğüm | 216 (214 iddia + 2 mekanizma) |
| Mekanizma düğümleri | `mek:POMC-AgRP`, `mek:otofaji` |
| PMID / katman | **0 / 0** — yalnızca mekanizma kelime kenarlarıyla bağlı |
| İçerik | POMC 124, AgRP 111, tokluk 12, otofaji/lizozom 13 iddia |
| Etiket | **POMC/AgRP nöropeptit + iştah topluluğu** |

Bu topluluk, temizlik sonrası **yalnızca mekanizma kenarlarıyla** ayakta kalan en büyük küme — yani boşluk katmanına en yakın yapısal kütle. Haritaya `COMMUNITY_LINK` kenarıyla `mek:POMC-AgRP` üzerinden bağlandı (bu düğüm VA57'den beri haritada).

## 3. Yeniden ölçüm ve dikkat çekici kayma

| Düğüm | VA61 → VA62 betweenness |
|---|---|
| iddia:2263 (boşluk kaydı) | 162 → **150** |
| mek:leptin | 145 → 147 |
| iddia:152 | 117 → 127 |
| **mek:POMC-AgRP** | 60 → **78** |

**Yorum:** POMC/AgRP topluluğu eklendiğinde boşluk kaydının merkezîliği **azaldı**, nöropeptit düğümününü **arttı**. Yani veri setinde iki merkez var: (1) ölçülemeyen üçlünün kaydı ve (2) devasa POMC/AgRP iştah mekanizması kütlesi. Bunlar birbirine bağlı ama özdeş değil — tam da "ölçüm var (mekanizma), üçlü yok" durumunun grafikteki karşılığı.

## 4. Dürüst kısıt

- C2'de PMID olmaması, kümenin kanıtsız olduğu anlamına gelmez; yalnızca **mekanizma kelimesi ortaklığıyla** kümelendiği anlamına gelir.
- CT.gov v2 sorguları API üzerinden bu turda çalıştırıldı; ham sonuçlar oturum kaydında.
- K12e/K12g: ayrı çalışmaların birleştirilmesi yasak. §A.4 korundu.
- İnsan CNS+leptin+iştah köprüsü (T578/T588) **hâlâ açık**.

## 5. VA44 → VA62 zinciri

VA44–VA61 → **VA62: 24. arama da null; 2. büyük topluluk (POMC/AgRP, 216 düğüm) karakterize edilip haritaya `COMMUNITY_LINK` ile bağlandı; merkezîlik boşluk kaydından nöropeptit düğümüne kaydı**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va62_topluluk_baglama.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
