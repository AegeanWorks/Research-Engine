# VA321 — hipotalamik_gliosis kaynakça çeşitlendi (10. tur); matris v257

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; cinsiyet/gecicilik null'u, proteomik karşı-yön ve mikroglia Rank mekanizması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA320-kanonik-v245.csv dosyasından sıfırdan hesaplandı. 31-kaynak katmanında **hipotalamik_gliosis** (56 kenar) vardı; hedef hipotalamik_gliosis seçildi (son doğrudan hedef VA302'de 28→31 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va321.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **40418155** (2025, Am J Physiol Endocrinol Metab) | Sıçan VMH leptin reseptörü | Erkeklerde 3 gün HFD alımı arttı, dişilerde yok; Lep-Sap ilk hyperfajiyi önledi **ama** sonraki alım/adipozite/glukoz değişmedi. |
| **43026953** (2026, Biology) | Cafeteria diyet sıçan proteomik | Düşük kilo alan Q1, kontrolen yüksek kilo alan Q4'ten **daha uzak**; 17 proteinden 16'sı Q1'de farklı. |
| **41818388** (2026, Science) | Fare mikroglia Rank + insan RANK | Rank kaybı hipogonadizm, median eminens mikroglia/GnRH bozukluğu; insan RANK varyantları HH hastalarında. |

Sonuç: farklı kaynak **31 → 34**; 12 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ayrı sorgu: `hypothalamic+gliosis+astrocyte+obesity`, `hypothalamic+microglia+inflammation+not+weight loss`, `arcuate nucleus+gliosis+fructose+mice`.
- **40418155** etkinin yalnızca ilk 3 gün ve erkeklerde olduğunu, sonrasında metabolik değişim olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **43026953** düşük kilo alan hayvanların daha büyük hipotalamik proteomik sapma gösterdiğini verdi → karşı-yön.
- **41818388** Rank kaybının GnRH yanıtını bozduğunu gösterdi → mekanistik karşı-yön.
- 40240914, 42997298, 42722379, 41065953, 41748769, 42392258, 42942979, 43024513, 42936480 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Cinsiyet/gecicilik:** 40418155 VMH leptin reseptörlerinin yalnızca başlangıç hyperfajisinde rol oynadığını gösterdi → `MEASUREMENT_ABSENT` + `mek:leptin`, `mek:istah_davranis` köprüleri.
- **Proteomik karşı-yön:** 43026953 aynı diyette düşük kilo alanın kontrolen daha uzaklaştığını gösterdi → `mek:hipotalamus` köprüsü; nedensellik kurulmadı.
- **Mikroglia Rank:** 41818388 mikroglianın median eminens GnRH terminallerini düzenlediğini ve insan RANK varyantlarını gösterdi → `mek:mikroglia`, `mek:hipotalamus` köprüleri; üreme ekseni, iştah değil.
- **Beşli açık:** sıçan VMH/proteomik ve insan üreme genetiği; hipotalamik gliosis + fruktoz + iştah/leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (3 günlük/erkek etki, sonrası null; düşük kilo alan daha uzak; Rank kaybı bozucu) |
| Ö3 — beşli açık | **Tuttu** (fruktoz aynı protokolde yok) |
| Ö4 — hayvan hipotalamusu | **Kısmen tuttu** (sıçan VMH/hipotalamus; insan genetiği üreme ekseninde) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 9'u zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Sıçan/fare mekanistik modelleri ve insan genetik ilişkisi; §A.4 korundu. Lep-Sap ile VMH hücre silinmesi ve Rank deletionsi deneysel uygulamalardır, öneri değil; proteomik gözlemsel, nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v257

| Ölçü | VA320 | VA321 |
|---|---|---|
| Kenar | 2034 | **2046** (+12) |
| Düğüm | 942 | **945** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 168820.1 > iştah 103250.0 > hipotalamus 79864.9 > leptin 45480.6 > inflamasyon 36218.9 > CBF 28687.0.

## 8. AIKit iç-işleyiş bulgusu

154 uygulamanın ardından rule 7, hipotalamik_gliosis'u tek bir 'obezitede artan hipotalamik iltihap' anlatısından çıkarıyor: VMH leptin yanıtı yalnızca ilk günleri kontrol ediyor, düşük kilo alan hayvan proteomu daha çok değiştiriyor ve mikroglia Rank sinyali iştah değil üreme eksenindeki GnRH terminallerini düzenliyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA321 zinciri

VA44–VA320 → **VA321: hipotalamik_gliosis 31→34 kaynağa çıkarıldı (cinsiyet/gecilik null'u, proteomik karşı-yön, mikroglia Rank; leptin/iştah/hipotalamus/mikroglia köprüleri); 2046 kenar/945 düğüm; matris v257**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va321_gliosis_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
