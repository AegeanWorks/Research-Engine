# VA48 — Yalıtık adaların ana grafa yeniden bağlanması

**Tarih:** 2026-11-22
**Önceki:** VA47, VA46 birleşik grafında 10 yalıtık bileşen (56 düğüm) bulmuştu. Bu rapor o adaları **adlandırılmış varlık ortaklığı** ile ana grafa bağlar.
**Kural:** Ledger'a yazmaz; mevcut CSV'leri okur.

**Çıktılar:**
- [`cikti/VA48-yeniden-baglama.csv`](cikti/VA48-yeniden-baglama.csv) — **312 yeniden-bağlama kenarı** (kanıtlı)
- [`cikti/VA48-komponent-ozet.csv`](cikti/VA48-komponent-ozet.csv) — bileşen başına özet
- [`cikti/VA48-birlesik-v2.dot`](cikti/VA48-birlesik-v2.dot) — güncel graf (139 düğüm, 759 kenar; adalar mistyrose, yeni bağlar turuncu)
- [`betik/va48_yeniden_baglama.py`](betik/va48_yeniden_baglama.py) — 3 çıktı da bit-for-bit deterministik

## 1. Temel bulgu: yalıtıklık büyük ölçüde kenar-inşası yapısıydı

VA47'nin 10 adası **gerçekten alakasız konular değil**; VA45'in yalnızca (a) ortak PMID ve (b) sabit bir anahtar-kelime sözlüğü ile kenar kurması nedeniyle kopmuş iddialar. İddia metinlerindeki ortak yazar/çalışma/mekanizma adları onları ana grafa geri bağlıyor:

| Ada | Konu | Bağlayan varlıklar | Erişilen ana iddia |
|---|---|---|---|
| C1 | sigara bırakma/kilo | `flegal`, `sigara` | 12 |
| C2 | emzirme/sezaryen kohortları | `emzirme`, `sezaryen`, `sibling` | 53 |
| C3 | PFAS/pestisit | `pfas`, `pfoa` | 19 |
| C4 | ebeveyn/genetik MoBa | `paternal`, `maternal` | 63 |
| **C5** | **türler arası obezite (Klimentidis)** | `klimentidis`, **`memeli`**, **`çapraz`** | **40** |
| C6 | pitolisant/H3 | `pitolisant`, `h3` | 68 |
| C7 | antibiyotik/enfeksiyon | `enfeksiyon` | 3 |
| C8 | Hall KD/GLP-1 süresi | `hall kd`, `glp-1`, `semaglutid` | 116 |
| C9 | MCAS/mastositoz kodları | `mcas` | 12 |
| C10 | emülgatör/UPF | `upf` | 34 |

**C5 kritik örnek:** ilk denemede yalnızca `klimentidis` varlığı kullanıldı ve tek hedef iddia 768, VA46'da **derecesi 0** bir düğümdü — yani ada, kendiside bağlantısız bir hedefe bağlanmış, yine ada kalmıştı. `memeli` ve `çapraz` varlıkları eklenince C5, 40 ana iddiaya erişti.

## 2. Bağlantı sonrası graf

| Ölçü | Önce (VA46/47) | Sonra (VA48) |
|---|---|---|
| Bileşen | 11 | **1** |
| En büyük bileşen | 1.652 | **1.813** |
| Düğüm | 1.708 | 1.813 (yeni varlık + hedef düğümleri) |
| Ada | 10 (56 düğüm) | **0** |

**Tüm 10 ada ana grafa bağlandı; graf artık tek bileşen.** 312 bağlantı kenarının her biri somut bir kanıtla geliyor: hangi yalıtık iddiada hangi varlık geçiyor ve ana grafın hangi iddiasında aynı varlık geçiyor (`VA48-yeniden-baglama.csv` `evidence` sütunu).

## 3. Yöntem notu ve dürüstlük

- Varlık eşleştirmesi **küçük harfli alt-dizi** aramasıdır; `h3`, `upf` gibi kısa token'lar yanlış eşleşme riski taşır. Bu yüzden her ada için **el ile seçilmiş, bağlamda doğrulanmış** varlık listesi kullanıldı (`ENTITY_MAP`).
- C7 yalnızca `enfeksiyon` (3 ana iddia) ile bağlandı — **en zayıf bağ**. C5 ilk denemede başarısız oldu, ikinci varlıklarla düzeltildi; bu düzeltme rapora yansıtıldı.
- "Bağlandı" demek **kanıt birleştirmek demek değil** (K12g/K12e): bu kenarlar aynı yazar/konunun farklı iddialarda geçtiğini gösterir, mekanizma aktarımı değildir.
- §A.4: ilaç adları (pitolisant, semaglutid, tirzepatid) kaynak künyesidir, öneri değildir.

## 4. VA44 → VA48 zinciri

| | katkı |
|---|---|
| VA44 | 5 mekanizma ipliği + 18 ortak PMID |
| VA45 | 3.482 kenarlık tam-veri ağı |
| VA46 | 3.638 kenarlık tek graf, 10/10 iplik çifti bağlı |
| VA47 | yapı: 10 ada, gizli köprüler (iddia 929/1943), 60 topluluk |
| **VA48** | **10 ada → 0; 11 bileşen → 1; 312 kanıtlı yeniden-bağlama kenarı** |

Graf artık hem mekanizma ipliklerini hem de epidemiyolojik/klinik/kod-tarihçe adalarını **tek bir bağlantılı yapıda** tutuyor — veri birleştirilmeden, yalnızca aralarındaki ortak varlıklar ortaya çıkarılarak.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va48_yeniden_baglama.py
```

Ledger'a yazmaz; VA46/VA47 CSV'lerini okuyup 3 çıktıyı deterministik olarak yeniden üretir.
