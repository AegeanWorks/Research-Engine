# VA335 — CVO kaynakça çeşitlendi (24. tur); matris v271

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; SFO ARRB2 kaybı, tuz tadı AT1R bağımlılığı ve aversion/anoreksi ayrımı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA334-kanonik-v259.csv dosyasından sıfırdan hesaplandı. 34-kaynak katmanında **CVO** (52 kenar) vardı; hedef CVO seçildi (alfabetik ilk; son doğrudan hedef VA317'de 31→34 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va335.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **38629290** (2024, Hypertension) | SFO'ya özgül Arrb2 silinmesi | ANG pressör yanıtı arttı, tuz tercihi oluştu → ARRB2 koruyucu. |
| **42220234** (2026, Hypertension) | Arrb2 KO fare + losartan | Na⁺/sükroz yalama arttı, aversif reaksiyon azaldı; losartan etkiyi **geri aldı**. |
| **42838450** (2026, Mol Metab) | Fare PBN CGRP, liraglutid | CGRP aktivasyonu **aversiyon** için gerekli, **anoreksi/kilo kaybı için değil**; GIPRA/ondansetron aversion'ı azalttı. |

Sonuç: farklı kaynak **34 → 37**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Altı ayrı sorgu: `area postrema+glucagon+food intake+mice`, `median eminence+barrier+not+review`, `CVO+leptin+transport+rats`, area postrema lezyon/GLP-1R KO, SFO anjiyotensin.
- **42838450** aversion ile anoreksinin ayrı devreler olduğunu gösterdi → `MEASUREMENT_ABSENT`.
- **38629290** ARRB2 kaybının tuz tercihini ve pressör yanıtı artırdığını verdi → karşı-yön.
- **42220234** losartanın etkiyi geri aldığını kaydetti → karşı manipülasyon.
- 41638399, 42742987, 42155998, 42498824, 40904345, 40864749, 42196588 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **SFO ARRB2:** 38629290 CVO'nun bariyer penceresinde GPCR düzenlemesini tuz/pressör yanıta bağladı → `mek:BBB` köprüsü.
- **Tuz tadı:** 42220234 ARRB2'nin AT1R bağımlı sodium hedoniklerini düzenlediğini gösterdi → karşı manipülasyon.
- **Aversion/anoreksi:** 42838450 aynı ilacın yan etkisini ve faydasını ayıran devreleri gösterdi → `mek:istah_davranis` köprüsü.
- **Beşli açık:** fare SFO/tuz ve PBN modelleri; fruktoz + leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (aversiyon yok/anoreksi var ayrımı; KO ve losartan karşı-yönleri) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — AP/NTS/ME | **Kısmen tuttu** (SFO ve PBN/CGRP; AP/NTS dolaylı) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare SFO/tuz ve parabrakial modeller; §A.4 korundu. AAV-Cre, losartan, liraglutid ve GIPRA deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v271

| Ölçü | VA334 | VA335 |
|---|---|---|
| Kenar | 2204 | **2215** (+11) |
| Düğüm | 984 | **987** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 180491.4 > iştah 114940.9 > hipotalamus 87471.4 > leptin 48090.2 > inflamasyon 39725.8 > POMC-AgRP 30365.4.

## 8. AIKit iç-işleyiş bulgusu

168 uygulamanın ardından rule 7, CVO'yu tek bir 'kan–beyin penceresi' anlatısından çıkarıyor: SFO'da ARRB2 kaybı tuz ve basınç yanıtını artırıyor, aynı dosyada ilaç yan etkisi (aversiyon) ile metabolik fayda (anoreksi) ayrılıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA335 zinciri

VA44–VA334 → **VA335: CVO 34→37 kaynağa çıkarıldı (SFO ARRB2, tuz tadı AT1R, aversion/anoreksi ayrımı; BBB/iştah köprüleri); 2215 kenar/987 düğüm; matris v271**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va335_cvo_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
