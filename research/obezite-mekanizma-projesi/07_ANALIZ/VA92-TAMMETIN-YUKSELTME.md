# VA92 — Bağırsak leptini tam metin doğrulaması ve düzeltme; matris v28

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Tam metin yükseltmesi

VA91'de PMID 19956534 yalnızca core abstract ile kaydedilmişti. Bu tur **PMC2780353 tam metni** okundu:

| Bulgular | Doğrulama |
|---|---|
| Oral fruktoz (2 g/kg) → mide suyu leptini **~10 kat** (15 dk; galaktoz etkisiz) | ✅ |
| Leptin reseptör antagonisti L39A/D40A/F41A etkiyi bloke etti | ✅ reseptör-spesifik |
| GLUT5 fırçamsı kenara 2.2× (fruktoz), 3.4× (fruktoz+leptin); GLUT2 2× | ✅ |
| PKCβII ve AMPKα fosforilasyonu; AMPKα2−/− farede etki kayboldu | ✅ |
| Karaciğer SREBP-1c/ACC-1/FAS ↑, Fiaf ↓, trigliserit ↑ | ✅ |
| CNS/hipotalamus ölçümü | **YOK** |

## 2. Önemli düzeltme: plazma leptinin zamanlaması

VA91'deki abstract notu "plazma leptin değişmedi" demişti. Tam metin bunu **düzeltiyor**:

- **15 dakikada** plazma leptin anlamlı değişmedi ✅ (abstract'in doğru olduğu pencere),
- **4 saatte** plazma leptin **1.50 → 2.85 ng/mL (p<0.05)** yükseldi (Table 1).

Yani "fruktoz leptini etkilemez" yanlış; **etki zaman-bağımlı ve kompartmana özgü**: önce mide lümeninde, sonra plazmada. Bu, insan çalışmalarındaki farklı leptin sonuçlarının (null vs pozitif) yorumlanmasında doğrudan önemli. Düzeltme `VA92-tammetin.csv`'de `CORRECTED` olarak kaydedildi.

## 3. Graf ve matris v28

Yeni düğüm **mek:GLUT5** eklendi; 3 `FULLTEXT_VERIFIED` kenarı (fruktoz, leptin, GLUT5) eklendi.

| Ölçü | VA91 | VA92 |
|---|---|---|
| Kenar | 192 | **195** (+3) |
| Düğüm | 164 | **165** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz **3613.2** > iddia 2263 3388.7 > POMC-AgRP 3205.2 > leptin 3060.5 > hipotalamus 2010.3. Sıralama korundu.

## 4. Dürüst kısıt

- Tam metin kemirgen (sıçan/fare) çalışması; K12e gereği insana aktarım yapılmadı.
- CNS ölçümü olmadığı için üçlü hücresi etkilenmedi.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA92 zinciri

VA44–VA91 → **VA92: bağırsak leptini↔GLUT5 döngüsü tam metinle doğrulandı; plazma leptin zamanlaması düzeltildi (15 dk null, 4 h +); mek:GLUT5 eklendi; 195 kenar/165 düğüm; matris v28 üçlü hücresi DOLU**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va92_tammetin_yukseltme.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
