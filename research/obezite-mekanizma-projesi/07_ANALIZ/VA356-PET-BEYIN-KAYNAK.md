# VA356 — PET_beyin_metabolizma kaynakça çeşitlendi (45. tur); matris v292

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; tau yayılımı, grup null'u ve yöntem sınırı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA355-kanonik-v280.csv dosyasından sıfırdan hesaplandı. 37-kaynak katmanında **PET_beyin_metabolizma** (61 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk; son doğrudan hedef VA338'de 34→37 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va356.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42667923** (2026, EBioMedicine) | ADNI/McGill, tau+FDG PET | Tau **yayılımı**, tau yükünden daha iyi FDG hipometabolizması öngördü. |
| **42757935** (2026, JAHA) | LVAD/kronik HF, FDG-PET | Biliş/biyomarker grup farkı **yok**; hipometabolizma düzeltilmemiş eşikte. |
| **42209120** (2026, J Nucl Med) | PHAROS ilk insan PET | Yüksek çözünürlüklü FDG/amiloid/DA görüntüleri; yöntem çalışması. |

Sonuç: farklı kaynak **37 → 40**; 7 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `FDG PET+brain metabolism+obesity+human`, `PET+brain glucose+not+Alzheimer+human`, `FDG PET+appetite+hypothalamus+human`.
- **42667923** yayılımın yükten üstün olduğunu verdi → karşı-yön.
- **42757935** grup farkı olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **42209120** yöntem performansı bildirdi → `PARTIAL_MEASUREMENT` (metodik kapsam).
- 43041367, 42945313, 42978998, 42395251, 42981159, 43019186, 41908279 zaten grafikte; meta-analiz elendi.

## 4. Kopru ve sınırlar

- **Tau:** 42667923 uzamsal yayılımı metabolik bozukluğun daha iyi öngörücüsü olarak verdi → karşı-yön kaydı.
- **Null:** 42757935 biliş ve hasar belirteçlerinde grup farkı bulmadı → `MEASUREMENT_ABSENT`.
- **Yöntem:** 42209120 görüntüleme sisteminin kapsamını gösterdi → metodik kanıt, metabolik bulgu değil.
- **Beşli açık:** insan FDG-PET; hipotalamus çözünürlüğü, fruktoz/iştah/leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (yayılım>yük; grup null'u; yöntem sınırı) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — kortikal/subkortikal | **Tuttu** (insan FDG-PET kohortları) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan FDG-PET kohortları; §A.4 korundu. Tau/amiloid/DA tracer'ları ve PET donanımı deneysel/ölçümsel uygulamalardır, öneri değil; 42209120 metabolik hastalık bulgusu taşımaz. Ledger'a yazılmadı.

## 7. Graf ve matris v292

| Ölçü | VA355 | VA356 |
|---|---|---|
| Kenar | 2461 | **2468** (+7) |
| Düğüm | 1047 | **1050** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 205094.7 > iştah 129191.1 > hipotalamus 98775.1 > leptin 50770.4 > inflamasyon 47324.7 > CBF 34441.8.

## 8. AIKit iç-işleyiş bulgusu

189 uygulamanın ardından rule 7, PET_beyin_metabolizma'yı tek bir 'beyin şekeri düşüşü' anlatısından çıkarıyor: tau yayılımı yükten daha belirleyici, LVAD/HF karşılaştırmasında grup farkı yok ve yeni tarayıcı yalnızca yöntemsel kapsam sunuyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA356 zinciri

VA44–VA355 → **VA356: PET_beyin_metabolizma 37→40 kaynağa çıkarıldı (tau yayılımı, grup null'u, yöntem sınırı); 2468 kenar/1050 düğüm; matris v292**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va356_pet_beyin_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
