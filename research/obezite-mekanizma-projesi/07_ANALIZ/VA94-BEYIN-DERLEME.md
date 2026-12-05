# VA94 — Kemirgen beyin derlemesi tam metin; matris v30

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Tam metin yükseltmesi: PMID 33374894 (PMC7821920)

Açık erişimli derlemenin tam metni okundu. Kilit mekanistik sentez (kemirgenler):

- Merkezi fruktoz → hipotalamik **ATP ↓ → AMPK ↑ → yem alımı ↑**.
- **6 ay fruktoz: hipotalamik leptin direnci gelişti, HALBUKİ dolaşımdaki leptin değişmedi** — neden: trigliserit artışına bağlı **leptinin BBB taşımasının bozulması**.
- 9 hafta fruktoz → NPY mRNA ↑ ve hipotalamik leptin direnci.
- Fruktoz, ghrelin/leptin BBB taşınmasını azaltarak hipokampal nörojenezi düşürüyor.

Bu, VA92/VA93'teki insan verileriyle doğrudan örtüşüyor: **plazma leptin ölçümü (null) merkezi leptin direncini dışlamaz**. Tam metin `FULLTEXT_VERIFIED` olarak kaydedildi; yalnızca kemirgen (K12e aktarım yok).

**PMID 32524664** (J Neurosci Res 2020) core abstract ile doğrulandı; `mek:hipotalamus` kenarı VA82'den zaten mevcuttu, tekrar eklenmedi — 5 planlanan kenardan 4'ü yeni oldu.

## 2. Graf ve matris v30

| Ölçü | VA93 | VA94 |
|---|---|---|
| Kenar | 198 | **202** (+4) |
| Düğüm | 165 | **166** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz **3720.8** > iddia 2263 3397.5 > POMC-AgRP 3230.7 > leptin 3098.0 > hipotalamus 1966.6. Sıralama korundu.

Matris **v30** — üçlü satırı bu mekanistik notu taşıyor.

## 3. Dürüst kısıt

- Derleme, birincil veri değil; mekanizma hipotezi olarak kaydedildi.
- 32524664 yalnızca core abstract (tam metin subscription).
- §A.4 korundu; ledger'a yazılmadı.

## 4. VA44 → VA94 zinciri

VA44–VA93 → **VA94: kemirgen beyin derlemesi tam metinle doğrulandı — hipotalamik leptin direnci, plazma leptin değişmeden (BBB/TG mekanizması); 202 kenar/166 düğüm; matris v30 üçlü hücresi DOLU**.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va94_beyin_derleme.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
