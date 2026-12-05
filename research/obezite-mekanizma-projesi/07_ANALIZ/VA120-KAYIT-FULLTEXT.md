# VA120 — Kalan kayıt yayınlarının tam metni: ChREBP ↔ O-GlcNAc köprüsü; matris v56

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; tam metin yoksa özet düzeyinde kalır, uydurulmaz.

## 1. Tam metin taraması

VA118'de izlenen 6 BACKGROUND yayının `fullTextXML` durumu:

| PMID | PMCID | Tam metin | Ana bulgu |
|---|---|---|---|
| 25496265 | PMC8032165 | ✅ | 267 kişi, 10 hafta şeker; kan basıncı/ürik asit **farksız** |
| 28123933 | PMC5220398 | ✅ | ChREBP-aracılı FGF21 salgısı; fare + insan koruması |
| 27669460 | PMC5096918 | ❌ EPMC 500 | Yalnızca core abstract |
| 33812993 | PMC8102921 | ✅ | **ChREBP O-GlcNAcylation** |
| 36413406 | PMC9870088 | ✅ | HGFAC hepatokin; glukoz toleransında %30 iyileşme |
| 34619074 | PMC8665132 | ❌ EPMC 500 | Yalnızca core abstract |

EPMC'nin 500 döndürdüğü iki yayın `abstract_only` olarak işaretlendi; mevcut özet-kenarları korundu, FULLTEXT_VERIFIED'e yükseltilmedi.

## 2. En değerli bağlantı: heksosamin yolu ↔ ChREBP

PMID 33812993 tam metninden:

> "carbohydrate metabolites and other metabolic signals may also regulate ChREBP activity *via* posttranslational modifications including phosphorylation, acetylation, and **O-GlcNAcylation**…"

VA112'de `mek:heksosamin_yolu` düğümünü 25446204/25568075 (sükrozle leptin direnci) üzerinden kurmuştuk. Bu tur, aynı düğümün **fruktoz duzleyicisi ChREBP'in aktivite kontrolünde** de yer aldığını tam metinle gösteriyor. Yani heksosamin yolu artık yalnızca leptin sinyalini bozan bir yan yol değil, fruktoz algısının kendisini düzenleyen bir katman.

⚠ Bu bir **derleme** ifadesi; nedensel bir deney değil. `FULLTEXT_VERIFIED` kenarı, kaynağın tam metninde geçtiğini söyler, bulgunun gücünü değil.

## 3. Graf ve matris v56

| Ölçü | VA119 | VA120 |
|---|---|---|
| Kenar | 474 | **478** (+4) |
| Düğüm | 276 | 276 |
| Bileşen | 1 | 1 (korundu) |

4 yeni `FULLTEXT_VERIFIED` kenar: 25496265, 28123933 ve 36413406 → `mek:fruktoz`; 33812993 → `mek:heksosamin_yolu`. Betweenness değişmedi (fruktoz 19199.3 > leptin 8324.9 > hipotalamus 8090.4).

## 4. EPMC erişim bulgusu

İki yayın için `fullTextXML` HTTP 500 döndürüyor — bu, yayının var olmadığı değil, **EPMC'nin tam metin sunumunda bir boşluk** olduğu anlamına gelir. OpenAlex `oa_ok` alanı "true" dese bile EPMC tam metni sunmayabiliyor; bu, VA119'deki "farklı indeks katmanlarının farklı şeyler söylemesi" deseninin bir örneği daha.

## 5. Dürüst kısıt

- 4/6 tam metin; 2'si özet düzeyinde kaldı.
- Derleme kaynaklı mekanizma ifadeleri deneysel kanıt değil.
- §A.4 korundu; ledger'a yazılmadı.

## 6. VA44 → VA120 zinciri

VA44–VA119 → **VA120: kalan 6 kayıt yayınının 4'ü tam metin doğrulandı; ChREBP ↔ O-GlcNAcylation ↔ heksosamin yolu köprüsü kuruldu; 478 kenar/276 düğüm; matris v56**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va120_kayit_fulltext.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
