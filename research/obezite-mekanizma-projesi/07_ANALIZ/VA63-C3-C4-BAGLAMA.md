# VA63 — C3 ve C4 toplulukları bağlandı; kapsama matrisi v3

**Tarih:** 2026-11-22
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Karakterize edilen topluluklar

| Topluluk | Boyut | İçerik | Haritaya bağlantı |
|---|---|---|---|
| **C3** | 31 düğüm (24 iddia + 6 PMID + `fibrat`) | **fibrat/PPAR + insan BOS leptini + POMC promotoru** (ör. iddia 1919: *insan BOS leptini ölçülebilir, plazmayla r=0.79*; 1917: fibrat altında BOS leptini prospektif çalışma yok) | `COMMUNITY_LINK` → `mek:leptin` |
| **C4** | 29 düğüm (25 iddia + PMID 30883194 + `emzirme`/`sezaryen`/`sibling`) | **emzirme/sezaryen kohortları + iddia 2258** (insan BOS fruktoz/sorbitol ölçümü) | `COMMUNITY_LINK` → `iddia:2258` |

**Dikkat çekici:** C4, zaten parça ölçüm olarak haritada olan **iddia 2258'i bizzat içeriyor** — yani BOS fruktoz/sorbitol ölçümü, kohort Hepsi bir arada bir topluluğun parçası. C3 ise insan **BOS leptini** ölçümünü (1919) taşıyor — üçlünün hormon hücresine yeni bir gerçek kaynak.

## 2. Kapsama matrisi v3

`VA63-matris-v3.csv` — 6 satır. Leptin/GLP-1 hücresinin taşıyıcıları artık **iki**:

| Hücre | Taşıyıcılar |
|---|---|
| CNS-fruktoz/poliyol | 2257 (¹H-MRS), 2258 (BOS), **C4 topluluğu** |
| İştah örneği | 2254 (VAS), 42323164 (yakın-kaçan, hipotalamus CBF) |
| **Leptin/GLP-1** | **2253 (GLP-1/insülin), 1919 (insan BOS leptini, C3)** |
| **Tüm üçü birlikte** | **HÂLÂ YOK — T578/T588 açık** |

Yani üç bileşenin her birinin artık **birden fazla** gerçek insan ölçümü var; eksik olan hâlâ yalnızca "aynı protokolde üçü birlikte" hücresi.

## 3. Yeniden ölçüm

| Sıra | Düğüm | VA62 → VA63 betweenness |
|---|---|---|
| 1 | iddia:2263 (boşluk kaydı) | 150 → **169** |
| 2 | **mek:leptin** | 147 → **167** |
| 3 | iddia:152 | 127 → 124 |
| 4 | mek:POMC-AgRP | 78 → 63 |

**Yorum:** C3'ün BOS-leptin topluluğu leptin düğümünü neredeyse boşluk kaydının yanına getirdi (167 vs 169, fark 2). Graf artık iki merkez arasında **neredeyse eşit** bir gerilim gösteriyor: ölçülmüş hormon/mekanizma kütlesi ile ölçülmemiş üçlü kaydı. Bu, VA62'deki "iki merkez" gözleminin nicel olarak güçlenmiş hali.

## 4. Dürüst kısıt

- C3/C4 yalnızca topluluk etiketi olarak bağlandı; 53 iddianın tamamı tek tek okunmadı (örnekler doğrulandı).
- 1919 BOS leptini ölçümü gebelik/özel popülasyon bağlamında olabilir; genelleme yok.
- K12e/K12g: ayrı çalışmalar birleştirilemez. §A.4 korundu.
- T578/T588 **açık**; matrisin son hücresi hâlâ boş.

## 5. VA44 → VA63 zinciri

VA44–VA62 → **VA63: C3 (fibrat/BOS-leptin/POMC) ve C4 (kohort+BOS fruktoz) COMMUNITY_LINK ile bağlandı; matris v3'te her bileşenin 2+ gerçek insan ölçümü var, "üçü birlikte" hücresi boş; leptin merkezîliği 167'ye çıktı**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va63_c3_c4_baglama.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
