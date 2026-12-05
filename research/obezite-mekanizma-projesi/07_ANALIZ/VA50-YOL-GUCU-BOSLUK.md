# VA50 — Yol tabanlı bağlantı gücü ve köprü→boşluk yolları

**Tarih:** 2026-11-22
**Soru:** VA49 metrikleri güncelledi ama hâlâ iki şey eksikti: (1) VA44'ün 5 ipliği arasındaki bağlantının **kaç farklı yoldan** geçtiği (yalnızca atlama sayısı değil), (2) köprü düğümlerinin (iddia 929/1943/2258) hâlâ açık olan **insan CNS+leptin+iştah boşluğuna** (T578/T588) gerçekten bağlanıp bağlanmadığı.
**Kural:** Ledger'a yazmaz; VA46 + VA48 CSV'lerinden okur.

**Çıktılar:**
- [`cikti/VA50-iplik-yol-gucleri.csv`](cikti/VA50-iplik-yol-gucleri.csv) — 10 iplik çifti: atlama + farklı en-kısa-yol sayısı + köprü düğümleri
- [`cikti/VA50-kopru-bosluk-yollari.csv`](cikti/VA50-kopru-bosluk-yollari.csv) — köprü→boşluk yolları + `link_quality` sütunu
- [`betik/va50_yol_gucu.py`](betik/va50_yol_gucu.py) — deterministik jenerator (2 çıktı bit-for-bit)

## 1. İplikler arası yol gücü (tam bağlı 1.813 düğümlü graf)

| İplik çifti | Atlama | Farklı yol | Köprü |
|---|---|---|---|
| A purinergik ↔ C laktat | **0** | 1 | **paylaşılan katman: GLS** |
| B ferroptozis ↔ C laktat | **0** | 1 | **paylaşılan katman: TFE3** |
| B ferroptozis ↔ E otofaji | **0** | 1 | **paylaşılan katman: HMGB1 + TFE3** |
| C laktat ↔ D ER-stres | **0** | 1 | **paylaşılan katman: DGAT** |
| C laktat ↔ E otofaji | **0** | 1 | **paylaşılan katman: TFE3** |
| D ER-stres ↔ E otofaji | **0** | 1 | **paylaşılan katman: seipin** |
| A purinergik ↔ B ferroptozis | 2 | **2** | PMID 42934234 + C laktat ipliği |
| A purinergik ↔ E otofaji | 2 | **2** | PMID 42934234 + C laktat ipliği |
| B ferroptozis ↔ D ER-stres | 2 | **4** | E otofaji (2), PMID 33794741, C laktat |

**Yorum:** 6 çift **paylaşılan katman** üzerinden doğrudan bağlı (0 atlama) — yani bu iplikler ayrı kavramlar değil, aynı molekülün farklı mekanizma etiketleri. Gerçek "köprü gerektiren" çiftler yalnızca 4 tane; en güçlüsü B↔D (**4 farklı yol**). **GLS, TFE3, DGAT, seipin ve PMID 42934234** tekrar eden aktarıcılar.

## 2. Köprü düğümleri ↔ insan CNS+leptin+iştah boşluğu

Boşluk, grafikte `mek:leptin` düğümü ve T578/T588'e atıf yapan **55 iddia** ile temsil edildi. Köprü düğümlerinden en kısa yollar:

| Köprü | Hedef | Atlama | Yol | Bağlantı niteliği |
|---|---|---|---|---|
| iddia 929 | `mek:leptin` | 3 | 929 → POMC-AgRP → 1044 → leptin | **substantive** |
| iddia 1046 | `mek:leptin` | 3 | 1046 → POMC-AgRP → 1044 → leptin | **substantive** |
| iddia 961 | iddia 2274 (T578/T588) | 2 | 961 → hipotalamus → 2274 | **substantive** |
| iddia 1943 | `mek:leptin` | 1 | 1943 → leptin | ⚠ **KEYWORD_ARTIFACT** |
| iddia 2258 | `mek:leptin` | 1 | 2258 → leptin | ⚠ **KEYWORD_ARTIFACT** |
| iddia 2718 | `mek:leptin` | 1 | 2718 → leptin | ⚠ **KEYWORD_ARTIFACT** |

### Kritik kalibrasyon

Üç köprü düğümünün `mek:leptin`'e **1 atlamada** bağlı görünmesi aldatıcı. İddia metinleri kontrol edildiğinde:

- **iddia 2258** (insan amniyotik fruktoz/sorbitol): *"iştah/leptin sonlanımı yok (K12f)"* — leptin **olumsuzlanıyor**.
- **iddia 2718** (ACOT kanalı): *"`fructose AND (ACOT...) AND (...leptin OR appetite OR hypothalamus)`"* — leptin bir **arama dizesi**.
- **iddia 1943** (mastositoz DXA): *"T488'deki fibrat+BOS leptini deseni"* — başka bir vakanın **çapraz atfı**.

Yani graf topolojisi "bağlı" diyor ama içerik **boşluğu doğruluyor**: bu üç düğüm leptini ölçmediği için leptin kelimesini içeriyor. `link_quality` sütunu bunu açıkça `KEYWORD_ARTIFACT` olarak işaretliyor.

**Sonuç:** insan CNS+leptin+iştah köprüsü (T578/T588) **hâlâ açık**. Yalnızca iddia 929 ve 1046, POMC-AgRP üzerinden 3 atlamada "substantive" bir yola sahip — onlar da mekanizma zinciri, insan ölçümü değil.

## 3. Yöntem notu

- En kısa yolların **tamamı** sayıldı (en fazla 500 yol); çoklu en-kısa-yol sayısı "bağlantı gücü" olarak kullanıldı.
- 0-atlama durumları "yol yok" değil, **paylaşılan düğüm** olarak raporlandı.
- Anahtar kelime kalitesi kontrolü iddia metnindeki olumsuzlama/arama-dizesi belirteçleriyle yapıldı (`sonlanımı yok`, `bos leptini`, `leptin OR`, vb.) — otomatik sınıflandırma, manuel doğrulama örnekleri yukarıda.
- K12e/K12g: topolojik bağlantı ≠ mekanizma aktarımı. §A.4 korundu.

## 4. VA44 → VA50 zinciri

| | katkı |
|---|---|
| VA44–VA48 | iplikler, ağ, birleşik graf, adaların bağlanması |
| VA49 | metriklerin güncellenmesi |
| **VA50** | **yol gücü (kaç farklı yol) + köprülerin boşluğa gerçek/yanıltıcı bağlantısı** |

Merkezi boşluk, grafın en bağlantılı düğümü olmaya devam ediyor — ama şimdi **neden bağlantılı olduğu** da biliniyor: çoğu bağlantı olumsuzlama ve arama dizelerinden geliyor.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va50_yol_gucu.py
```

Ledger'a yazmaz; VA46 + VA48 CSV'lerinden 2 çıktıyı deterministik olarak yeniden üretir.
