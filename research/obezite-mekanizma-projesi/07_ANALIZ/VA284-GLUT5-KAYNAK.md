# VA284 — GLUT5 kaynakça çeşitlendi (6. tur); matris v220

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; GLUT5-KHK ekseni, Txnip bağımlılığı ve KO null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA283-kanonik-v208.csv dosyasından sıfırdan hesaplandı. 25-kaynak katmanında **GLUT5** (36 kenar) vardı; hedef GLUT5 seçildi (son doğrudan hedef VA266). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va284.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41619507** (2026, BBRC) | Sıçan IEC-18 + insan MDA-MB-231, in-vivo | Orta zincirli yağ asitleri fruktoz alımını artırdı, **GLUT5–KHK eksenini** aktive etti; tricapylin açlık sonrası enerji geri kazanımını iyileştirdi. |
| **32927265** (2020, iScience) | Fare, enerji-zengin diyet | ERD fruktoz emilimini ve Glut5 ifadesini artırdı; **bu Txnip'e bağlı**; Txnip yoksa diyet etkisi yok. |
| **19091748** (2009, JBC) | Fare Glut5 KO | Emilim ~%75, serum fruktozu ~%90 azaldı; yüksek fruktoz **hipertansiyon oluşturmadı**; glukoz diyetinde defekt yok. |

Sonuç: farklı kaynak **25 → 28**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `GLUT5+fructose 2024-2026`, `SLC2A5+KO+fructose`, `GLUT5+HFD/obesity`, `GLUT5+not+fructose absorption`.
- **32927265** ERD etkisinin Txnip olmadan gerçekleşmediğini gösterdi → `MEASUREMENT_ABSENT`.
- **19091748** Glut5 KO'da fruktoz kaynaklı hipertansiyonun oluşmadığını kaydetti → `MEASUREMENT_ABSENT`; glukoz diyeti kontrolü ayrıca bağımlılığı gösterdi.
- 41224716, 39059468, 39953803, 41408829, 41555787, 42519336, 41843684, 41205649, 40500435, 37674366 zaten grafikte; derlemeler/baskı öncesi elendi.

## 4. Kopru ve sınırlar

- **GLUT5–KHK ekseni:** 41619507 fruktoz taşıma ile katabolizmayı aynı eksende ölçtü → `mek:KHK` ve `mek:fruktoz` köprüleri; hücre hatları, `PARTIAL_MEASUREMENT`.
- **Txnip bağımlılığı:** 32927265 diyetin etkisini Txnip/Rab11a aracılı apical lokalizasyona bağladı → 'GLUT5 her zaman artar' anlatısı koşullandı.
- **KO null'u:** 19091748 taşıyıcının fruktoz emilimi ve hipertansiyon için zorunluluğunu gösterdi → `mek:fruktoz` köprüsü; glukoz diyetinde emilim normal.
- **Beşli açık:** bağırsak/hücre kompartmanı; insan + hipotalamus + GLUT5 + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (Txnip yoksa etki yok; KO'da hipertansiyon yok) |
| Ö3 — beşli açık | **Tuttu** (bağırsak/hücre, merkezi ölçüm yok) |
| Ö4 — bağırsak/karaciğer/kas | **Kısmen tuttu** (bağırsak/hücre ağırlıklı; karaciğer/kas bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 10'u zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Hücre hatları ve fare KO/modelleri; §A.4 korundu. Tricapylin ve diyet manipülasyonları kaynaklarda deneysel koşullardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v220

| Ölçü | VA283 | VA284 |
|---|---|---|
| Kenar | 1635 | **1645** (+10) |
| Düğüm | 831 | **834** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 144665.9 > iştah 74719.8 > hipotalamus 60983.8 > leptin 39261.9 > POMC-AgRP 25793.4 > inflamasyon 25710.3.

## 8. AIKit iç-işleyiş bulgusu

117 uygulamanın ardından rule 7, GLUT5'i tek bir 'fruktoz taşıyıcısı' anlatısından çıkarıyor: MCFA'lar KHK ile aynı eksende çalışıyor, diyet etkisi Txnip'e bağlı ve taşıyıcı KO'su fruktoz hipertansiyonunu tamamen önlüyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA284 zinciri

VA44–VA283 → **VA284: GLUT5 25→28 kaynağa çıkarıldı (MCFA→GLUT5–KHK, Txnip bağımlılığı, KO null'u; KHK/fruktoz köprüleri); 1645 kenar/834 düğüm; matris v220**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va284_glut5_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
