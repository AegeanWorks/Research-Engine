# VA319 — GLUT5 kaynakça çeşitlendi (8. tur); matris v255

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; tümör karşı-yönü, GLUT5/AMPK bağırsak-karaciğer hasarı ve seçici Th17 etkisi ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA318-kanonik-v243.csv dosyasından sıfırdan hesaplandı. 31-kaynak katmanında **GLUT5** (50 kenar) vardı; hedef GLUT5 seçildi (son doğrudan hedef VA300'da 28→31 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va319.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42675041** (2026, Cell Death Dis) | ccRCC hücre/organoid + fare | GLUT5 artmış, KHK/ALDOB/TKFC azalmış; glukoz+fruktoz proliferasyonu **baskıladı** (F1P/ATP/PERK); 4-PBA geri çevirdi. |
| **41783576** (2026, Drug Des Devel Ther) | Sıçan olanzapin NAFLD | GLUT5/AMPK/mTOR bağırsak-karaciğer hasarı; dapagliflozin geri çevirdi. |
| **41276507** (2025, Nat Commun) | Fare/insan Th17 | Fruktoz **pTh17**'yi artırdı (ROS→EGFR→STAT3); homeostatik Th17 etkilenmedi; NAC kolit/EAE'yi hafifletti. |

Sonuç: farklı kaynak **31 → 34**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `SLC2A5+fructose+knockout+metabolic`, `GLUT5+inhibitor+not+body weight`, `GLUT5+intestine+fructose+human`.
- **42675041** fruktozun tümörde hayatta kalma yerine baskılama yaptığını gösterdi → karşı-yön.
- **41276507** yalnızca patojenik Th17'nin etkilendiğini, homeostatik olanın etkilenmediğini kaydetti → seçicilik.
- 42360090, 42519336, 41224716, 41408829, 41205649, 41843684, 40089786, 42178306 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Tümör karşı-yönü:** 42675041 yüksek GLUT5/düşük katabolik enzim imzasının fruktozu toksik kıldığını gösterdi → `mek:fruktoz` köprüsü; 4-PBA deneyseldir.
- **Bağırsak-karaciğer:** 41783576 GLUT5/AMPK/mTOR eksenini ilaç kaynaklı NAFLD'ye bağladı → `mek:fruktoz`, `mek:AMPK` köprüleri.
- **Seçici iltihap:** 41276507 fruktozun yalnızca patojenik Th17'yi artırdığını gösterdi → `mek:inflamasyon` köprüsü; NAC deneyseldir.
- **Beşli açık:** tümör/karaciğer/iltihap kompartmanları; insan + hipotalamus + GLUT5 + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (fruktoz tümör baskılayıcı; homeostatik Th17 etkisiz) |
| Ö3 — beşli açık | **Tuttu** (merkezi/iştah ölçümü yok) |
| Ö4 — bağırsak/karaciğer/tümör | **Tuttu** (üçü de bu kompartmanlarda) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan tümör/organoid ve sıçan/fare modelleri; §A.4 korundu. 4-PBA, dapagliflozin ve NAC deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v255

| Ölçü | VA318 | VA319 |
|---|---|---|
| Kenar | 2014 | **2024** (+10) |
| Düğüm | 936 | **939** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 167851.8 > iştah 100504.9 > hipotalamus 78133.7 > leptin 44890.6 > inflamasyon 36175.4 > POMC-AgRP 28520.6.

## 8. AIKit iç-işleyiş bulgusu

152 uygulamanın ardından rule 7, GLUT5'i tek bir 'fruktoz taşıyıcısı' anlatısından çıkarıyor: yüksek GLUT5/düşük katabolizma fruktozu tümörde toksik kılıyor, aynı taşıyıcı ilaç kaynaklı karaciğer hasarını taşıyor ve fruktoz yalnızca patojenik iltihap hücrelerini etkiliyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA319 zinciri

VA44–VA318 → **VA319: GLUT5 31→34 kaynağa çıkarıldı (tümör karşı-yönü, GLUT5/AMPK hasarı, seçici Th17; fruktoz/AMPK/iltihap köprüleri); 2024 kenar/939 düğüm; matris v255**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va319_glut5_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
