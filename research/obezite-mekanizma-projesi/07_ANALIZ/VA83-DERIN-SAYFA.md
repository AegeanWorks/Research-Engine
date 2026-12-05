# VA83 — Derin sayfa denemesi; dördüncü insan fruktoz-leptin çalışması

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Sayfalama sorunu (dürüst kayıt)

VA82'de Europe PMC `/MED/15181085/citations` için `hitCount=452` bulunmuş, ilk 100 kayıt okunmuştu. Bu tur kalan kayıtlara ulaşılmaya çalışıldı:

| Deneme | Sonuç |
|---|---|
| `offSet=100` (büyük S) | İstek `offSet:0` olarak yankılandı — **parametre yok sayıldı** |
| `page=101, pageSize=100` | `offSet:100` yankılandı ama **0 kayıt** |
| `page=51, pageSize=10` | `offSet:50` → **0 kayıt** |
| `page=50, pageSize=5` | `offSet:49` → **5 eski kayıt döndü** ✅ |
| Kalan ~350 kayıt | **NON_ANSWER** — erişilemedi, yokluk değil |

Yani uç nokta `offSet ≤ 49` ile sınırlı; 452'nin tamamı okunamıyor. Bunu "kalan çalışma yok" olarak yazmadık.

## 2. Derin dilimden çıkan bulgu

`offSet=49` dilimindeki 5 kayıttan biri:

**PMID 23512943** (Rezvani et al., *Obesity* 2013, PMC3732502) — core abstract ile doğrulandı:
- **32 fazla kilolu/obez yetişkin**, 8 hafta serbest beslenme + 2 hafta standardize diyet, **%25 enerji gereksinimi glukoz- veya fruktoz-şekerli içecek**.
- **24 saatlik leptin profili glukozda arttı, fruktozda azaldı**; 24h insulin değişimiyle korele.
- MeSH: *Humans, Leptin/blood, Fructose*. **CNS ölçümü yok** → üçlü değil.
- `grep 23512943` ledger ve register'da **0 hit** — **dördüncü indeksleme atlaması**.

Aynı dilimde 23896654 (omega-3 + fruktoz → beyin metabolik anomalileri, derleme) ve 23732284 (erken dönem fruktoz → hipotalamik programlama, derleme) `REVIEW_LINK` olarak eklendi.

Artık bilinen insan fruktoz→leptin çalışmaları: **25941364, 15181085, 33352724, 23512943** — üçü ledger'da yok/yanlış indekslenmiş.

## 3. Graf ve matris v19

| Ölçü | VA82 | VA83 |
|---|---|---|
| Kenar | 142 | **148** (+6) |
| Düğüm | 142 | **145** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: iddia 2263 **3095.2** > **fruktoz 2715.4** > POMC-AgRP 2682.5 > leptin 1813.9 > hipotalamus 1637.2.

⚠ **Fruktoz ilk kez 2. sıraya çıktı** — çünkü yeni çalışmanın 3 kenarı doğrudan `mek:fruktoz`'a gidiyor. Bu, "fruktoz nedensel kanıtı arttı" anlamına **gelmez**; grafikteki bağlantı yoğunluğu değişti.

Matris **v19** — üçlü satırı dört çalışmanın listesini taşıyor.

## 4. Dürüst kısıt

- ~350 kayıt erişilemedi; sayfalama kapasitesi API kaynaklı, K12f/K12g ihlali yok.
- 23512943 core abstract ile doğrulandı (tam metin subscription); ölçüm değerleri özetten alındı.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA83 zinciri

VA44–VA82 → **VA83: derin sayfa denemesi API cap'i ile sınırlı (NON_ANSWER); erişilebilen dilimden 4. ledger-eksik insan fruktoz→leptin çalışması PMID 23512943 çıktı; 148 kenar/145 düğüm, fruktoz 2. merkez; matris v19 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va83_derin_sayfa.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
