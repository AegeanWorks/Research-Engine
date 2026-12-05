# VA95 — KHK-mikroglia tam metin; matris v31

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Bu turun özel durumu: eksik değil, bağlanmamış

Doğrulanan iki kayıt **ledger'da zaten vardı** (37907746 → iddia 2079; 30572328). Yani bu tur yeni bir indeksleme atlaması değil, **mevcut kayıtların boşluk kaydıyla ilişkilendirilmemiş olması** durumunu gösteriyor:

- **PMID 37907746** tam metin (PMC10689812): **leptin reseptörü eksik (db/db)** farelerde hipokampus poliyol yolu (AR→sorbitol→SDH→fruktoz) aktivasyonu; **KHK esas olarak mikroglialarda**; NOX4'ün mitokondriye translokasyonu → ROS → sinaptik/CA1/C1 öğrenme bozukluğu; **Khk knockdown** tüm bunları düzeltti. ⚠ Leptin konsantrasyonu ölçülmedi — genetik LepR modeli; insan yok.
- **PMID 30572328** core abstract: dişi sıçan, 9 hafta kronik stres + fruktoz → hipotalamik Akt sinyali ↓, glukokortikoid ↑; **NPY/AgRP/POMC/CART ve leptin reseptörü/SOCS3 değişmedi** (null). İnsan yok.

İkisi de `FULLTEXT_VERIFIED` / `ANIMAL_MECHANISM` olarak grafe bağlandı. Yeni düğüm: **mek:NOX4**.

## 2. Graf ve matris v31

| Ölçü | VA94 | VA95 |
|---|---|---|
| Kenar | 202 | **209** (+7) |
| Düğüm | 166 | **169** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz **3830.3** > iddia 2263 3375.5 > **leptin 3343.0** > POMC-AgRP 3318.7 > hipotalamus 2079.6. Leptin, POMC-AgRP'yi geçti; bu iki yeni kaydın leptin düğümüne bağlanmasından kaynaklanıyor, **yeni bir insan kanıtı değil**.

## 3. Dürüst kısıt

- 37907746 tam metin, 30572328 yalnızca core abstract ile doğrulandı.
- İkisi de kemirgen; K12e gereği insana aktarım yapılmadı.
- §A.4 korundu; ledger'a yazılmadı (zaten vardı, değiştirilmedi).

## 4. VA44 → VA95 zinciri

VA44–VA94 → **VA95: ledger'da zaten bulunan iki mekanizma kaydı (KHK-mikroglia tam metin, stres+fruktoz sıçan) ilk kez boşluk haritasına bağlandı; 209 kenar/169 düğüm; matris v31 üçlü hücresi DOLU**.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va95_khk_mikroglia.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
