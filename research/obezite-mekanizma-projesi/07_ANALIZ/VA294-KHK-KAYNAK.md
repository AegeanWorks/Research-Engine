# VA294 — KHK kaynakça çeşitlendi (4. tur); matris v230

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; böbrek KHK koruması, asetilasyon mekanizması ve KO null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA293-kanonik-v218.csv dosyasından sıfırdan hesaplandı. 27-kaynak katmanında **KHK** (39 kenar) vardı; hedef KHK seçildi (son doğrudan hedef VA254). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va294.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41792046** (2026, Acta Physiol) | Fare, böbrek tübül KHK-A/C silinmesi | Fruktoz metabolizmasını tamamen bloke edip metabolik sendromu **önledi**; glukoz/insulin, steatoz ve adipose remodeling düzeldi; etki **ürik asit** azalmasına bağlı. |
| **36822479** (2023, J Hepatol) | Fare, KHK-C overexpression | Global asetilasyon artıp SIRT2 azaldı, CPT1a düşüp yağ oksidasyonu azaldı ve lipogenez/TG arttı. |
| **31996963** (2020, Calcified Tissue Int) | KHK-KO fare, %20 fruktoz | 40 kat plazma fruktozuna karşın **obezite/insulin değişimi yok**; trabeküler kemik yoğunluğu arttı. |

Sonuç: farklı kaynak **27 → 30**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `ketohexokinase+fructose 2024-2026`, `KHK inhibitor+metabolic`, `KHK+knockout+not`, `KHK+lipogenesis+liver`.
- **31996963** KHK KO'da yüksek fruktoza rağmen obezite/insulin değişimi olmadığını bildirdi → `MEASUREMENT_ABSENT`.
- **41792046** böbrek KHK silinmesinin koruyucu olduğunu, etkinin ürik asit üretimi azalmasına bağlı olduğunu gösterdi.
- 43094694, 42910225, 42844400, 42336330, 39418102, 41555787, 41619507, 41214144, 41019116 zaten grafikte; viewpoint/baskı öncesi kayıtlar elendi.

## 4. Kopru ve sınırlar

- **Böbrek katmanı:** 41792046 KHK'nın yalnızca karaciğer/bağırsakta değil **böbrekte** de fruktoz metabolizması için kritik olduğunu gösterdi → `mek:fruktoz` ve `mek:ürik_asit` köprüleri; koruma ürik asit azalmasıyla ilişkili.
- **Asetilasyon:** 36822479 KHK-C'nin lipogenezi DNL artırarak değil, CPT1a asetilasyonuyla yağ oksidasyonunu baskılayarak güçlendirdiğini gösterdi → `mek:DNL` köprüsü.
- **KO null'u:** 31996963 KHK olmadan fruktozun kemik üzerinde KHK-bağımsız etkileri olduğunu, obezite oluşmadığını kaydetti → 'KHK her fruktoz etkisinden sorumlu' anlatısı kırıldı.
- **Beşli açık:** fare böbrek/karaciğer/kemik; insan + hipotalamus + KHK + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (KO'da obezite yok; KHK-bağımsız kemik etkisi) |
| Ö3 — beşli açık | **Tuttu** (fruktoz var ama merkezi/iştah ölçümü yok) |
| Ö4 — karaciğer/bağırsak/tümör | **Kısmen tuttu** (böbrek/kemik ölçüldü; tümör bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 10 adayın 10'u EPMC'de doğrulandı; 9'u zaten grafikte, viewpoint kayıtlar elendi |

## 6. Dürüst kısıt

Fare modelleri; §A.4 korundu. Pax8-rtTA/LC1 manipülasyonu ve fruktoz yüklemeleri kaynaklarda deneysel koşullardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v230

| Ölçü | VA293 | VA294 |
|---|---|---|
| Kenar | 1742 | **1752** (+10) |
| Düğüm | 861 | **864** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 148472.7 > iştah 82518.6 > hipotalamus 67179.2 > leptin 42409.3 > inflamasyon 29372.7 > POMC-AgRP 26657.5.

## 8. AIKit iç-işleyiş bulgusu

127 uygulamanın ardından rule 7, KHK'i tek bir 'fruktozun ilk enzimi' anlatısından çıkarıyor: böbrek KHK'si ürik asit üzerinden sistemik etki taşıyor, KHK-C yag oksidasyonunu asetilasyonla baskılıyor ve KO'da fruktozun KHK'den bağımsız kemik etkileri kalıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA294 zinciri

VA44–VA293 → **VA294: KHK 27→30 kaynağa çıkarıldı (böbrek KHK→ürik asit, KHK-C→CPT1a asetilasyonu, KO'da obezite null'u; fruktoz/ürik asit/DNL köprüleri); 1752 kenar/864 düğüm; matris v230**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va294_khk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
