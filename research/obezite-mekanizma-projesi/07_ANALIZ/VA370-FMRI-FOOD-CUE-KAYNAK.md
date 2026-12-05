# VA370 — fMRI_food_cue kaynakça çeşitlendi (59. tur); matris v306

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; cinsiyet null'u, mütevazi öngörü ve korelasyonel BOLD ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA369-kanonik-v294.csv dosyasından sıfırdan hesaplandı. 39-kaynak katmanında **fMRI_food_cue** (60 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk; son doğrudan hedef VA352'de 36→39 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va370.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40773906** (2026, Appetite) | 45 kişi, BMI 29.5, gıda ipucu fMRI | İştah arttı, insula/motor aktivasyonu arttı, IFG-PrG bağlantısı **azaldı**. |
| **42089273** (2026, Int J Eat Disord) | 96 ARFID genci, gıda ipucu fMRI | Cinsiyetlere göre fenotip, iştah hormonu veya aktivasyon **farkı yok**. |
| **42938517** (2026, Behav Sci) | 172 kadın, gıda go/no-go fMRI | Bağlantı deseni Go tercihini **mütevazi** öngördü; doğrulama gerekli. |

Sonuç: farklı kaynak **39 → 42**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `food cue+fMRI+obesity+reward`, `food cue reactivity+fMRI+appetite`, `food cue+fMRI+leptin+ghrelin`; K5 no-difference/not-significant/decreased sorguları.
- **42089273** beklenen cinsiyet farklarının olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **42938517** öngörünün mütevazi olduğunu ve bağımsız doğrulama istediğini belirtti → `PARTIAL_MEASUREMENT`.
- 43051149, 42949946, 42657320, 42477311, 42834140, 41495379, 40806034 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **İnterosepsiyon:** 40773906 insula-motor devresini iştah duyumuna bağladı → iştah köprüsü.
- **Hormon null:** 42089273 ghrelin/CCK/PYY/oksitosin ve fMRI aktivasyonunda cinsiyet farkı bulmadı → iştah köprüsü + `MEASUREMENT_ABSENT`.
- **Öngörü:** 42938517 bağlantı tabanlı modelin sınırlı geçerliliğini verdi → iştah köprüsü.
- **Beşli açık:** insan reward/interoceptif kortikal sinyal; hipotalamus + fMRI_food_cue + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (cinsiyet null'u; azalan kontrol bağlantısı; mütevazi öngörü) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — insan reward/kortikal | **Tuttu** (üçü de insan fMRI) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan gıda ipucu fMRI; §A.4 korundu. Go/no-go eğitimi ve BOLD korelasyonları deneysel/ölçümsel uygulamalardır, öneri değil; 42938517'nin modeli bağımsız doğrulanmadı. Ledger'a yazılmadı.

## 7. Graf ve matris v306

| Ölçü | VA369 | VA370 |
|---|---|---|
| Kenar | 2627 | **2637** (+10) |
| Düğüm | 1089 | **1092** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 219187.2 > iştah 143637.2 > hipotalamus 104603.6 > inflamasyon 52881.5 > leptin 52445.8 > CBF 38610.5.

## 8. AIKit iç-işleyiş bulgusu

203 uygulamanın ardından rule 7, fMRI_food_cue'yu tek bir 'obezitede reward yanıtı artar' anlatısından çıkarıyor: insula iştahı motor eğilime bağlıyor, çocuk ARFID'de beklenen cinsiyet farkları çıkmıyor ve eğitim sonrası tercih yalnızca mütevazi öngörülüyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA370 zinciri

VA44–VA369 → **VA370: fMRI_food_cue 39→42 kaynağa çıkarıldı (insula interosepsiyonu, cinsiyet null'u, mütevazi öngörü; iştah köprüleri); 2637 kenar/1092 düğüm; matris v306**. 39-kaynak katmanında yalnızca tanycit kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va370_fmri_food_cue_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
