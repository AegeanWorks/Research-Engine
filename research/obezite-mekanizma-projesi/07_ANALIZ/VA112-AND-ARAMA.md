# VA112 — AND-arama: 38 eser, 0 insan görüntüleme protokolü; 3 yeni mekanizma düğümü; matris v48

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; hayvan mekanizması insan kanıtı gibi okunmaz.

## 1. Yeni yöntem: AND-araması

VA111'de açılan tarayıcı yoluyla OpenAlex'te **başlık+özet** düzeyinde üç terimli AND-araması yapıldı:
`fructose` AND `leptin` AND `hypothalamus`. Sonuç: **38 eser** (23'ü PMID'li). Bu, atıf listesinden bağımsız, konuya doğrudan yönelik bir tarama.

| Ölçü | Değer |
|---|---|
| AND eşleşmesi | **38** |
| PMID'li | 23 |
| Grafikte zaten var | 0 (bu alt kümede) |
| Görüntüleme başlıklı (fMRI/MRI/CBF/ASL/PET) | **0** |
| "insan" geçen başlık | 1 — ama bu bir **derleme** ("Animal and Human Studies") |

**VA110 boşluğu AND-aramasında da doğrulandı:** fruktoz + leptin + hipotalamus üçlüsünü içeren 38 eserin hiçbiri insan görüntüleme protokolü değil. Eksik protokol, atıf ağında olduğu kadar konu aramasında da yok.

## 2. Doğrulanan hayvan mekanizmaları

Europe PMC core abstract ile **11** çalışma doğrulandı ve hepsi `ANIMAL_MECHANISM` (veya derleme için `REVIEW_LINK`) olarak bağlandı. En değerli üçü, mekanizma zincirini genişleten **yeni düğümler** yarattı:

| Yeni düğüm | Dayanak | Bağlantı |
|---|---|---|
| `mek:CB1` | PMID 24928368 — fruktoz içme çözeltisi sıçan beyin CB1 fonksiyonunu değiştiriyor (dorso/ventromedial hipotalamus dahil) | → fruktoz, → hipotalamus |
| `mek:heksosamin_yolu` | PMID 25446204, 25568075 — glukoz **ve** fruktoz HBP/O-GlcNAc'ı uyarıyor; kronik aktivasyon leptin direnciyle ilişkili | → fruktoz, → STAT3 |
| `mek:STAT3` | PMID 25568075 — HBP aktivasyonu leptin-bağımlı STAT3 fosforilasyonunu bozuyor | → leptin |

Diğer bağlantılar: PMID 35877942 (kronik stres + fruktoz → hipotalamik AMPK fosforilasyonu, AgRP/POMC, ObRb) doğrudan **AMPK → POMC-AgRP** merkezî zincirine bağlandı. PMID 30260587 (7 ay fruktoz, dişi sıçan: sadece fruktozda hiperleptinemi + hipotalamik leptin direnci) ve PMID 24565674 (fruktoz → hipotalamik leptin direnci, NPY, glukokortikoid) aynı ekseni destekliyor.

⚠ Bu tamamı **kemirgen** kanıtı. K12e/K12f/K12g gereği insan protokolüne aktarılmadı; yalnızca mekanizma düğümlerinin hayvan kolunu oluşturdu.

## 3. Graf ve matris v48

| Ölçü | VA111 | VA112 |
|---|---|---|
| Kenar | 324 | **358** (+34) |
| Düğüm | 202 | **216** (+14) |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 9965.5 > **leptin 6150.4** > **hipotalamus 5783.7** > POMC-AgRP 5450.7 > iddia2263 3728.8 > üçlü çalışma 2360.7. Hipotalamus, yeni hayvan kanallarının eklenmesiyle POMC-AgRP'yi geçti.

## 4. Dürüst kısıt

- AND-araması başlık+özet düzeyinde; tam metin taraması değil.
- 11 doğrulanan çalışmanın 2'sinde (`15087436`, `10830271`) EPMC özeti boş — bunlara kenar eklenmedi.
- 38 eserin 15'i PMID'siz; bunlar doğrulanamadığı için bağlanmadı.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA112 zinciri

VA44–VA111 → **VA112: OpenAlex AND-araması 38 eser verdi, 0 insan görüntüleme protokolü; 11 hayvan çalışması EPMC-core doğrulandı; CB1 / heksosamin yolu / STAT3 düğümleri eklendi; 358 kenar/216 düğüm; matris v48**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va112_and_search.py
```

Ledger'a yazmaz; 6 çıktıyı deterministik olarak yeniden üretir (ham JSON girdi olarak saklanır).
