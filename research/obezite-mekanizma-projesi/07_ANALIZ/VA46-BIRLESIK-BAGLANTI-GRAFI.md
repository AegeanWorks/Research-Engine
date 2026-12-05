# VA46 — Birleşik bağlantı grafiği: VA44 + VA45 tek çatı altında

**Tarih:** 2026-11-22
**Amaç:** VA44'ün 5 mekanizma ipliği + 18 ortak PMID'ini, VA45'in 3.482 kenarlık tüm-veri ağıyla **tek bir grafikte** birleştirmek. Veriyi **birleştirmez (merge etmez)**; ledger'a yazmaz.

**Çıktılar:**
- [`cikti/VA46-birlesik-kenarlar.csv`](cikti/VA46-birlesik-kenarlar.csv) — **3.638 kenar** (3.482 VA45 + 156 VA44)
- [`cikti/VA46-kopru-grafi.dot`](cikti/VA46-kopru-grafi.dot) — okunur köprü projeksiyonu (83 düğüm, 135 kenar)
- [`betik/va46_birlesik_graf.py`](betik/va46_birlesik_graf.py) — tekrar üretilebilir jeneratör

## 1. Birleşik grafın bileşimi

| Kenar türü | Sayı | Kaynak | Anlamı |
|---|---|---|---|
| `mechanism_claim` | 2.680 | VA45 | mekanizma → iddia |
| `pmid_claim` | 759 | VA45 | merkez PMID → iddia |
| `cross_era_claim` | 43 | VA45 | aynı PMID, farklı ID aralığı |
| `layer_claim` | 100 | VA44 | 20 katman × 5 iddia |
| `thread_layer` | 19 | VA44 | 5 iplik → katman üyeliği |
| `sharedpmid_layer` | 37 | VA44 | 18 ortak PMID → katman |
| **TOPLAM** | **3.638** | | |

**Düğümler:** 1.708. **Bileşenler:** 11; en büyük bileşen **1.652 düğüm** — yani veri setinin ≈%97'si tek bir bağlantı bileşeninde. Noktalar gerçekten bağlı.

## 2. Merkezler (dereceye göre)

| Düğüm | Derece | Yorum |
|---|---|---|
| `mek:fruktoz` | 740 | grafın en bağlantılı düğümü |
| `mek:leptin` | 679 | 307'si olumsuz — **boşluk merkez** |
| `mek:hipotalamus` | 665 | ikinci omurga |
| `mek:POMC-AgRP` | 403 | üçüncü omurga |
| `mek:inflamasyon` | 111 | ortak sonlanım |
| `mek:ER-stres` | 39 | |
| `mek:otofaji` | 32 | |
| `PMID:39294371` | 19 | genel derleme (gürültü) |
| `PMID:32895577` | 15 | genel derleme (gürültü) |

⚠ Kritik: ilk 7 merkezin **tamamı mekanizma/leptin düğümü**, tek bir birincil çalışma değil. Veriyi birbirine bağlayan şey ortak bir molekül değil, **ortak soru ve ortak boşluk**.

## 3. İplikler arası en kısa yollar — VA44'ün 5 ipliği artık tek grafikte

| İplik çifti | Atlama | Yol |
|---|---|---|
| A purinergik ↔ B ferroptozis | 4 | A → GLS → **PMID 42934234** → TFE3 → B |
| A purinergik ↔ C laktat | 2 | A → GLS → C |
| A purinergik ↔ D ER-stres | 4 | A → GLS → C → DGAT → D |
| A purinergik ↔ E otofaji | 4 | A → GLS → **PMID 42934234** → TFE3 → E |
| B ferroptozis ↔ C laktat | 2 | B → TFE3 → C |
| B ferroptozis ↔ D ER-stres | 4 | B → HMGB1 → E → seipin → D |
| B ferroptozis ↔ E otofaji | 2 | B → HMGB1 → E |
| C laktat ↔ D ER-stres | 2 | C → DGAT → D |
| C laktat ↔ E otofaji | 2 | C → TFE3 → E |
| D ER-stres ↔ E otofaji | 2 | D → seipin → E |

**Tüm 10 iplik çifti bağlı** (2–4 atlama). En dikkat çekici köprü: **PMID 42934234** (VA44'ün 18 ortakPMID'inden biri) purinergik ipliği GLS üzerinden ferroptozis ve otofaji ipliklerine bağlıyor — yani VA44'ün iki ayrı kanıt tipi (iplik üyeliği + ortak PMID) birleşik grafikte gerçekten kesişiyor.

GLS ve TFE3 en sık geçiş düğümleri: GLS 5, TFE3 4 yolda köprü. Bu, son turlarda ayrı ayrı denetlenen katmanların aslında grafin merkezi aktarıcıları olduğunu gösteriyor.

## 4. DOT projeksiyonu

`VA46-kopru-grafi.dot` şunları içerir: 5 iplik (altın), 20 katman (mavi), 18 ortak PMID + 6 zamanlararası PMID (yeşil elmas), 43 çapraz-aralık iddia çifti (beyaz). VA44 kenarları kırmızı, VA45 kenarları gri — iki kaynağın grafikteki izi doğrudan görülebilir.

```powershell
# görüntülemek için (Graphviz kuruluysa):
dot -Tpng 07_ANALIZ/cikti/VA46-kopru-grafi.dot -o 07_ANALIZ/cikti/VA46-kopru-grafi.png
```

## 5. VA44 → VA45 → VA46 zinciri

| | VA44 | VA45 | VA46 |
|---|---|---|---|
| Kapsam | 20 katman | 2.794 iddia | ikisi birlikte |
| Kenar | 18 PMID + 5 iplik | 3.482 | **3.638** |
| Analiz | iplikler | merkezler/zaman köprüleri | **bileşen + derece + iplik-yolu** |
| Sonuç | iplikler ayrı | ağ tek | **iplikler bağlı, %97 tek bileşen** |

## 6. Kısıtlar

- Kenarlar **çağrışımsal**; K12e/K12g gereği mekanizma aktarımı değildir.
- En büyük bileşendeki bağlantıların çoğu genel derlemeler üzerindendir; "bağlı olmak" = "mekanizma kanıtı" değildir.
-DOT bir projeksiyondur; tüm 3.638 kenar CSV'dedir.
- §A.4: ilaç/bileşik adları kaynak künyesidir, öneri değildir.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va46_birlesik_graf.py
```

Ledger'a yazmaz; VA45 CSV'sini ve VA44 sabitlerini okuyup birleşik grafı yeniden üretir.
