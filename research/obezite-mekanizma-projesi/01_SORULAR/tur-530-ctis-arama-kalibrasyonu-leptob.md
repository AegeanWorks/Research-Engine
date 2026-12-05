# Tur 530 — CTIS arama kanalı kalibrasyonu + LEPTOB: kayıt yok (İddia 2046–2048)

`#LEPTOB` `#EU-CTIS` `#API-şeması` `#kalibrasyon` `#K12g`

**Tarih:** 2026-11-21
**K13 Ön-Kayıt:** [`scratch/k13-t530.md`](../scratch/k13-t530.md) — arama ÖNCESİ kaydedildi.
**Kapsam:** T529'da `retrieve/{EUCT}` doğrulanmıştı; T514'te **arama** uç noktası belirsiz kalmıştı. Bu tur arama şeması geri mühendisliğiyle **kanalı tam doğruladı** ve LEPTOB'u aradı.

> §A.4: kaynak denetimidir; ajan/doz/protokol önerisi YOK — ilaç adı yalnızca kaynak künyesinde geçer.

## ÖZET KARTI

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2046–2048 (3) | 0 | 0 — LEPTOB açık kalır | 0 (Ö1/Ö2/Ö3 doğru) |

## §1 — Şema geri mühendisliği (başarılı)

JS paketinden (`chunk-K5PVB2VJ.js`) çıkarılan istek gövdesi:

```json
{
  "pagination": {"page": 1, "size": 25},
  "sort": {"property": "decisionDate", "direction": "DESC"},
  "searchCriteria": {"containAll": "<arama terimi>"}
}
```

**Kalibrasyon (bilinen kayıtla):**
- `containAll: "2023-508307-21-00"` → **1 kayıt** (VA-159 Faz 3) ✅
- boş `searchCriteria` → **12.905** kayıt (tüm veritabanı) ✅
- `containAll: "pitolisant"` → **11** kayıt ✅
- ⚠ Yanlış denenen şekiller (`ctNumber`, `eudraCtCode`, `searchText` alanları; `sort` olmadan) → **0** → T514'in başarısızlığının nedeni **şema eksikliğiydi**, veri yok değil.

## §2 — LEPTOB araması (artık güvenilir kanal)

| Sorgu | Toplam | Sonuç |
|---|---|---|
| `metformin` | **93** | başlıklarda BOS/leptin taşıma/hypothalamus **yok** |
| `leptin` | **14** | ağırlıklı obezite/leptin reseptörü ilaçları; LEPTOB **yok** |
| `cerebrospinal` | **95** | BOS örneklemeli PK/nöroloji çalışmaları; LEPTOB **yok** |
| `metformin leptin` / `leptin transport` / `obesity metformin` | **0** | — |

93 metformin + 14 leptin kaydının **tamamı** `cerebrospinal`, `leptin transport`, `blood brain`, `hypothalamus`, `leptin resistance` anahtarlarıyla taranmış, **hiçbir eşleşme yok**.

## §3 — Hüküm

- **LEPTOB CTIS'te yok.** Bu, T525'te bulunan eski **EudraCT 2017-000082-72** (2019 başlangıçlı, CTIS-öncesi) ile tutarlı: çalışma modern CTIS veritabanına geçmemiş veya hiç kaydedilmemiş. **K12f:** «CTIS'te yok» ≠ «hiçbir yerde yok» — WHO ICTRP aynası, CT.gov ve EudraCT mevcut.
- **Kanal artık tam doğrulandı:** CTIS hem `search/{containAll}` hem `retrieve/{EUCT}` ile kullanılabilir — T514'te belirsiz bırakılan kanal bu tur kapatıldı. Bu yöntem gelecek turlarda diğer Avrupa kayıtları için yeniden kullanılabilir.
- Diğer borçlar (VA-44, 740, T495, SINTER, VA-159) değişmedi.

## §4 — Ne değişti

- **İddia 2046–2048** eklendi; türetilmiş dosyalar yenilendi.

## §5 — Kalibrasyon

Ders: bir API «0 sonuç» döndürdüğünde önce **bilinen bir kayıtla kalibrasyon** yapılmalı — T514'te yanlış şema nedeniyle kanal belirsiz bırakılmış, doğru davranılmıştı. Bu tur JS paketinden şemayı çıkarıp kalibre ettikten sonra 0 hit **gerçek negatif** olarak yorumlanabildi. T510 `FULL_TEXT:`, T514 CTIS, T526 EU CTR WAF, T527 timeout ve T529 retrieve ile aynı tema: **kanal doğrulaması negatif hükmün ön koşuludur**.
