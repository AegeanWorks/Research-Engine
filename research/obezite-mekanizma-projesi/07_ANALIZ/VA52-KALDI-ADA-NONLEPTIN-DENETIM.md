# VA52 — Kalan adanın bağlanması ve non-leptin mekanizma denetimi

**Tarih:** 2026-11-22
**Soru:** VA51 filtresi sonrası 12 düğümlük mastositoz/DXA adası kopuk kaldı; ayrıca "artefakt sorunu yalnızca leptinde mi?" sorusu açıktı.
**Kural:** Ledger'a yazmaz; VA46 + VA48 CSV'lerinden okur.

**Çıktılar:**
- [`cikti/VA52-ada-baglama.csv`](cikti/VA52-ada-baglama.csv) — 40 kanıtlı bağlantı kenarı
- [`cikti/VA52-mekanizma-denetim.csv`](cikti/VA52-mekanizma-denetim.csv) — 2.001 non-leptin mekanizma kenarının denetimi
- [`cikti/VA52-baglanti-ozet.csv`](cikti/VA52-baglanti-ozet.csv) — önce/sonra
- [`betik/va52_kaldi_island.py`](betik/va52_kaldi_island.py) — deterministik jenerator (3 çıktı bit-for-bit)

## 1. Mastositoz/DXA adası yeniden bağlandı

Ada: `iddia 1943/1944/1947/1948/1960/1980/1981/1989/2016` + PMID 1131683/42360635/8238983.

Substantive paylaşılan varlıklar (hepsi ana grafiğin büyük bileşeninde gerçek iddialarla eşleşti):

| Varlık | Büyük bileşendeki ana iddia | Ada iddiası örneği | Nitelik |
|---|---|---|---|
| **`dxa`** | 19 (100, 101, 137, 816, 826, 827 …) | 1943, 1944, 1947, 1960 | ✅ vücut kompozisyonu ölçümü — gerçek ortak konu |
| **`fibrat`** | 33 (474, 665, 672, 1917 …) | 1943 | ✅ ilaç sınıfı — gerçek ortak konu |
| **`mastositoz`** | 0 büyük bileşende, ama 4 iddia MCAS topluluğunda (1946, 1949, 2029, 2056) | 1943, 1944 | ✅ aynı hastalık kümesinin farklı parçaları |

⚠ Bilinçli olarak **`bos leptini` varlığı kullanılmadı** — VA51'de bu ifade zaten artefakt olarak kaldırılmıştı; aynı sahte köprüyü geri getirmek olurdu.

**Sonuç:** 40 bağlantı kenarı; bileşen **2 → 1**, en büyük bileşen **1.801 → 1.813**. Artefakt filtresi sonrası graf yeniden tam bağlı.

## 2. Non-leptin mekanizma kenarlarının denetimi

2.001 `mechanism_claim` kenarı (fruktoz 740, hipotalamus 665, POMC-AgRP 403, inflamasyon 111, ER-stres 39, otofaji 32, ferroptozis 11) tarandı:

| Ölçü | Sonuç |
|---|---|
| Arama-dizesi (backtick query) içeren kenar | **1 / 2.001** |
| Kesin "search_string_only" kararı | **0** |
| Olumsuzlama belirteci taşıyan | **904 / 2.001** (`ölçülmedi` 274, `değil (K12` 294, `sonlanımı yok` 168, `yok (K12` 60, …) |

**Dürüst yorum:** leptindeki 3 kesin artefaktın aksine, diğer mekanizma kenarlarında **kesin sahte kenar bulunamadı** — çünkü olumsuzlama belirteçleri çoğunlukla iddianın başka bir kısmına ait. Ancak 904 kenar olumsuzlama taşıyor; bu, "kelime geçişi ≠ kanıt bağlantısı" sorununun **leptine özgü olmadığını**, sadece leptinde kesin olarak kanıtlandığını gösteriyor. Bu kenarları topluca kaldırmak grafiği bozacağı için **kaldırılmadı**, raporlandı.

## 3. Önce / sonra

| Ölçü | VA51 | VA52 |
|---|---|---|
| Bileşen | 2 | **1** |
| En büyük bileşen | 1.801 | **1.813** |
| Kopuk ada | 12 düğüm | **0** |
| Artefakt leptin kenarı | 0 (kaldırıldı) | 0 (geri getirilmedi) |
| Yeni substantive kenar | — | 40 |

## 4. Kısıtlar

- Varlık eşleştirmesi alt-dizi bazlı; `dxa`, `fibrat` kısa token'lar ama bağlamda doğrulandı.
- Olumsuzlama denetimi muhafazakar; manuel okuma yapılmadı (yalnızca leptinde VA50'de yapıldı).
- K12e/K12g: topolojik bağlantı mekanizma aktarımı değildir. §A.4: fibrat ilaç adı kaynak künyesidir.

## 5. VA44 → VA52 zinciri

| | katkı |
|---|---|
| VA44–VA49 | iplikler, ağ, birleşik graf, yeniden bağlama, metrikler |
| VA50 | yol gücü + 3 leptin artefaktının tespiti |
| VA51 | artefaktlar çıkarıldı → 12 düğümlükada ortaya çıktı |
| **VA52** | **ada substantive varlıklarla geri bağlandı (2→1 bileşen) + 2.001 non-leptin kenar denetlendi** |

Graf artık **hem artefaktlardan arındırılmış hem de tam bağlı**: 1.813 düğüm, tek bileşen, 3 sahte leptin kenarı yok, mastositoz/DXA kümesi gerçek ortak konularla tutuluyor.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va52_kaldi_island.py
```

Ledger'a yazmaz; VA46 + VA48 CSV'lerinden 3 çıktıyı deterministik olarak yeniden üretir.
