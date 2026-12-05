# VA317 — CVO kaynakça çeşitlendi (6. tur); matris v253

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; zamansal bariyer gradyanı, stres-grelin girişi ve yöntem null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA316-kanonik-v241.csv dosyasından sıfırdan hesaplandı. 31-kaynak katmanında **CVO** (45 kenar) vardı; hedef CVO seçildi (son doğrudan hedef VA293'te 27→30 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va317.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42458537** (2026, Fluids Barriers CNS) | Fare, açılmış whole-mount ME/ARC | Rostrokaudal heterojenite; kaudal ME daha geçirgen; Evans Blue 1 haftada yüksek, 3 haftada kısıtlı, yaşlıda tekrar arttı. |
| **38937108** (2024, eNeuro) | Fare, kronik sosyal yenilme + grelin | CVO (ME/AP) üzerinden grelin beyin girişi arttı; ARC-ME astrosit dallanması azaldı; ödül bölgelerinde FOS arttı. |
| **42231414** (2026, Fluids Barriers CNS) | Fare, PDUS+mikrokabarcık | Yaygın hafif BBB açılımı oldu **ama** TEM'de vasküler hasar yok. |

Sonuç: farklı kaynak **31 → 34**; 13 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `circumventricular organ+leptin+transport`, `area postrema+glucagon+food intake+mice`, `median eminence+barrier+not+permeability`.
- **42458537** bariyer geçirgenliğinin sabit değil yaşa/bölgeye bağlı olduğunu gösterdi → `TEMPORAL_CONTEXT`.
- **38937108** stres altında CVO dışı bölgelere grelin girişini artırdı → karşı-yön/koşulluluk.
- **42231414** yöntemsel BBB açılımında yapısal hasar olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- 40864749, 41986508, 41638399, 42742987, 40904345, 42562142, 41691203 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Zamansal gradyan:** 42458537 ME/ARC arayüzünü tek bir bariyer değil rostrokaudal/yaşa bağlı bir gradyan olarak gösterdi → `mek:hipotalamus`, `mek:BBB` köprüleri.
- **Stres–grelin:** 38937108 kronik stresin CVO geçirgenliğini artırıp iştah sinyalini yaydığını gösterdi → `mek:istah_davranis`, `mek:astrosit`, `mek:BBB` köprüleri.
- **Yöntem null'u:** 42231414 yaygın BBB açılımının TEM'de hasar üretmediğini kaydetti → `MEASUREMENT_ABSENT` + `mek:BBB` köprüsü.
- **Beşli açık:** fare, fruktoz verilmedi; insan + hipotalamus + CVO + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (yapısal hasar yok; bariyer yaşa/bölgeye bağlı) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/insan ölçümü yok) |
| Ö4 — AP/NTS/ME kompartmanı | **Tuttu** (ME/ARC ve BBB arayüzleri) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare bariyer/stres modelleri; §A.4 korundu. Sosyal yenilme ve mikrokabarcık ultrason deneysel protokollerdir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v253

| Ölçü | VA316 | VA317 |
|---|---|---|
| Kenar | 1992 | **2005** (+13) |
| Düğüm | 930 | **933** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 164423.3 > iştah 99922.8 > hipotalamus 77884.7 > leptin 44859.0 > inflamasyon 34422.7 > POMC-AgRP 28384.0.

## 8. AIKit iç-işleyiş bulgusu

150 uygulamanın ardından rule 7, CVO'yu tek bir 'kan–beyin bariyeri deliği' anlatısından çıkarıyor: geçirgenlik bölge ve yaşa göre değişiyor, stres grelin girişini genişletiyor ve yöntemsel açılım yapısal hasar olmadan gerçekleşiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA317 zinciri

VA44–VA316 → **VA317: CVO 31→34 kaynağa çıkarıldı (zamansal ME gradyanı, stres–grelin girişi, yöntem null'u; hipotalamus/BBB/iştah/astrosit köprüleri); 2005 kenar/933 düğüm; matris v253**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va317_cvo_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
