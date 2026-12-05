# VA74 — 904 kenarın TAM doğrulanması (örnekleme yok) + 29. arama

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. 29. birincil arama

Sorgu: `(FRUKTOZ OR FRUCTOSE) AND (HYPOTHALAMUS OR HYPOTHALAMIC) AND (LEPTIN OR POMC OR AGRP) AND HUMAN AND (MRI OR MRS OR CSF) AND PUB_YEAR:[2018 TO 2026]` → **437 hit**, ilk 10'un tamamı derleme/hayvan (adipokine gut-brain 42564630, gut-brain-adipose 42525211, AMPK derlemesi 42934234, leptin tedavisi **fare** 41104579…). **Yeni insan üçlü birincili yok** — VA69 kanığı (PMID 25941364, 2015) hâlâ tek örnek.

## 2. Tam doğrulama — örnekleme YOK

Daha önce tur başına 12-20 kenar örneklenerek doğrulanmıştı. Bu tur **904 kenarın tamamı** tek bir deterministik kurala göre yeniden sınıflandırıldı:

| Karar | Kenar | Oran |
|---|---|---|
| **SUBSTANTIVE** (en az bir olumlu prose geçişi) | **315** | %34.8 |
| **NEGATED_ONLY_ARTIFACT** | **485** | %53.6 |
| **QUERY_ONLY_ARTIFACT** | 91 | %10.1 |
| NO_OCCURRENCE | 13 | %1.4 |

**Önceki kararlarla uyuşmayan: 212 / 904.** Yani örneklemeli doğrulamalar "substantive" oranını ciddi biçimde **fazla tahmin etmişti** (610 → 315).

## 3. Kanonik grafe etki: YOK

904 doğrulama kenarından **hiçbiri** VA73'ün kanonik 22 köprü kenarıyla kesişmiyor (`canonical_overlap=0`). Yani:

✅ Köprü→boşluk haritası (POMC-AgRP 1931 > leptin 1760.5 > iddia 2263 1704.5) değişmedi.
✅ Matris v10 üçlü hücresi dolu kaldı (PMID 25941364).
✅ Kanonik 113 kenar / 119 düğüm aynı.

Dürüst yorum: kalan artefakt şüphesi **yalnızca genel mekanizma kenarlarında**; bunlar zaten VA51–VA55 temizliğinde graften çıkarılmıştı. Tam doğrulama o temizliğin yönünü doğruluyor.

## 4. Dürüst kısıt

- Alias eşleştirmesi deterministik ama {(fruktoz, fructose, fruktos, hfcs…)} sınırlı; NO_OCCURRENCE 13 kenar bu yüzden çözülmedi.
- 212 uyuşmazlığın her biri `VA74-karsilastirma.csv`'de kanıt metniyle kayıtlı.
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA74 zinciri

VA44–VA73 → **VA74: 904/904 kenar örneklenmeden doğrulandı — 315 substantive, 576 artefakt; önceki örneklemeli "610 substantive" tahmini düzeltildi; kanonik köprü grafi ve üçlü kanıt etkilenmedi**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va74_tam_dogrulama.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
