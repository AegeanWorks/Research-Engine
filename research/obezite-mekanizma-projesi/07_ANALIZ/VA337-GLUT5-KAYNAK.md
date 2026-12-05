# VA337 — GLUT5 kaynakça çeşitlendi (26. tur); matris v273

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; tümörde GLUT5 baskılanması, bağırsak taşıyıcı kaybı ve geri çevrilen fibroz ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA336-kanonik-v261.csv dosyasından sıfırdan hesaplandı. 34-kaynak katmanında **GLUT5** (56 kenar) vardı; hedef GLUT5 seçildi (alfabetik ilk; son doğrudan hedef VA319'de 31→34 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va337.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **43085589** (2026, BBA Mol Cell Res) | RCC hücre + fare xenograft, SLC2A5 KO | GLUT5/fruktoz ROS/PTEN/PI3K/AKT ile tümör büyümesi; KO ve 2,5-AM inhibitörü tümörü **azalttı**. |
| **39106294** (2024, Endocrinology) | Bağırsak NCOR1/SMRT KO | GLUT5/SGLT1/GLUT2 azaldı, kilo kaybı/hipoglisemi **AMA yeme değişmedi**. |
| **42787161** (2026, Drug Des Dev Ther) | Olanzapin + dapagliflozin sıçan | GLUT5/AMPK/mTOR bağırsak-tesis fibrozu; dapagliflozin GLUT5'i azaltıp **geri çevirdi**. |

Sonuç: farklı kaynak **34 → 37**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Altı ayrı sorgu: `SLC2A5+KO+fructose+intestine+mice`, `GLUT5+inhibitor+not+body weight`, `GLUT5+cancer+fructose+human+cells`, SLC2A5 KO absorpsiyon, GLUT5 adipoz/testis aramaları.
- **43085589** GLUT5 inhibisyonunun tümörü azalttığını gösterdi → karşı-yön.
- **39106294** yeme değişmeden kilo kaybı olduğunu kaydetti → `MEASUREMENT_ABSENT`.
- **42787161** dapagliflozinin fibrozu geri çevirdiğini verdi → karşı manipülasyon.
- 41224716, 41408829, 42675041, 40089786, 40500435, 41783576, 42360090, 41619507 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Tümör:** 43085589 GLUT5'in fruktoz kaynaklı RCC büyümesini sürdürdüğünü gösterdi → `mek:fruktoz` köprüsü; KO/inhibitör deneyseldir.
- **Bağırsak:** 39106294 taşıyıcı kaybının yeme değişmeden kilo kaybına yol açtığını gösterdi → `MEASUREMENT_ABSENT` + fruktoz köprüsü.
- **Gut-testis:** 42787161 GLUT5/AMPK/mTOR eksenini ilaç kaynaklı fibroza bağladı → `mek:AMPK`, `mek:fruktoz` köprüleri.
- **Beşli açık:** RCC/bağırsak/tesis modelleri; hipotalamus + GLUT5 + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (inhibitör/KO karşı-yönü; yeme null'u; geri çevirme) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — bağırsak/karaciğer/tümör | **Tuttu** (tümör, bağırsak, bağırsak-tesis) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan RCC hücreleri/fare xenograft ve kemirgen modelleri; §A.4 korundu. 2,5-AM, genetik KO ve dapagliflozin deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v273

| Ölçü | VA336 | VA337 |
|---|---|---|
| Kenar | 2226 | **2240** (+14) |
| Düğüm | 990 | **993** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 185392.3 > iştah 115710.7 > hipotalamus 87525.5 > leptin 48188.7 > inflamasyon 39967.3 > POMC-AgRP 30519.3.

## 8. AIKit iç-işleyiş bulgusu

170 uygulamanın ardından rule 7, GLUT5'i tek bir 'fruktoz taşıyıcısı' anlatısından çıkarıyor: tümörde baskılanması büyümeyi azaltıyor, bağırsakta kaybı yeme değişmeden kilo kaybı veriyor ve ilaç kaynaklı fibrozda AMPK üzerinden geri çevriliyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA337 zinciri

VA44–VA336 → **VA337: GLUT5 34→37 kaynağa çıkarıldı (RCC karşı-yönü, bağırsak yeme null'u, AMPK fibroz geri çevirme; fruktoz/AMPK köprüleri); 2240 kenar/993 düğüm; matris v273**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va337_glut5_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
