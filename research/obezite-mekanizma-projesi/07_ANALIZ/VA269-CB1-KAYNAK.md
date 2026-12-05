# VA269 — CB1 kaynakça çeşitlendi (6. tur); matris v205

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; kronik ters yön, doğum öncesi programlama ve nöron/adiposit ayrımı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA268-kanonik-v193.csv dosyasından sıfırdan hesaplandı. 23 kaynaklı mek grubunda **CB1** (33 kenar) vardı; hedef CB1 seçildi (son doğrudan hedef VA263). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va269.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42113966** (2026, J Physiol) | Sıçan DIO, kronik kannabinoid | THC ve ekstraktlar vücut ağırlığı/yağını **azalttı**; ekstrakt glukozu normale getirdi, THC tek başına getirmedi. |
| **30776574** (2019, Psychoneuroendocrinology) | Sıçan, anne HFD | Doğumda hipotalamik STAT3 azaldı; hipoleptinemi yalnızca erkeklerde, pSTAT3 azalması yalnızca dişilerde; Cnr1 promoter metilasyonu cinsiyete özel. |
| **39788291** (2025, Mol Metab) | Fare, CB1 geri-ifadesi | CB1'i CaMKII+ nöronlarda geri ifade etmek yeme/duygusallığı ve DIO kilo artışını geri getirdi; **adiposit CB1 aynısını yapmadı**. |

Sonuç: farklı kaynak **23 → 26**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `chronic THC+DIO+body weight`, `maternal HFD+CB1+sex-specific`, `CaMKII+CB1+impulsivity+food`, `central CB1+rimonabant+required`.
- `maternal HFD+CB1` havuzunda **30776574** çıktı: etki cinsiyete özel → `PARTIAL_MEASUREMENT` + `TEMPORAL_CONTEXT`.
- `central CB1+rimonabant` havuzunda 21799481 görüldü; aynı 'merkezi CB1 gerekli' kategorisi, tekrar üretilmedi.
- 38968406, 41186286 ve 42004545 zaten grafikte; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Ters yön:** 42113966 kronik kannabinoid maruziyetinin obeziteyi iyileştirdiğini gösterdi; akut iştah artışı ile kronik metabolik iyileşme aynı reseptörde zıt okunuyor (`PARTIAL_MEASUREMENT`).
- **Leptin/hipotalamus köprüleri:** 30776574 doğumda leptin-STAT3 ve Cnr1'i ölçtü → iki düğüme de `EVIDENCE_LINK`; obezite öncesi dönem `TEMPORAL_CONTEXT`.
- **Kompartman:** 39788291 nöronal CB1'in adiposit CB1'den farklı olduğunu gösterdi → iştah köprüsü; 'CB1 her yerde aynı etkiyi yapar' varsayımı kırıldı.
- **Beşli açık:** üçü de hayvan; insan + hipotalamus + CB1 + fruktoz + iştah/leptin birlikte ölçülmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (42113966 kronik iyileşme; 30776574 cinsiyet ayrımı; 39788291 kompartman) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — periferik/insan adaylar | **Tuttu** (hepsi hayvan; merkezi kompartman ölçümleri korundu) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 6 adayın 6'sı EPMC'de doğrulandı; 3'ü zaten grafikte |

## 6. Dürüst kısıt

Hayvan modelleri; kronik kannabinoid dozları kaynakta uygulandı, öneri değil (§A.4). Ledger'a yazılmadı.

## 7. Graf ve matris v205

| Ölçü | VA268 | VA269 |
|---|---|---|
| Kenar | 1490 | **1500** (+10) |
| Düğüm | 786 | **789** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 133040.0 > iştah 66837.8 > hipotalamus 56281.4 > leptin 36773.5 > POMC-AgRP 24403.0 > inflamasyon 21437.4.

## 8. AIKit iç-işleyiş bulgusu

102 uygulamanın ardından rule 7, CB1 için üç ekseni birden ayırıyor: maruziyet süresi (akut iştah/kronik iyileşme), gelişimsel zaman (doğum öncesi programlama) ve hücre kompartmanı (nöron vs adiposit). Tek bir 'CB1 obeziteyi artırır' cümlesi bu üç eksende dağılıyor.

## 9. VA44 → VA269 zinciri

VA44–VA268 → **VA269: CB1 23→26 kaynağa çıkarıldı (kronik kannabinoid ters yön, anne HFD cinsiyet özgül programlama, nöronal/adiposit ayrımı); 1500 kenar/789 düğüm; matris v205**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va269_cb1_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
