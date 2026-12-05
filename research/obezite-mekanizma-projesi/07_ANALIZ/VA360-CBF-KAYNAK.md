# VA360 — CBF kaynakça çeşitlendi (49. tur); matris v296

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; yağ yüklemesinde CBF düşüşü, RCT null'u ve cinsiyete özgü kapiller null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA359-kanonik-v284.csv dosyasından sıfırdan hesaplandı. 38-kaynak katmanında **CBF** (66 kenar) vardı; hedef CBF seçildi (alfabetik ilk; son doğrudan hedef VA342'de 35→38 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va360.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40388716** (2025, J Alzheimers Dis) | 29 yaşlı, ASL-MRI, 100 mL krema | Global CBF 1-3 sa **%7.1 azaldı**; hipokampus/arka singulat/temporalde de; APOE4 + yüksek BP sürükledi. |
| **41499921** (2026, Clin Nutr) | 30 kişi, BMI 28.3, 6 hafta AME RCT | Önceden tanımlı bölgelerde CBF **değişmedi**; sağ insulada bölgesel azalma; bilis iyileşti. |
| **42454744** (2026, J Cereb Blood Flow Metab) | Tie2hsEH fare, MCAO | sEH aşırı ifadesi kapiller akışı %44/39 **azalttı**, infarktı büyüttü; DM2 kadınlarda etkilemedi. |

Sonuç: farklı kaynak **38 → 41**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `cerebral blood flow+obesity+ASL+MRI+BMI`, `CBF+insulin resistance+human MRI`, `CBF+high fat diet+mice perfusion`; ayrıca K5 null/artış sorguları (`NOT changed`, `increased`, `no difference`).
- **40388716** yağ yüklemesinin CBF'yi azalttığını verdi → karşı-yön.
- **41499921** önceden tanımlı bölgelerde etki olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **42454744** DM2'nin kadınlarda kapiller akışı/infarktı etkilemediğini verdi → `MEASUREMENT_ABSENT`.
- 42642765, 42755846, 42554911, 42978998 zaten grafikte; derlemeler/özetler elendi.

## 4. Kopru ve sınırlar

- **Hipokampus:** 40388716 hipokampus ROI'sinde CBF düşüşü ölçtü → `mek:hipokampus` köprüsü.
- **RCT null:** 41499921 bölgesel insula dışında CBF değişmedi → `MEASUREMENT_ABSENT` + bölgesel `PARTIAL_MEASUREMENT`.
- **Kapiller akış:** 42454744 fare MCAO'da sEH/EET eksenini ölçtü → `ANIMAL_MECHANISM`; yöntem özgülüğü korundu.
- **Beşli açık:** insan ASL yağ yüklemesi/obezite RCT'si ve fare inme; hipotalamus + CBF + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (yağ yüklemesi CBF düşüşü; RCT null'u; cinsiyete özgü kapiller null) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus ölçümü yok) |
| Ö4 — insan kortikal/perfüzyon hayvan | **Tuttu** (insan ASL/RCT + fare MCAO) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu derleme/zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan ASL/RCT ve fare inme modeli; §A.4 korundu. Ağır krema yüklemesi, antosiyanin takviyesi ve sEH aşırı ifadesi deneysel/ölçümsel uygulamalardır, öneri değil; RCT'nin insula bulgusunun önemi belirsiz. Ledger'a yazılmadı.

## 7. Graf ve matris v296

| Ölçü | VA359 | VA360 |
|---|---|---|
| Kenar | 2501 | **2511** (+10) |
| Düğüm | 1059 | **1062** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 208816.6 > iştah 130467.3 > hipotalamus 102644.2 > leptin 51690.3 > inflamasyon 49252.4 > CBF 37391.7.

## 8. AIKit iç-işleyiş bulgusu

193 uygulamanın ardından rule 7, CBF'i tek bir 'obezitede azalan perfüzyon' anlatısından çıkarıyor: akut yağ yüklemesi CBF'yi düşürüyor, takviye RCT'sinde önceden tanımlı bölgeler değişmiyor ve fare kapiller akışı cinsiyet/diyabet durumuna göre farklı seyrediyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA360 zinciri

VA44–VA359 → **VA360: CBF 38→41 kaynağa çıkarıldı (yağ yüklemesi karşı-yönü, RCT null'u, cinsiyete özgü kapiller null; hipokampus köprüsü); 2511 kenar/1062 düğüm; matris v296**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va360_cbf_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
