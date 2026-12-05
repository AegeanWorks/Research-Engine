# VA66 — 25. arama ve C15–C21 bağlandı

**Tarih:** 2026-11-22
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. 25. birincil arama — LEPTOB/üçlu

Sorgu: `"NCT03974139" OR "LEPTOB" OR ("leptin transport" AND cerebrospinal AND human AND fructose)` → **30 hit**, ama hepsi derleme (BBB/leptin sinyali 41254897, leptin sekresyonu 42509824, obezite+BBB 38678254…). **LEPTOB sonuç yayını yok, üçlü çalışma yok.**

Kümülatif: T578/T588 + VA59 (12) + VA61 (10) + CT.gov (2) + VA66 (1) = **25 arama, 0 üçlü çalışma**.

## 2. C15–C21 karakterize edilip bağlandı

| Topluluk | Boyut | Kimlik | Hedef |
|---|---|---|---|
| C15 | 14 | UPF/emülsatör + oksidasyon durumu | `mek:inflamasyon` |
| C16 | 13 | WNK1/SPAK **geri çekilen** kayıt + Korgan ön-baskı | `mek:hipotalamus` |
| C17 | 13 | MCAS kod-tarihçe (D89.40) | `iddia:1943` |
| C18 | 12 | NHANES DXA + egzersiz yoğunluğu | `mek:leptin` |
| **C19** | **11** | **EGR1 fruktoz×hipotalamus kanalı** (katman:EGR1) | `iddia:2787` |
| C20 | 11 | PNN matriks / FGF1 remisyon | `mek:POMC-AgRP` |
| C21 | 11 | termojenez/GPR75/OGT — fruktozla test edilmemiş | `katman:ACOT` |

C19, ledger'daki son katmanlardan EGR1'i (T683) temsil ediyor; C21 ise OGT/OGA'nın fruktoz yüklenmesiyle **test edilmediğini** taşıyor — yeni bir `MEASUREMENT_ABSENT` içeriği.

## 3. Yeniden ölçüm

| Sıra | Düğüm | VA65 → VA66 betweenness |
|---|---|---|
| 1 | **mek:leptin** | 353 → **458** |
| 2 | iddia:152 | 296 → 380 |
| 3 | iddia:2263 (boşluk kaydı) | 312 → 360 |
| 4 | mek:POMC-AgRP | 227 → 287 |

Her yeni topluluk leptin düğümünü biraz daha öne taşıyor (fark 41 → 98). Graf gittikçe **mekanizma ağırlıklı** hale geliyor; boşluk kaydı hâlâ ilk 3'te ama lider değil.

Kapsama matrisi v5 **değişmedi** — C15–C21 üçlü hücresine yeni ölçüm getirmedi; `VA66-yapi.csv` içinde `triad_cell_filled=NO — T578/T588 acik` olarak kayıtlı.

## 4. Dürüst kısıt

- 30 hit'in tamamı okunmadı; başlıklar ve tip (`review`) üzerinden sınıflandırma.
- 7 topluluk etiketleri örnek iddialardan; tam okuma yok.
- K12e/K12g: ayrı çalışmalar birleştirilemez. §A.4 korundu.
- T578/T588 **açık**; 25 arama sonucu null.

## 5. VA44 → VA66 zinciri

VA44–VA65 → **VA66: 25. arama da null; C15–C21 bağlandı; leptin 458 ile 1. sırada, ama "üçü birlikte" hücresi hâlâ boş**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va66_kucuk_topluluklar.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
