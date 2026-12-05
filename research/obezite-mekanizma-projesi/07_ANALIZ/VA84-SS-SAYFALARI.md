# VA84 — Semantic Scholar sayfaları EPMC tavanını aştı; matris v20

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Alternatif indeks ile tavan aşıldı

VA83'te Europe PMC alıntı uç noktası `offSet ≤ 49` ile sınırlı kalmıştı (~350 kayıt NON_ANSWER). Bu tur **Semantic Scholar offset sayfalama** kullanıldı:

- `offset=100,200,300,400` → **400 kayıt** indirildi (her biri 100), `next=500`;
- VA77'deki ilk 100 kayıtla birlikte **~500 alıntı eseri** başlık düzeyinde taranmış oldu.
- ⚠ Başlık düzeyi taramadır; tam metin doğrulaması sadece adaylar için yapıldı. EPMC tavanı aşıldı ama "hepsi okundu" denmez.

## 2. Tam metin doğrulaması: 26107810 bir near-miss

**PMID 26107810** (Wölnerhanssen et al., PLoS One 2015, PMC4481317) — ledger'da **yok**:
- 12 sağlıklı erkek, çift-kör crossover: 75 g glukoz / **25 g fruktoz** / plasebo, **istirahat fMRI** + iştah VAS.
- Tam metin "Laboratory analysis" bölümünde ölçülenler açıkça: **GLP-1, insulin, glukoz, GIP**.
- **LEPTIN ÖLÇÜLMEDİ** — leptin yalnızca girişte arka plan olarak geçiyor ("adiposity signals, e.g. leptin and insulin").
- Sonuç: fruktozda amigdala/hipokampus/OFC bağlantılılığı, glukozda striatum; insulin ile korelasyon.

Yani bu, **insan + fruktoz + CNS + iştah** çalışması ama **leptin kolu yok** → üçlü değil, `PARTIAL_MEASUREMENT`. Ayrıca `mek:leptin`'e `MEASUREMENT_ABSENT` kenarıyla "bu CNS çalışmasında leptin ölçülmedi" olarak bağlandı.

**Bu bulgu önemli:** üçlü hücresinin hâlâ neden tek çalışmaya (PMID 25941364) dayandığını gösteriyor — CNS+fruktoz+iştah çalışmaları var, ama leptin kolunu atlıyorlar.

## 3. Beşinci ledger-eksik leptin çalışması

**PMID 24828025** (Lana et al., J Nutr 2014) — core abstract ile doğrulandı, ledger'da **0 hit**:
- 7842 İspanyol erişkin, kesitsel; SSB tüketimi ile plazma leptin ilişkisi.
- 1 porsiyon/gün artış → erkeklerde leptin **+2.73% (p=0.01)**, normal kilolu kadınlarda **+4.57% (p=0.01)**.
- **CNS yok, kesitsel** → nedensel iddia yok; `EVIDENCE_LINK` + `PARTIAL_MEASUREMENT`.

## 4. Graf ve matris v20

| Ölçü | VA83 | VA84 |
|---|---|---|
| Kenar | 148 | **153** (+5) |
| Düğüm | 145 | **147** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: iddia 2263 **3172.2** > fruktoz 2777 > POMC-AgRP 2734.5 > leptin 1892.8 > hipotalamus 1664.6. Sıralama VA83 ile aynı; yeni kenarlar marjinal değişim yaptı.

Matris **v20** — üçlü satırı artık near-miss ve kesitsel çalışmayı ayrı ayrı not ediyor.

## 5. Dürüst kısıt

- 400 SS kaydı başlık düzeyinde; 25449399 ("sugar solutions on hypothalamic appetite regulation") tam metin okunmadı, aday olarak kayıtlı.
- 27207544 ve 23280226 gibi CNS adayları ledger'da zaten var — tekrar eklenmedi.
- K12e/K12g korundu; §A.4 korundu; ledger'a yazılmadı.

## 6. VA44 → VA84 zinciri

VA44–VA83 → **VA84: SS offset sayfaları EPMC tavanını aştı (~500 eser başlık düzeyinde); 26107810 tam metinde fruktoz+CNS+iştah var ama LEPTIN YOK (near-miss, üçlünün tek örnekliğini açıklıyor); 24828025 5. ledger-eksik insan leptin çalışması; 153 kenar/147 düğüm; matris v20 üçlü hücresi DOLU**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va84_ss_sayfalari.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
