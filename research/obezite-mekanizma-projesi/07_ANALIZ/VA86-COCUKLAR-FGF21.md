# VA86 — Çocuk iştah çalışmaları ve insan FGF21; matris v22

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Doğrulanan üç aday (core abstract)

| PMID | Tasarım | Ölçülen | Eksik |
|---|---|---|---|
| 30691085 | 32 erkek çocuk (9–14), 4 içecek crossover | iştah VAS + ad libitum pizza | **fruktoz-özgü kol yok**, leptin yok, CNS yok |
| 29570607 | 28 kız çocuk (9–14), aynı desen | iştah VAS + yem | aynı eksikler |
| 29107295 | 40 obez insan, 75 g fruktoz tolerans + klamp | **FGF21** 3 kat arttı, metabolik sonuçlarla ilişkili | leptin yok, CNS yok, iştah yok |

Üçü de ledger/register'da **0 hit**. 29107295 önemli: insan fruktozuna hormonal yanıt var ama ölçülen hormon **FGF21**, leptin değil — bir kez daha "doğru maruziyet, yanlış hormone kolu" deseni.

## 2. Graf ve matris v22

| Ölçü | VA85 | VA86 |
|---|---|---|
| Kenar | 159 | **167** (+8) |
| Düğüm | 149 | **152** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Yeni kenarların çoğu `MEASUREMENT_ABSENT` (fruktoz-özgü kol yok / leptin yok) — eksiklik haritası genişledi, kanıt haritası değil. Betweenness: iddia 2263 **3060.8** > fruktoz **3003.8** > POMC-AgRP 2864.8 > leptin 2127.2 > hipotalamus 1759.2.

Matris **v22** — üçlü satırı absent-map genişlemesini not ediyor.

## 3. Dürüst kısıt

- Üç çalışma da core abstract ile doğrulandı (tam metin okunmadı); ölçüm listeleri abstract/MeSH düzeyinde.
- Çocuk çalışmalarında "şekerli içecek" kategorisi fruktoz-özgü değil; bu yüzden `MEASUREMENT_ABSENT` kodlandı, `PARTIAL_MEASUREMENT` değil.
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 4. VA44 → VA86 zinciri

VA44–VA85 → **VA86: iki çocuk iştah RCT'si ve insan FGF21 çalışması doğrulandı — üçü de ledger'da yok, üçünde de leptin/CNS kolu yok; eksiklik haritası 167 kenar/152 düğüme çıktı; matris v22 üçlü hücresi DOLU ve tek çalışmaya dayanıyor**.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va86_cocuklar_ve_fgf21.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
