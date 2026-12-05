# VA307 — FGF21 kaynakça çeşitlendi (8. tur); matris v243

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; insan biyobelirteç, leptin sinerjisi ve AMPK-FGF21 ekseni ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA306-kanonik-v231.csv dosyasından sıfırdan hesaplandı. 29-kaynak katmanında **FGF21** (43 kenar) vardı; hedef FGF21 seçildi (son doğrudan hedef VA277'de 26→29 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va307.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42923530** (2026, Am J Transl Res) | n=120 NAFLD | Serum FGF21 şiddetli steatozun **en doğru öngörücüsü**; PNPLA3/TM6SF2/GCKR ile birlikte, iltihap/karaciğer hasarı ilişkili. |
| **42462724** (2026, Cell Metab) | Fare + insan hepatosit/organoid | FGF21+leptIN sinerjisi adiponektin→STAT1→leptIN reseptörü ile **kilo/insulin/glukoz/lipit/MASLD'yi düzeltti**, **gıda alımını etkilemedi**. |
| **43024104** (2026, Inflammation) | HFFrD MASH fare, Tubastatin A | HDAC6 baskısı FGF21'i geri getirdi, AMPK/NF-κB/Nrf2 düzenledi, steatoz/iltihap/fibrozu azalttı. |

Sonuç: farklı kaynak **29 → 32**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `FGF21+fructose+liver`, `FGF21 resistance+obesity+not`, `FGF21 analog+clinical trial+weight`.
- **42462724** çift agonistin metabolik faydasına karşın gida alımını değiştirmediğini bildirdi → `MEASUREMENT_ABSENT`.
- **42903659** FGF21 etkisinin cinsiyet/diyete bağlı olduğunu gösterdi (zaten grafikte); **43024104** FGF21 restorasyonunu AMPK ile ilişkilendirdi.
- 42883860, 42570698, 42588053, 42564630, 42957849 zaten grafikte; çok sayıda derleme birincil olmadığı için elendi.

## 4. Kopru ve sınırlar

- **Biyobelirteç:** 42923530 serum FGF21'i steatoz şiddetinin en iyi öngördürücüsü olarak kaydetti → `mek:inflamasyon` köprüsü; retrospektif, `PARTIAL_MEASUREMENT`.
- **Leptin sinerjisi:** 42462724 FGF21'in periferik leptIN direncini adiponektin/STAT1 ile geri çevirdiğini gösterdi → `mek:leptin`, `mek:STAT3` köprüleri; gida alımı null'u ayrı kenar tipi.
- **AMPK-FGF21:** 43024104 yüksek yağlı-yüksek fruktozlu MASH'ta HDAC6 baskısının FGF21/AMPK'yı düzenlediğini kaydetti → `mek:AMPK`, `mek:inflamasyon`, `mek:fruktoz` köprüleri.
- **Beşli açık:** insan biyobelirteç/hepatosit ve fare modelleri; hipotalamus + fruktoz + iştah/leptin aynı kayıtta yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (gida alımı değişmedi; cinsiyet/diyet bağımlılığı) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus/fruktoz/iştah birlikte yok) |
| Ö4 — karaciğer/adipoz/hayvan | **Tuttu** (karaciğer/adipoz ölçümleri) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 6'sı zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan retrospektif kohort/hepatosit ve fare modelleri; §A.4 korundu. Çift agonist ve Tubastatin A deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v243

| Ölçü | VA306 | VA307 |
|---|---|---|
| Kenar | 1887 | **1900** (+13) |
| Düğüm | 900 | **903** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 156916.4 > iştah 93543.7 > hipotalamus 73907.1 > leptin 44121.0 > inflamasyon 32674.2 > POMC-AgRP 27561.5.

## 8. AIKit iç-işleyiş bulgusu

140 uygulamanın ardından rule 7, FGF21'i tek bir 'karaciğer metabolik hormonu' anlatısından çıkarıyor: serum düzeyi steatoz şiddetini öngörüyor, leptIN ile sinerjisi gida alımı olmadan çalışıyor ve AMPK ile birlikte fruktoz kaynaklı MASH'ta yeniden düzenleniyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA307 zinciri

VA44–VA306 → **VA307: FGF21 29→32 kaynağa çıkarıldı (biyobelirteç, leptIN/STAT3 sinerjisi, AMPK-FGF21 fruktoz ekseni; 5 köprü); 1900 kenar/903 düğüm; matris v243**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va307_fgf21_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
