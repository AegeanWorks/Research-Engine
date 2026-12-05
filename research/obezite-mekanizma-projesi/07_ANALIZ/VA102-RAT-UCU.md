# VA102 — Kemirgende üçlü benzeri protokol; matris v38

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. PMID 18627777 (ledger'da YOK)

Core abstract doğrulaması — sıçanlar 2 hafta sukroz/glukoz/fruktoz çözeltisi + standart yem:

- Tüm şeker gruplarında **toplam kalori alımı ve kilo arttı** (yem tüketimi azalmasına rağmen).
- **Aynı protokolde**: serum **leptin ↑**, PYY ↓, fruktoz grubunda ghrelin ↑; hipotalamik **NPY mRNA ↓**, sukroz/fruktozda **CB1 mRNA ↑**, glukoz/fruktozda **POMC mRNA ↓**.

## 2. Önemi

Bu, kemirgenlerde **periferik leptin + hipotalamik nöropeptit ifadesinin aynı protokelde ölçülebildiğini** gösteriyor — yani üçlü benzeri kombinasyon biyolojik olarak imkânsız değil. İnsanda eksik olması **tür- ve yöntem-özgü** bir boşluk: insan çalışmaları leptin'i ölçüp beyin görüntülemesi yapıyor ama hipotalamik moleküler okuma yapamıyor; kemirgenler ise moleküler okuma yapıp fMRI/CNS fonksiyonunu aynı ölçekte yakalayamıyor.

⚠ Sıçan verisi; K12e gereği insana aktarım yok. Leptin burada **yüksek** (insan fruktoz çalışmalarındaki null/azalma ile aynı yönde değil) — bu da kompartman/zaman farkını bir kez daha gösteriyor.

## 3. Graf ve matris v38

| Ölçü | VA101 | VA102 |
|---|---|---|
| Kenar | 244 | **248** (+4) |
| Düğüm | 182 | **183** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz 4672.4 > leptin 3984.7 > POMC-AgRP 3737.6 > iddia 2263 2631.4 > hipotalamus 2604.6. Sıralama korundu.

## 4. Dürüst kısıt

- Yalnızca core abstract (tam metin subscription).
- Sıçan; insan üçlü hücresini doldurmaz.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA102 zinciri

VA44–VA101 → **VA102: kemirgen üçlü benzeri protokol (leptin + hipotalamik POMC/NPY aynı çalışmada) eklendi; 248 kenar/183 düğüm; matris v38 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va102_rat_ucu.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
