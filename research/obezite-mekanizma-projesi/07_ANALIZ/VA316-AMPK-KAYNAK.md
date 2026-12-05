# VA316 — AMPK kaynakça çeşitlendi (9. tur); matris v252

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; AdipoR1 antagonizması, cinsiyete özgü koruma ve nöron/astrosit AMPK'sı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA315-kanonik-v240.csv dosyasından sıfırdan hesaplandı. 31-kaynak katmanında **AMPK** (46 kenar) vardı; hedef AMPK seçildi (son doğrudan hedef VA287'de 30→31 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va316.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41922933** (2026, J Cachexia Sarcopenia Muscle) | Sıçan/fare HFD + yüksek fruktoz | Kallistatin AdipoR1–AMPK'yı antagonize edip miyosteatoz/yorgunluk yarattı; KAL knockout kas lipitini **azalttı**. |
| **42954343** (2026, Toxicol Sci) | Fare hepatosit LKB1 KO | LKB1 (AMPK üst kinaz) kaybı APAP karaciğer hasarına **karşı korudu**; erkeklerde CYP2E1, dişilerde PPP/G6PD ile **cinsiyete özgü**. |
| **42730893** (2026, Metab Brain Dis) | Fare D-gal yaşlanma, Aldometanib | AMPK/ACC aktive, mTOR baskılandı, hipokampus/korteks nöron ve astrositlerinde otofaji arttı; biliş iyileşti. |

Sonuç: farklı kaynak **31 → 34**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `AMPK+fructose+liver+knockout`, `AMPK activation+not+weight loss+mice`, `AMPK+adipose+insulin resistance+human`.
- **42954343** LKB1 kaybının hasara karşı koruduğunu ve etkinin cinsiyete göre değiştiğini gösterdi → karşı-yön.
- **41922933** KAL eksikliğinin kas lipitini azalttığını kaydetti → koruyucu yön.
- 43103266, 42934234, 42883860, 43024104, 42797459 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **AdipoR1 antagonizması:** 41922933 yüksek fruktoz modelinde AMPK sinyalinin kallistatin tarafından baskılandığını gösterdi → `mek:fruktoz` köprüsü; KAL KO deneyseldir.
- **Cinsiyete özgü koruma:** 42954343 AMPK üst kinazı LKB1'in kaybının zararlı değil koruyucu olduğunu, mekanizmanın cinsiyete göre değiştiğini kaydetti → karşı-yön kaydı.
- **Nöron/astrosit AMPK'sı:** 42730893 AMPK aktivasyonunu hipokampus/korteks hücrelerinde otofaji ve bilişle ilişkilendirdi → `mek:hipokampus`, `mek:astrosit` köprüleri.
- **Beşli açık:** fare/sıçan kas/karaciğer/beyin; insan + hipotalamus + AMPK + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (LKB1 kaybı koruyucu; cinsiyete özgü mekanizma) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus/iştah ölçümü yok) |
| Ö4 — karaciğer/kas/adipoz/hayvan | **Tuttu** (kas/karaciğer/beyin) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 5'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Sıçan/fare modelleri; §A.4 korundu. Kallistatin manipülasyonu, APAP doz aşımı ve Aldometanib deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v252

| Ölçü | VA315 | VA316 |
|---|---|---|
| Kenar | 1983 | **1992** (+9) |
| Düğüm | 927 | **930** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 164402.2 > iştah 98995.5 > hipotalamus 77253.4 > leptin 44842.9 > inflamasyon 34385.2 > POMC-AgRP 28312.7.

## 8. AIKit iç-işleyiş bulgusu

149 uygulamanın ardından rule 7, AMPK'i tek bir 'enerji sensörü/iştah baskılayıcı' anlatısından çıkarıyor: kallistatin fruktoz kaynaklı kas hastalığında AMPK'yı baskılıyor, üst kinaz kaybı hasara karşı cinsiyete özgü koruyor ve AMPK aktivasyonu hipokampal hücrelerde otofajiyi düzenliyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA316 zinciri

VA44–VA315 → **VA316: AMPK 31→34 kaynağa çıkarıldı (AdipoR1 antagonizması, LKB1 cinsiyete özgü koruması, nöron/astrosit otofajisi; fruktoz/hipokampus/astrosit köprüleri); 1992 kenar/930 düğüm; matris v252**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va316_ampk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
