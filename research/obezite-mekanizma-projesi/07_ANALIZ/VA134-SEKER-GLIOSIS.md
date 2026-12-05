# VA134 — Şeker → hipotalamik iltihap; glia tek-hücre katmanı; matris v70

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; sorgu terimi tür garantisi değil.

## 1. Şeker → iltihap köprüsü

**PMID 28752053** ("Dietary sugars, not lipids, drive hypothalamic inflammation", 2017): yüksek-karbonhidrat/yüksek-yağ diyet, düşük-karbonhidrat/yüksek-yağ diyete kıyasla hipotalamik iltihap yaratıyor; mekanizma AGE/RAGE bağımlı. Bu, `mek:fruktoz → mek:inflamasyon` kenarını doğrudan destekliyor.

⚠ Çalışma **diyet şekeri** genelinde; fruktoz-ağırlıklı değil. Kenar `EVIDENCE_LINK` ve gerekçe kaydıyla eklendi; "sadece fruktoz" iddiası yok.

## 2. Glia tek-hücre katmanı

| PMID | Tür | Bulgular |
|---|---|---|
| 42782771 | **FARE** (sorguda "human" geçmesine rağmen) | T2D hipotalamus snRNA-seq: oligodendrocyte-lineage değişimleri, **Npy** düzenleyici ekseninin aktivasyonu |
| 42811021 | FARE | 75.787 hücre; obezite astrosit/oligodendrosit ve Agrp/Ghrh nöronlarının glukoz yanıtlarını bozuyor |
| 36290695 | İNSAN derleme | Obezite/T2D hastalarında gliosis; adipokin, lipid, glukoz, oksidatif stres ilişkisi |
| 36131679 | İNSAN derleme | Astrositler glukoz, laktat, yağ asidi, keton **ve leptin/ghrelin** taşıyor/metabolize ediyor |

42782771, "insan hipotalamus" terimiyle aranmasına karşın **HFD/STZ fare modeli**; insan gibi etiketlenmedi. Bu, VA133'teki "tam metin kaynağın türünü de gösterir" kuralının bir örneği daha.

`mek:astrosit → mek:leptin` köprüsü 36131679'dan kuruldu: astrositler leptin taşıma/metabolizma kapasitesine sahip. Böylece VA128–VA133'teki glia devresi leptin düğümüne ikinci bir yoldan bağlandı.

## 3. Graf ve matris v70

| Ölçü | VA133 | VA134 |
|---|---|---|
| Kenar | 634 | **648** (+14) |
| Düğüm | 337 | **342** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 29106.6 > hipotalamus 12242.0 > leptin 11796.6 > POMC-AgRP 9070.1 > iştah 7009.4 > iddia2263 6034.7.

## 4. Dürüst kısıt

- 3/5 kayıt fare; `ANIMAL_MECHANISM`, K12e korundu.
- Derleme kaynaklar birincil deney değil.
- "Diyet şekeri" fruktoz ile eşitlenmedi.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Sorgu terimi ile kanıtın türü ayrı şeyler: `human oligodendrocyte precursor leptin` sorgusu, sonucunda **fare** bir snRNA-seq çalışması getirdi. Eğer başlık/özet okunmadan "insan" diye etiketlenseydi, grafikte yanlış bir insan kanıtı oluşurdu. Her kaydın türü ayrı doğrulanmalı — arama terimi değil, kaynak kendisi belirleyici.

## 6. VA44 → VA134 zinciri

VA44–VA133 → **VA134: diyet şekeri → hipotalamik iltihap köprüsü, glia tek-hücre katmanı ve astrosit→leptin bağlantısı eklendi; 648 kenar/342 düğüm; matris v70**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va134_seker_gliosis.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
