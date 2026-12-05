# VA131 — Fruktoz→tanycit köprüsü kapandı; bariyer plastisitesi; matris v67

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; tam metin alıntısı esas.

## 1. Eksik köprü

VA129–VA130'da tanycit devresi kurulmuştu ama **fruktoz ile tanycit arasında doğrudan kenar yoktu**. Arama üç sonuç verdi; ikisi kongre özeti, biri daha önce bağlanmış olan PMID 35807744. Tam metnini okuyunca:

> "`In tanycyte cultures, we evaluated the effects of **glucose and fructose** and a mix of both hexoses on HC activity.`"

Yani fruktoz doğrudan tanycit kültüründe ölçülmüş. `mek:fruktoz → mek:tanycit` kenarı eklendi; 35807744'ün mevcutkenları `FULLTEXT_VERIFIED`'e yükseltildi. Ayrıca insan iPSC kültürü (42259293) tam metinle doğrulandı.

## 2. Bariyer plastisitesi

**PMID 23562080** (tanycit VEGF-A, fare) tam metni/özeti:

> "`the decrease in blood glucose levels during fasting alters the structural organization of this blood-hypothalamus barrier, resulting in the improved access of metabolic substrates to the arcuate nucleus… VEGF-A expression in tanycytes modulates these barrier properties.`"

VA128'de bariyeri "pencereli" olarak kurmuştuk, VA130'da "dinamik" demiştim; bu kaynak mekanizmayı adlandırıyor: **tanycit VEGF-A**. Üç düğüm birbirine bağlandı: tanycit ↔ BBB ↔ CVO.

**PMID 27166944** (NG2-glia, fare): erişkin NG2-glia ablasyonu birincil leptin direnci ve obeziteye yol açıyor; median eminence'de LepR dendritlerini koruyorlar. Yeni `mek:NG2_glia` düğümü kuruldu ve `mek:leptin`, `mek:CVO`, `mek:hipotalamus`'a bağlandı.

## 3. Tamamlanan zincir

```
fruktoz → tanycit → POMC-AgRP → iştah
            ↕ (VEGF-A)      ↑
        BBB / CVO ← leptin (NG2-glia ile destekleniyor)
```

Bu, projenin başlangıcındaki "fruktoz → hipotalamus → iştah + leptin" üçlüsünün artık **iki bağımsız giriş yoluyla** (kan kaynaklı metabolit ve leptin sinyali) aynı hücresel arayüzde birleştiğini gösteriyor.

⚠ 35807744 ve 23562080 sıçan/fare; 27166944 fare. İnsan kanıtı yalnızca 42259293 iPSC kültürü. K12e korundu.

## 4. Graf ve matris v67

| Ölçü | VA130 | VA131 |
|---|---|---|
| Kenar | 603 | **615** (+12) |
| Düğüm | 328 | **331** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 28737.9 > hipotalamus 10946.4 > leptin 10820.1 > POMC-AgRP 8659.6 > iştah 6302.8 > iddia2263 5866.4.

## 5. Dürüst kısıt

- "Fruktoz tanycit kültüründe ölçüldü" ifadesi hemichannel aktivitesi bağlamında; leptin/AgRP ile aynı deney değil.
- 3 yeni düğümden ikisi PMID, biri hücre tipi; doğrudan insan protokolü eklenmedi.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

VA129'da "fruktoz–tanycit bağlantısı yok" görünüyordu; kaynak aslında 2018 tarihli bir çalışmada vardı ve özetinde açıkça yazıyordu. Önceki turlar o çalışmayı **sükroz/hipotalamik nörogenez** bağlamında bağlamıştı; aynı çalışmanın tanycit kültürü kolunu görmemişiz. Bir kayıt birden fazla bağlantı taşıyabilir; tek bağlamla bağlamak, geri kalan kenarları görünmez kılar.

## 7. VA44 → VA131 zinciri

VA44–VA130 → **VA131: fruktoz→tanycit doğrudan köprüsü tam metinle kapatıldı; tanycit VEGF-A bariyer plastisitesi ve NG2-glia leptin algısı eklendi; 615 kenar/331 düğüm; matris v67**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va131_fruktoz_tanycit.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
