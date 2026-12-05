# VA277 — FGF21 kaynakça çeşitlendi (4. tur); matris v213

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; merkezi direnç, cinsiyet zıtlığı ve karaciğer gereksinimi ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA276-kanonik-v201.csv dosyasından sıfırdan hesaplandı. 23-kaynak katmanı VA276'da temizlendi; yeni en düşük katman **24 kaynak**: FGF21, MRS_BRAIN_FRUCTOZ, tanycit, kısa zincirli yağ asidi. Hedef **FGF21** (34 kenar) seçildi. K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va277.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41287584** (2025, Endocrinology) | Fare, tam beyin FGF21 haritalama | Normal diyette FGF21 hipotalamik metabolik bölgeleri aktive etti; uzun HFD sonrası **periventriküler hipotalamik çekirdeği uyaramadı** → seçici merkezi FGF21 direnci. |
| **40917105** (2025, J Endocr Soc) | Fare, dişi/erkek ketojenik diyet | Erkekler kilo/enerji harcaması artırdı; dişiler **yağ ve ağırlık kazandı**; FGF21 yalnızca erkeklerde arttı; ooferektomi/orşidektomi yönü çevirdi. |
| **39929809** (2025, Nutr Diabetes) | Fare, karaciğer-spesifik Fgf21 null, HFHF | Kurkumin/resveratrolün yüksek yağlı-yüksek fruktozlu diyetteki faydaları FGF21-null farelerde **kayboldu/zayıfladı**. |

Sonuç: farklı kaynak **24 → 27**; 9 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `FGF21+obesity+hypothalamus 2025-2026`, `FGF21+fructose+liver 2024-2026`, `FGF21 resistance+obesity+not`, `FGF21+sex differences+energy expenditure`.
- `FGF21 resistance` havuzunda **41287584** çıktı: HFD merkezi FGF21 etkisini seçici olarak bozdu → `MEASUREMENT_ABSENT`.
- **28580290** β-klotho downregülasyonunun FGF21 direncinin **sorumlusu olmadığını** gösterdi; **37424900** insan T2DM+hipertansiyonda direnç buldu ama hipotalamus ölçmedi. İkisi de kayıt olarak değerlendirildi, tekrar sayılmadı.
- 29983922 derleme — elendi. 41920739, 41638650, 40445899 zaten grafikte.

## 4. Kopru ve sınırlar

- **Merkezi direnç:** 41287584 aynı hormonun normal diyette hipotalamusu aktive edip HFD'de hayati metabolik çekirdeği uyaramadığını gösterdi → `MEASUREMENT_ABSENT` + `mek:hipotalamus` köprüsü.
- **Cinsiyet:** 40917105 ketojenik diyet yanıtını cinsiyete ve gonadal hormonlara bağladı; etki yönü dişide ters → `PARTIAL_MEASUREMENT`.
- **Karaciğer gereksinimi:** 39929809 FGF21'i polifenol faydaları için zorunlu aracı kıldı; HFHF diyet meydan okuması → `mek:fruktoz` köprüsü.
- **Beşli açık:** üçü de fare; insan + hipotalamus + FGF21 + fruktoz + iştah/leptin bir arada yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (41287584 seçici merkezi direnç; 40917105 dişide ters yön; 39929809 KO'da etki yok) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — karaciğer/adipoz/CVO kompartmanı | **Kısmen tuttu** (karaciğer ve hipotalamus ölçüldü; CVO doğrudan ölçülmedi) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 8 adayın 8'i EPMC'de doğrulandı; 3'ü zaten grafikte, 1'i derleme nedeniyle elendi |

## 6. Dürüst kısıt

Fare modelleri; ketojenik diyet, kurkumin/resveratrol ve HFHF diyet kaynaklarda deneysel koşullardır, öneri değil. §A.4 korundu. 41287584'te 'direnç' seçici merkezi etki kaybı anlamında kullanıldı; insan FGF21 direnci bu turda merkezi ölçümle gösterilmedi. Ledger'a yazılmadı.

## 7. Graf ve matris v213

| Ölçü | VA276 | VA277 |
|---|---|---|
| Kenar | 1563 | **1572** (+9) |
| Düğüm | 810 | **813** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 138291.9 > iştah 72068.7 > hipotalamus 59141.8 > leptin 38292.3 > POMC-AgRP 25132.0 > inflamasyon 23836.5.

## 8. AIKit iç-işleyiş bulgusu

110 uygulamanın ardından rule 7, FGF21'i tek bir 'faydalı metabolik hormon' anlatısından çıkarıyor: obezite merkezi duyarlılığı seçici olarak bozuyor, cinsiyet ve gonadal hormonlar yönü belirliyor ve karaciğer FGF21'i olmadan diyet polifenollerinin faydası kayboluyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA277 zinciri

VA44–VA276 → **VA277: FGF21 24→27 kaynağa çıkarıldı (seçici merkezi direnç, cinsiyet/ketojenik zıtlık, karaciğer FGF21 gereksinimi; hipotalamus/fruktoz köprüleri); 1572 kenar/813 düğüm; matris v213**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va277_fgf21_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
