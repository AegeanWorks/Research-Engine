# VA89 — İnsan fruktoz+leptin+iştah ama CNS yok; matris v25

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Tam metin doğrulaması: 28287413

**PMID 28287413** (Yau et al., *Nutrients* 2017, PMC5372921) — ledger'da **yok**, tam metin okundu:

- 10 sağlıklı erkek, 3 gün **120 g/gün fruktoz** takviyesi, 4-kol tek-kör crossover, 36 g fruktoz / 39.6 g glukoz test içeceği, ¹³C nefes testiyle mide boşalması.
- **Aynı protokolde ölçülenler:** 60 dk **iştah VAS** (açlık, tokluk, ileride yeme), **plazma leptin Luminex multipiks** ile (ghrelin/insulin/GIP ile birlikte), laktat, trigliserit, serum fruktoz.
- Sonuç: fruktozda mide boşalması hızlandı; **leptin iAUC değişmedi (p=0.999)**; ghrelin baskılanmasında gecikme eğilimi.
- **CNS ölçümü YOK** → üçlü değil, ama **fruktoz + leptin + iştah** üçlüsünün (beyin hariç) tek örneği.

Bu, "leptin kolunu atlayan CNS çalışmaları" deseninin ters yüzü: burada leptin ve iştah var, beyin yok. Üçlü hücresinin neden yine dolmadığı tam olarak bu.

**PMID 21613559** (Stanhope et al., AJCN 2011) — core abstract: 8 hafta fruktoz/glukoz içecek, 24 h glukoz/insulin profilleri; leptin/CNS/iştah yok → `MEASUREMENT_ABSENT` ile işaretlendi.

## 2. Graf ve matris v25

| Ölçü | VA88 | VA89 |
|---|---|---|
| Kenar | 174 | **180** (+6) |
| Düğüm | 158 | **160** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz **3370.4** > iddia 2263 3293.5 > POMC-AgRP 3075.2 > leptin **2811.0** > hipotalamus 1878.3. Sıralama korundu; leptin yeni kanıt kenarıyla biraz daha merkezîleşti.

Matris **v25** — üçlü satırı 28287413'ü "fruktoz+leptin+iştah var, CNS yok" olarak not ediyor.

## 3. Dürüst kısıt

- 28287413 tam metinle, 21613559 yalnızca core abstract ile doğrulandı.
- 28287413'te leptin AUC null — pozitif nedensel bulgu değil, ölçülmüş bir sonuç.
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 4. VA44 → VA89 zinciri

VA44–VA88 → **VA89: insan fruktoz+iştah+leptin (Luminex) çalışması tam metinden doğrulandı ama CNS yok; 21613559 eklendi; 180 kenar/160 düğüm; matris v25 üçlü hücresi DOLU ve tek çalışmaya dayanıyor**.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va89_luminex_istah.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
