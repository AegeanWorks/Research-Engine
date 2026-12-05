# VA369 — RS_fMRI kaynakça çeşitlendi (58. tur); matris v305

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; aracılık modeli, keşifsel bölge ve amigdala null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA368-kanonik-v293.csv dosyasından sıfırdan hesaplandı. 39-kaynak katmanında **RS_fMRI** (66 kenar) vardı; hedef RS_fMRI seçildi (alfabetik ilk; son doğrudan hedef VA351'de 36→39 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va369.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42763643** (2026, Int J Endocrinol Metab) | 676 HCP yetişkini, rs-fMRI | BMI/hematokrit/TSH-biliş ilişkisini geniş ağlar **aracılık etti** (nedensellik değil). |
| **42975146** (2026, Brain Behav) | 50 hiperlipidemi + 54 kontrol | SDMT düştü, frontal/temporal/serebellar aktivite değişti; sağ temporal bulgu **keşifsel**. |
| **41332183** (2025, Physiol Rep) | Perinatal batı diyeti, makak bebek | Duyusal bağlantılar değişti **AMA** amigdala katkısı önemli değildi. |

Sonuç: farklı kaynak **39 → 42**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `resting-state fMRI+obesity+connectivity`, `rs-fMRI+HFD+mice`, `RS-fMRI+fructose+brain`; K5 no-difference/not-significant/decreased sorguları.
- **41332183** amigdala bağlantısının sınıflandırmaya katkı sağlamadığını kaydetti → `MEASUREMENT_ABSENT`.
- 42780438, 42058712, 42755846, 41794671, 42280314 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Ağ aracılığı:** 42763643 metabolik risk-biliş ilişkisini geniş dinlenme ağlarının aracılık ettiğini verdi → ağ düzeyi, nedensellik yok.
- **Hiperlipidemi:** 42975146 spontan aktivite ve FC değişimini gösterdi; bölgesel ilişki keşifsel → `PARTIAL_MEASUREMENT`.
- **Duyusal:** 41332183 perinatal diyetin duyusal bağlantıları değiştirdiğini, amigdalayı etkilemediğini kaydetti → iştah bağlamı köprüsü.
- **Beşli açık:** rs-fMRI ağ/kortikal düzey ölçer; hipotalamus + RS_fMRI + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (amigdala null'u; keşifsel bölge; aracılık modeli) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — insan kortikal ağ | **Tuttu** (insan kohortları + makak) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan kohortları ve makak modeli; §A.4 korundu. Aracılık analizi nedensellik kurmaz, 42975146'nın sağ temporal bulgusu keşifsel, perinatal diyet deneysel uygulamadır; öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v305

| Ölçü | VA368 | VA369 |
|---|---|---|
| Kenar | 2618 | **2627** (+9) |
| Düğüm | 1086 | **1089** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 218462.0 > iştah 140540.4 > hipotalamus 104452.5 > inflamasyon 52806.3 > leptin 52348.1 > CBF 38522.3.

## 8. AIKit iç-işleyiş bulgusu

202 uygulamanın ardından rule 7, RS_fMRI'yi tek bir 'obezitede bozulan bağlantı' anlatısından çıkarıyor: geniş ağlar metabolik risk ile bilişi aracılık ediyor, hiperlipidemide bölgesel bulgu keşifsel kalıyor ve perinatal diyet duyusal ağları değiştirirken amigdalayı etkilemiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA369 zinciri

VA44–VA368 → **VA369: RS_fMRI 39→42 kaynağa çıkarıldı (ağ aracılığı, keşifsel hiperlipidemi bulgusu, amigdala null'u); 2627 kenar/1089 düğüm; matris v305**. 39-kaynak katmanında 2 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va369_rs_fmri_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
