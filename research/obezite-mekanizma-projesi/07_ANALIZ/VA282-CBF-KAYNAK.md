# VA282 — CBF kaynakça çeşitlendi (6. tur); matris v218

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; insan perfüzyon MRI'ı, HSL null'u ve OGTT null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA281-kanonik-v206.csv dosyasından sıfırdan hesaplandı. 25-kaynak katmanında **CBF** (40 kenar) vardı; hedef CBF seçildi (son doğrudan hedef VA269). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va282.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41895344** (2026, Behav Brain Res) | İnsan n=37 obez + n=45 kontrol, QSM+ASL | Sol nükleus akumbens ve iki taraflı kırmızı çekirdekte **demir birikimi** ve perfüzyon anormallikleri; kırmızı çekirdek demiri biliş bozukluğuyla ilişkili. |
| **38317494** (2024, J Neurochem) | Fare HSL KO, HFD 8 hafta | CBF azaldı (korteks/hipokampus) **ama** HFD bellek bozukluğu veya mikrogliozisi ağırlaşmadı; HSL KO HFD obezitesine karşı korumalı. |
| **37842740** (2023, Am J Physiol) | İnsan n=18, OGTT + 4D-flow/ASL | 75 g glukoz sistemik insülin/glukozu artırdı; toplam CBF ve global perfüzyon **60 dk boyunca değişmedi**; l-NMMA etkisiz. |

Sonuç: farklı kaynak **25 → 28**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `cerebral blood flow+obesity 2024-2026`, `CBF+HFD+hypothalamus`, `ASL+fructose/glucose+brain`, `cerebral perfusion+appetite/eating`.
- **37842740** OGTT sonrası CBF değişmediğini bildirdi → `MEASUREMENT_ABSENT` (glukoz, fruktoz değil).
- **38317494** düşük CBF'ye karşın HFD'nin bellek/mikrogliozi etkisinin ağırlaşmadığını kaydetti → `MEASUREMENT_ABSENT`.
- 36973931 (WHtR/BRI–CBF) insan popülasyon kanıtı olarak bulundu ancak 3-kaynak sınırı nedeniyle eklenmedi; kayıt olarak tutuldu.
- 42642765, 42755846, 40886675, 41017546, 42323164 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **İnsan MRI:** 41895344 obezitede demir birikimi ile perfüzyon anormalliklerini birlikte ölçtü → kesitsel, `PARTIAL_MEASUREMENT`.
- **Null/ayrışma:** 38317494 CBF düşüşünün nöroinflamasyon ve bellek bozukluğunu ağırlaştırmadığını gösterdi → aynı hayvanlarda hipokampus, mikroglia ve hipotalamus ölçüldü → üç köprü.
- **Metabolik uyarı null'u:** 37842740 akut glukoz/insülin yüklemesinin CBF'yi değiştirmediğini gösterdi → 'insülin CBF'yi artırır' beklentisine karşı kayıt.
- **Beşli açık:** insan CBF ölçümleri kortikal/subkortikal; hipotalamik CBF + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (OGTT CBF değişmedi; HSL KO'da CBF düşük ama bellek korundu) |
| Ö3 — beşli açık | **Tuttu** (hipotalamik CBF/fruktoz ölçümü yok) |
| Ö4 — kortikal/ASL MRI | **Tuttu** (insan ASL, fare ASL; hipotalamus köprüsü hayvan verisinden) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 5'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan kesitsel MRI, fare KO ve insan akut uyarı çalışması; §A.4 korundu. OGTT glukoz yüklemesidir, fruktoz değil; merkezi fruktoz iddiası bu kayıtlara aktarılmadı. Ledger'a yazılmadı.

## 7. Graf ve matris v218

| Ölçü | VA281 | VA282 |
|---|---|---|
| Kenar | 1614 | **1624** (+10) |
| Düğüm | 825 | **828** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 141299.5 > iştah 74171.6 > hipotalamus 60912.0 > leptin 39349.7 > POMC-AgRP 25644.5 > inflamasyon 24300.6.

## 8. AIKit iç-işleyiş bulgusu

115 uygulamanın ardından rule 7, CBF'i tek bir 'obezitede azalan perfüzyon' anlatısından çıkarıyor: demir birikimiyle eşleşen insan perfüzyon anomalileri, düşük CBF'ye karşın korunan bellek ve akut glukoz yüklemesinin CBF'yi etkilememesi. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA282 zinciri

VA44–VA281 → **VA282: CBF 25→28 kaynağa çıkarıldı (demir–perfüzyon eşleşmesi, HSL KO null'u, OGTT null'u; hipokampus/mikroglia/hipotalamus köprüleri); 1624 kenar/828 düğüm; matris v218**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va282_cbf_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
