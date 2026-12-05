# VA251 — CB1 kaynakça çeşitlendi (5. tur); matris v187

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; genetik null, bölgesel ters yön ve periferik ilaç sınırı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA250-kanonik-v175.csv dosyasından sıfırdan hesaplandı. 20 kaynaklı kalan mek grubunda **CB1** (27 kenar) vardı; hedef CB1 seçildi (son doğrudan hedef VA230). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va251.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **38968406** (2025, Cannabis Cannabinoid Res) | İnsan n=189 | CNR1 rs1049353 GA/AA taşıyıcılarında yüksek bilişsel kısıtlama skoru riski daha düşük (OR=0.11); **stres algısıyla anlamlı ilişki yok**; FAAH varyantı stresle ilişkili ama yeme ile değil. |
| **41186286** (2026, Nutritional neuroscience) | Sıçan, 8 hafta | Lezzetli diyet ve aerobik egzersiz hipotalamusta CB1/NAPE-PLD'yi **azalttı**, frontal kortekste **arttırdı**; lezzetli diyet plazma leptini yükseltti. |
| **39366030** (2024, Biomed Pharmacother) | Fare, obezite-NAFLD | Periferik-kısıtlı CB1 antagonistleri glukozu, lipitleri, steatozu, iltihabı ve fibrozu iyileştirdi; beyin maruziyetini sınırlayarak CNS yan etkilerden kaçındı. |

Sonuç: farklı kaynak **20 → 23**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `CNR1+no significant association`, `hypothalamus+decreased`, `peripherally restricted+brain`, `antagonist+food intake+not`.
- `CNR1+no significant association` havuzunda **38968406** çıktı: genetik varyant yeme kısıtlamasıyla ilişkili ama stresle değil → `MEASUREMENT_ABSENT`.
- `hypothalamus+decreased` havuzunda **41186286** çıktı; 38821184 (mediyobazal hipotalamik CB1/glia) başka bir komşu ancak bu tur seçilmedi.
- 40777046 ve 40141063 zaten grafikteydi; tekrar sayılmadı.

## 4. Belirsizlik kataloğu

- **Genetik null:** CNR1 rs1049353 stresle ilişkili değil, kısıtlı yeme ile ilişkili → insan davranış katmanında `EVIDENCE_LINK` + `MEASUREMENT_ABSENT` + iştah köprüsü. 'CB1 genetiği stresi belirler' cümlesi bu kohorta göre desteklenmiyor.
- **Bölgesel ters yön:** 41186286 hipotalamus ve frontal kortekte zıt değişim → `PARTIAL_MEASUREMENT`. 'CB1 azalır/artar' cümlesi bölge belirtmek zorunda.
- **Periferik sınır:** 39366030 ilaçlar BBB geçişini sınırlayarak çalışıyor; merkezi CB1 kanıtı değil (K12g), `PARTIAL_MEASUREMENT`.
- **Beşli açık:** insan genetik verisi var ama hipotalamus, fruktoz ve leptin ölçülmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (CNR1-stress null; hipotalamus/korteks ters yön) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — periferik adaylar | **Tuttu** (karaciğer/ilaç; merkeze aktarım yok) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 5 adayın 5'i EPMC'de doğrulandı; 2'si zaten grafikte |

## 6. Dürüst kısıt

İnsan kanıtı genetik/kesitsel; hayvan kanıtı hipotalamus ve karaciğer. §A.4 korundu; antagonistler kaynaklarda uygulandı, protokol önerisi değil. Ledger'a yazılmadı.

## 7. Graf ve matris v187

| Ölçü | VA250 | VA251 |
|---|---|---|
| Kenar | 1352 | **1360** (+8) |
| Düğüm | 732 | **735** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 119677.7 > iştah 57556.3 > hipotalamus 47739.7 > leptin 33290.8 > POMC-AgRP 21372.7 > inflamasyon 19949.6.

## 8. AIKit iç-işleyiş bulgusu

85 uygulamanın ardından rule 7, aynı reseptörün üç farklı kanıt düzeyini ayırıyor: insan genetik ilişkisi, hayvan bölgesel protein değişimi ve periferik farmakoloji. Hiçbiri tek başına 'CB1 obezitede şöyledir' cümlesini taşımıyor.

## 9. VA44 → VA251 zinciri

VA44–VA250 → **VA251: CB1 20→23 kaynağa çıkarıldı (CNR1 varyantı kısıtlı yeme ama stres değil, hipotalamus/korteks ters yönü, periferik antagonist sınırı); 1360 kenar/735 düğüm; matris v187**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va251_cb1_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
