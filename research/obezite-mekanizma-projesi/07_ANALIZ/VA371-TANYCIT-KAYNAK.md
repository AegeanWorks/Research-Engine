# VA371 — tanycit kaynakça çeşitlendi (60. tur); matris v307

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; bazal null, yöntemsel kaynak ve stabil tanycit alanı ayrı tiplerle tutuldu. 39-kaynak katmanı tamamlandı.

## 1. Denetim ve hedef seçimi

Denetim VA370-kanonik-v295.csv dosyasından sıfırdan hesaplandı. 39-kaynak katmanında yalnızca **tanycit** (79 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA353'te 36→39 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va371.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **36271117** (2022, Sci Rep) | GFAP+ tanycit GLUT2 KO | Bazal yeme **normal**; açlık sonrası yeme azaldı, yemek gecikti, Pomc düzensiz. |
| **35563871** (2022, Cells) | Tany-Seq transkriptom kaynağı | Tanycit alt tipleri ve işlevleri haritalandı; yöntemsel kaynak. |
| **39272160** (2024, Cell Biosci) | APP/PS1 AD fare, cinsiyet farkı | Aβ/mikrogliosis değişti **AMA** tanycit alanı ve ZO-1 stabil; glukoz c-Fos yanıtı sınırlı. |

Sonuç: farklı kaynak **39 → 42**; 17 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `tanycyte+KO+mice+obesity+glucose`, `tanycyte+fructose+hypothalamus`, `tanycyte+GLUT1+food intake`; K5 no-effect/not-required/no-difference sorguları.
- **36271117** bazal yeme ve öğün deseninin değişmediğini kaydetti → `MEASUREMENT_ABSENT`.
- **39272160** tanycit alanı ve ZO-1'in stabil olduğunu verdi → `MEASUREMENT_ABSENT`.
- Annexin A1 ve tanycit sinap budama ön baskıları PMID taşımadığı için elendi; 42441404, 41945430, 41807678, 40316705, 42259293, 40507093 zaten grafikte.

## 4. Kopru ve sınırlar

- **GLUT2:** 36271117 tanycit glukoz algısının açlık sonrası yemeği yönettiğini verdi → iştah/POMC/hipotalamus köprüleri.
- **Transkriptom:** 35563871 III. ventrikül arayüzünü haritaladı → CVO/hipotalamus köprüleri (yöntemsel kapsam).
- **AD:** 39272160 cinsiyete özgü patolojiyi korunan tanycit alanıyla birlikte kaydetti → mikroglia/hipotalamus köprüleri.
- **Beşli açık:** fare tanycit KO/transkriptom/AD modelleri; fruktoz aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (bazal yeme null'u; tanycit alanı null'u; açlık karşı-yönü) |
| Ö3 — beşli açık | **Tuttu** (fruktoz ölçümü yok) |
| Ö4 — hayvan hipotalamus/III. ventrikül | **Tuttu** (fare tanycit modelleri) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte/önbaskı; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare tanycit KO/transkriptom/AD modelleri; §A.4 korundu. GLUT2 inaktivasyonu deneysel uygulamadır, öneri değil; Tany-Seq kaynak niteliğindedir, fizyolojik deney değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v307

| Ölçü | VA370 | VA371 |
|---|---|---|
| Kenar | 2637 | **2654** (+17) |
| Düğüm | 1092 | **1095** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 219659.6 > iştah 144229.5 > hipotalamus 106324.9 > inflamasyon 52976.1 > leptin 52573.1 > CBF 38764.4.

## 8. AIKit iç-işleyiş bulgusu

204 uygulamanın ardından rule 7, tanycit'i tek bir 'kan-beyin bariyeri glukoz taşıyıcısı' anlatısından çıkarıyor: GLUT2 kaybı bazal yemeyi etkilemiyor ama açlık sonrası yemeği engelliyor, transkriptom kaynağı hücre tiplerini ayırıyor ve amiloid patolojisinde tanycit alanı korunuyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA371 zinciri

VA44–VA370 → **VA371: tanycit 39→42 kaynağa çıkarıldı (bazal yeme null'u, transkriptom kaynağı, stabil tanycit alanı; iştah/POMC/CVO/mikroglia/hipotalamus köprüleri); 2654 kenar/1095 düğüm; matris v307**. 39-kaynak katmanı artık boş.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va371_tanycit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
