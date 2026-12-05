# VA126 — BBB sınırı ve MRS uyarısı; 3 tam metin yükseltmesi; matris v62

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uyarısı da kanıt türüdür.

## 1. Üç tam metin yükseltmesi

VA125'te özet düzeyinde bağlanan üç CNS kaydının `fullTextXML` gövdesi okundu:

| PMID | Tam metin alıntısı |
|---|---|
| 42519336 | "`GLUT5 (SLC2A5) stands out as a selective and conserved microglial marker…`" |
| 41843684 | "`Microglia are the only cells in both the CNS and GBM microenvironment that express GLUT5… mice lacking GLUT5 show increased resistance to GBM`" |
| 42429375 | "`Hippocampal neurons exhibited strong sodium-sensitive, phlorizin-responsive fructose uptake… selective induction of Sglt1`" |

Altı kenar `FULLTEXT_VERIFIED`'e yükseltildi.

## 2. Yeni arayüz katmanı: BBB ve MRS uyarısı

Yeni konu taraması (`fructose + GLUT5 + blood-brain barrier`) iki kayıt verdi:

- **PMID 42793217** — SLC2/SLC5 taşıyıcı derlemesi → `mek:GLUT5` `REVIEW_LINK`.
- **PMID 41873554** — "`[6,6-²H₂]glucose, which is transported across the BBB, and `[6,6-²H₂]fructose`, which does not cross the BBB`" ve "`body metabolism of fructose produces HOD that also appears in the brain… with an initial rate substantially greater than following glucose`".

Bu ikinci bulgu doğrudan `mek:MRS_BRAIN_FRUCTOZ` düğümünü ilgilendiriyor: fruktoz sonrası beyin döteryum MRS sinyali **yerel fruktoz metabolizmasına atfedilemez**; büyük kısmı vücut metabolizmasından gelen HOD olabilir. Bu yüzden kenar `PARTIAL_MEASUREMENT` olarak eklendi — sinyal yok sayılmadı, ama kapsamı daraltıldı.

Ayrıca `mek:BBB` düğümü kuruldu: glukoz BBB'yi geçer, fruktoz geçmez. Bu, merkezî fruktoz maruziyeti tartışmasına somut bir sınır koyuyor.

⚠ Çalışma **fare** ve MRS yöntem çalışması; K12e aktarımı yok.

## 3. Graf ve matris v62

| Ölçü | VA125 | VA126 |
|---|---|---|
| Kenar | 539 | **549** (+10) |
| Düğüm | 305 | **308** (+3: iki PMID + BBB) |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 26068.0 > hipotalamus 9374.2 > leptin 9253.5 > POMC-AgRP 7900.5 > iştah 5518.7 > iddia2263 5510.5.

## 4. Dürüst kısıt

- Tanycyte / circumventricular organ sorguları EPMC 503 döndürdü; bu yollar denenemedi — yokluk kanıtı değil.
- 41873554 bir yöntem çalışması; sonuçları fare modeliyle sınırlı.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

VA100'de üçlü çalışmanın fMRI sinyalinin kortikal olduğu, hipotalamik ROI'nin null olduğu bulunmuştu. VA126 bunun bir başka katmanını gösteriyor: bir MRS sinyali **ölçüldüğü organa bile ait olmayabilir**. Gap-record'un "ölçüldü mü?" sorusu, "sinyal nereden geliyor?" sorusunu da kapsamıyor.

## 6. VA44 → VA126 zinciri

VA44–VA125 → **VA126: 3 CNS kaydı tam metne yükseltildi; BBB düğümü ve MRS kaynak-atıf uyarısı eklendi; 549 kenar/308 düğüm; matris v62**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va126_bbb_mrs_fulltext.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
