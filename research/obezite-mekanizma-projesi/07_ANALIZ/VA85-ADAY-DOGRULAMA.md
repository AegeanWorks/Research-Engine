# VA85 — İki adayın doğrulanması; matris v21

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Doğrulanan adaylar

| PMID | Tür | Ölçülen | Eksik |
|---|---|---|---|
| **25449399** | **sıçan** (Physiol Behav 2015), core abstract | 24 h seyreltik şeker çözeltisi → **hipotalamik tokluk peptitleri**; fruktozda trigliserit ×2 | insan değil; ölçülen panelde **leptin yok** |
| **30364080** | **insan**, tam metin (Front Nutr 2018, PMC6191474) | 7 erkek, yarı-katı öğün + 40 g glukoz/**fruktoz**, 2h iştah VAS + kan | **leptin ölçülmedi** (kan paneli: glukoz/laktat/trigliserit), CNS yok |

30364080'nin tam metninde "Laboratory" bölümünde kan sadece **glukoz, laktat, trigliserit** için analiz edilmiş; leptin yalnızca tartışmada literatür arka planı olarak geçiyor. Yine **fruktoz + iştah var, leptin kolu yok** — VA84'teki 26107810 ile aynı near-miss deseni.

İkisi de ledger/register'da **0 hit** — eksik kayıt sayısı yediyi buldu (2091 yanlış indeksli; 15181085, 33352724, 23512943, 24828025, 26107810, 25449399, 30364080 yok).

## 2. Graf ve matris v21

| Ölçü | VA84 | VA85 |
|---|---|---|
| Kenar | 153 | **159** (+6) |
| Düğüm | 147 | **149** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

`mek:leptin`'e iki yeni `MEASUREMENT_ABSENT` kenarı daha eklendi (bu çalışmalarda leptin ölçülmedi). Betweenness: iddia 2263 **2987.2** > fruktoz 2875 > POMC-AgRP 2786.5 > leptin 1977.6 > hipotalamus 1724.7. Sıralama korundu.

Matris **v21** — üçlü satırı near-miss listesini güncelledi.

## 3. Dürüst kısıt

- 25449399 yalnızca core abstract ile doğrulandı (tam metin subscription); "leptin panelde yok" ifadesi abstract'taki peptit listesine dayanıyor.
- Kalan ~100 SS kaydı başlık düzeyinde; tümü tam metin okunmadı.
- K12e/K12g korundu; §A.4 korundu; ledger'a yazılmadı.

## 4. VA44 → VA85 zinciri

VA44–VA84 → **VA85: sıçan hipotalamik peptit çalışması ve insan fruktoz+iştah çalışması doğrulandı — ikisinde de leptin kolu yok, ikisi de ledger'da yok; 159 kenar/149 düğüm; matris v21 üçlü hücresi DOLU ve hâlâ tek çalışmaya dayanıyor**.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va85_aday_dogrulama.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
