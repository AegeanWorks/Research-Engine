# VA96 — İnsan beyninde endojen fruktoz tam metin; matris v32

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Tam metin yükseltmesi: PMID 28239653 (PMC5313070)

VA78'de yalnızca core abstract ile eklenmişti. Tam metin doğruladı:

- **8 sağlıklı insan**, 4T ¹H-MRS, 4 saat hiperglisemik klamp (plazma glukoz ~12 mmol/L).
- İntraserebral glukoz 10 dk'dan, **intraserebral fruktoz 20 dk'dan** itibaren arttı; fruktoz değişimi glukozunkinin **~%30–35'i** (≈0.5 vs 1.5 mmol/L).
- Beyin fruktoz değişimi **beyin glukozuyla** korele (β=0.18, p<0.0001), **plazma fruktozuyla değil** (p=0.36) → kaynak endojen poliyol yolu.
- Makale **Luo 2015'i (PMID 25941364) doğrudan referans alıyor** — üçlü kanıt çalışmasıyla alıntı zinciri kuruldu.

⚠ **Kritik sınırlamalar**: **oksipital lob** tarandı, **hipotalamus değil**; leptin/iştah ölçülmedi; sorbitol sinyali glukoz/fruktozla tam örtüşüyor; yalnızca değişim, mutlak konsantrasyon yok. Yani bu, üçlü hücresini doldurmaz — **endojen fruktoz kolunun insan kanıtıdır**.

**PMID 31166222** (derleme, core abstract): endojen fruktoz üretiminin karaciğer, renal korteks **ve beyin hipotalamik bölgelerinde** olduğunu belirtiyor. İkisi de ledger'da zaten vardı → bu tur yeni eksik kayıt değil, **kanıt düzeyi yükseltmesi**.

## 2. Graf ve matris v32

Yeni düğüm **mek:MRS_BRAIN_FRUCTOZ**; `FULLTEXT_VERIFIED`, `MEASUREMENT_ABSENT` (leptin) ve `CITATION_LINK` (→ 25941364) kenarları eklendi.

| Ölçü | VA95 | VA96 |
|---|---|---|
| Kenar | 209 | **215** (+6) |
| Düğüm | 169 | **172** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz **3963.5** > **leptin 3566.8** > iddia 2263 3400.6 > POMC-AgRP 3398.2 > hipotalamus 2159.6. Leptin 2. sıraya çıktı — yeni `MEASUREMENT_ABSENT` kenarının etkisi; **yeni insan leptini kanıtı değil**.

## 3. Dürüst kısıt

- MRS çalışması hipotalamusu taramadı; "beyin" genellemesi yapılmadı.
- 31166222 yalnızca core abstract ile doğrulandı.
- §A.4 korundu; ledger'a yazılmadı.

## 4. VA44 → VA96 zinciri

VA44–VA95 → **VA96: insan beyninde poliyol yoluyla fruktoz üretimi tam metinle doğrulandı (oksipital; leptin yok; 25941364'e atıf); 215 kenar/172 düğüm; matris v32 üçlü hücresi DOLU**.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va96_insan_beyni_mrs.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
