# VA302 — Food-cue fMRI kaynakça çeşitlendi (9. tur); matris v238

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; motivasyon/değer ayrışması, dorsal/ventral striatum farkı ve NAcc değişkenliği ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA301-kanonik-v226.csv dosyasından sıfırdan hesaplandı. 28-kaynak katmanında **fMRI_food_cue** (39 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA285'te 26→29 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va302.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **43051149** (2026, Cell Metab) | n=160 şeker maruziyeti RCT | Şekerli içecek ipucuna yaklaşma hızı arttı, ventral striatum yanıtı değişti **ama** açık değerlendirme, kilo ve diyet aynı kaldı. |
| **42912392** (2026, JAMA Netw Open) | Çocuk kohort, UPF + fMRI | Yüksek işlenmiş gıda dorsal striatum yanıtını artırdı, **ventral striatumda anlamlı değil**; dorsal yanıt 1 yıllık BMI/yağ artışını öngördü. |
| **42477311** (2026, Transl Psychiatry) | BED/alt eşik/kontrol, NAcc fMRI | NAcc deneme-deneme değişkenliği BMI ve disinhibe yeme ile ilişkili; BED grubunda etki **sadece marjinal**. |

Sonuç: farklı kaynak **28 → 31**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `food cue fMRI+obesity+connectivity`, `food cue reactivity+fMRI+appetite`, `food cue fMRI+leptin/ghrelin`, `food cue fMRI+no significant`, `food cue fMRI+test-retest+reliability`.
- **43051149** değerlendirme/kilo/diyette değişim olmadığını bildirdi → `MEASUREMENT_ABSENT`.
- **42949946** dinamik-statik ipucu formatının ödül bölgelerinde anlamlı fark yaratmadığını kaydetti → null kayıt.
- **42477311** BED klinik etkisinin marjinal olduğunu gösterdi → `PARTIAL_MEASUREMENT`.
- 43030110, 42762879, 41495379, 42776350, 42834140 zaten grafikte; derlemeler elendi; 42938517 3-kaynak sınırı nedeniyle eklenmedi.

## 4. Kopru ve sınırlar

- **Motivasyon≠değer:** 43051149 tekrarlanan şeker maruziyetinin ipucu güdüsünü artırıp açık değeri değiştirmediğini gösterdi → `MEASUREMENT_ABSENT` + `mek:istah_davranis` köprüsü.
- **Dorsal/ventral ayrımı:** 42912392 yalnızca dorsal striatumun adiposit artışıyla ilişkili olduğunu kaydetti → `MEASUREMENT_ABSENT` (ventral null) + iştah köprüsü.
- **Değişkenlik:** 42477311 NAcc yanıt değişkenliğini BMI/disinhibe yeme ile ilişkilendirdi → `mek:istah_davranis` köprüsü; klinik BED etkisi zayıf.
- **Beşli açık:** insan kortikal/striatal fMRI; hipotalamus ve fruktoz ölçülmedi → beş bileşen bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (değer/kilo null'u, ventral striatum null'u, marjinal BED etkisi) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus/fruktoz yok) |
| Ö4 — kortikal/ağ ölçüm | **Tuttu** (striatum/ödül ağları) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 5'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan RCT/kohort/fMRI çalışmaları; §A.4 korundu. Şekerli içecek maruziyeti kaynakta deneysel protokoldür, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v238

| Ölçü | VA301 | VA302 |
|---|---|---|
| Kenar | 1828 | **1839** (+11) |
| Düğüm | 885 | **888** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 155101.8 > iştah 91019.0 > hipotalamus 71331.1 > leptin 42950.5 > inflamasyon 30003.5 > POMC-AgRP 27298.3.

## 8. AIKit iç-işleyiş bulgusu

135 uygulamanın ardından rule 7, food-cue fMRI'i üç katmanda ayırıyor: ipucu güdüsü artarken açık değerin sabit kalması, dorsal striatumun yalnızca ventral değil adiposit artışını öngörmesi ve NAcc değişkenliğinin BMI ile ilişkisi. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA302 zinciri

VA44–VA301 → **VA302: fMRI_food_cue 28→31 kaynağa çıkarıldı (motivasyon/değer ayrışması, dorsal/ventral striatum farkı, NAcc değişkenliği; iştah köprüleri); 1839 kenar/888 düğüm; matris v238**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va302_fmricue_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
