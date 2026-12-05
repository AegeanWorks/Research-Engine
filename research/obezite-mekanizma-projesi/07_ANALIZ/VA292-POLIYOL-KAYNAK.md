# VA292 — Poliyol yolu kaynakça çeşitlendi (6. tur); matris v228

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; insan RCT null'u, yetersiz kemik etkisi ve yakıt değişimi ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA291-kanonik-v216.csv dosyasından sıfırdan hesaplandı. 26-kaynak katmanının **son düğümü poliyol_yolu** (37 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA276'da 23→26 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va292.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **39569553** (2025, J Clin Pharmacol) | İnsan n=47 galaktozemi RCT | CNS-geçen AR inhibitörü govorestat plazma galaktitolünü azalttı, davranış/biliş/ince motoru iyileştirdi **ama konuşma ve kaba motor'da fayda göstermedi**. |
| **37111385** (2023, Pharmaceuticals) | Sıçan, cemtirestat | Diyabetik olmayan hayvanlarda etki **yok**; diyabetik kemikte **yetersiz** etki. |
| **36978133** (2023, Cardiovasc Diabetol) | Fare, AT-001 AR inhibitörü | Diyabetik kardiyomiyopatiyi düzeltti, yağ oksidasyonu **azaldı** ama glukoz oksidasyonu **değişmedi**. |

Sonuç: farklı kaynak **26 → 29**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `polyol pathway+aldose reductase 2025-2026`, `sorbitol+diabetic+oxidative stress`, `AR inhibitor+not+improved`, `polyol+adipose/metabolic syndrome`.
- **39569553** konuşma ve kaba motor sonlanımlarında plaseboya üstünlük olmadığını bildirdi → `MEASUREMENT_ABSENT`.
- **37111385** cemtirestatın diyabetik kemik hastalığında yetersiz olduğunu kaydetti → `MEASUREMENT_ABSENT`.
- **36978133** yağ oksidasyonu azalırken glukoz oksidasyonunun değişmediğini gösterdi → `MEASUREMENT_ABSENT`.
- 42926079, 42511318, 41897445, 41154825, 42480131, 42940272, 40040471, 40837338, 37014713 zaten grafikte; 10.1101 baskı ÖNCESİ elendi.

## 4. Kopru ve sınırlar

- **İnsan RCT:** 39569553 AR inhibisyonunun biyokimyasal hedefi (galaktitol) düşürdüğünü ama tüm klinik sonlanımlarda fayda sağlamadığını gösterdi → hedef–sonlanım ayrışması `MEASUREMENT_ABSENT`.
- **Güvenlik/yetersizlik:** 37111385 ilacın diyabetik olmayan hayvanlarda etkisiz, diyabetik kemikte yetersiz olduğunu kaydetti → 'AR inhibitörü her komplikasyonda işe yarar' anlatısı kırıldı.
- **Yakıt değişimi:** 36978133 kardiyak verimlilik artışını yağ oksidasyonu azalmasına bağladı; glukoz oksidasyonu sabit kaldı → `ANIMAL_MECHANISM` + `MEASUREMENT_ABSENT`.
- **Beşli açık:** galaktozemi/kemik/kalp kompartmanları; insan + hipotalamus + poliyol + fruktoz + iştah/leptin bir arada yok (K12e). Bu turda yeni köprü eklenmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (üç kayıt da null/yetersiz sonuç verdi) |
| Ö3 — beşli açık | **Tuttu** (hipotalamus/fruktoz yok) |
| Ö4 — diyabet/komplikasyon/adipoz | **Kısmen tuttu** (galaktozemi/kemik/kalp; adipoz bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 10 adayın 10'u EPMC'de doğrulandı; 9'u zaten grafikte, 1'i baskı öncesi nedeniyle elendi |

## 6. Dürüst kısıt

İnsan RCT ve fare/sıçan modelleri; §A.4 korundu. Govorestat, cemtirestat ve AT-001 kaynaklarda deneysel/klinik çalışma uygulamalarıdır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v228

| Ölçü | VA291 | VA292 |
|---|---|---|
| Kenar | 1720 | **1729** (+9) |
| Düğüm | 855 | **858** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 146530.0 > iştah 81402.6 > hipotalamus 65866.1 > leptin 42263.4 > inflamasyon 28857.8 > POMC-AgRP 26493.0.

## 8. AIKit iç-işleyiş bulgusu

125 uygulamanın ardından rule 7, poliyol yolunu üç katmanda ayırıyor: biyokimyasal hedef düşerken klinik faydanın sınırlı kalması, ilacın dokuya bağlı yetersiz etkisi ve kardiyak yakıt değişiminde yağ/glukoz ayrışması. Bu turdan sonra 26-kaynak katmanı da bitti.

## 9. VA44 → VA292 zinciri

VA44–VA291 → **VA292: poliyol_yolu 26→29 kaynağa çıkarıldı (insan AR-i RCT null'u, kemikte yetersiz etki, kardiyak yakıt ayrışması); 1729 kenar/858 düğüm; matris v228; 26-kaynak katmanı temizlendi**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va292_poliyol_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
