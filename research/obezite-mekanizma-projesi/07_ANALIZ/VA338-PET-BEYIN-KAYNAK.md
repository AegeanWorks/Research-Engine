# VA338 — PET_beyin_metabolizma kaynakça çeşitlendi (27. tur); matris v274

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; nikotin/KO yönü, BBB-tau ayrımı ve MRI null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA337-kanonik-v262.csv dosyasından sıfırdan hesaplandı. 34-kaynak katmanında **PET_beyin_metabolizma** (52 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va338.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42945313** (2026, PLoS One) | α2 nAChR KO/HS fare, FDG-PET | Beyin alımı cinsiyet/genotipe göre değişti; nikotin **tüm** gruplarda alımı azalttı; KO'da IBAT yüksek. |
| **42981159** (2026, Aging) | İnsan AD spektrumu, FDG-PET + QAlb | A+T−N+ grubunda hipometabolizma tau değil **BBB** disfonksiyonuyla ilişkili. |
| **42395251** (2026, Cureus) | Tek vaka, tirzepatid hızlı kilo kaybı | İlk MRI **normal**, FDG-PET mamiller cisim hipometabolizması; biliş timamine karşın kaldı. |

Sonuç: farklı kaynak **34 → 37**; 10 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `FDG PET+brain metabolism+obesity+human`, `PET+brain glucose metabolism+not+Alzheimer+human`, `FDG PET+appetite+hypothalamus+human`.
- **42945313** nikotinin beyin FDG alımını azalttığını gösterdi → karşı-yön/cinsiyet farkı.
- **42981159** hipometabolizmanın tau yerine BBB ile ilişkili olduğunu verdi → karşı-yön.
- **42395251** hızlı kilo kaybının nörolojik hasar öncüsü olduğunu kaydetti → karşı-yön.
- 43041367, 42978998, 41908279, 43019186, 42762879 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Genotip/nikotin:** 42945313 FDG sinyalinin sabit olmadığını gösterdi → `ANIMAL_MECHANISM` + `PARTIAL_MEASUREMENT`.
- **BBB:** 42981159 PET hipometabolizmasını kan–beyin bariyeri ile ilişkilendirdi → `mek:BBB` köprüsü.
- **MRI null'u:** 42395251 yapısal görüntüleme normalken Fonksiyonel PET anormalliği gösterdi → `MEASUREMENT_ABSENT` + `TEMPORAL_CONTEXT`; tek vaka, genelleme yok.
- **Beşli açık:** fare FDG, insan AD kohortu ve tek vaka; fruktoz + leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (nikotin azalttı; BBB>tau; hızlı kilo kaybı hasar) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — kortikal/subkortikal PET | **Tuttu** (fare beyni, insan korteksi, mamiller cisim) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 5'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare FDG-PET, insan kohortu ve tek vaka raporu; §A.4 korundu. Nikotin, tirzepatid ve FDG deneysel/klinik uygulamalardır, öneri değil; vaka raporu nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v274

| Ölçü | VA337 | VA338 |
|---|---|---|
| Kenar | 2240 | **2250** (+10) |
| Düğüm | 993 | **996** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 186880.1 > iştah 116056.2 > hipotalamus 87760.3 > leptin 48271.6 > inflamasyon 40093.1 > POMC-AgRP 30606.8.

## 8. AIKit iç-işleyiş bulgusu

171 uygulamanın ardından rule 7, PET_beyin_metabolizma'yı tek bir 'obezitede azalan beyin şekeri' anlatısından çıkarıyor: sinyal genotip ve nikotine göre değişiyor, hipometabolizma tau yerine bariyerle ilişkileniyor ve hızlı kilo kaybı yapısal MRI normalken fonksiyonel hasar bırakıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA338 zinciri

VA44–VA337 → **VA338: PET_beyin_metabolizma 34→37 kaynağa çıkarıldı (nikotin/KO yönü, BBB-tau ayrımı, MRI null'u; BBB köprüsü); 2250 kenar/996 düğüm; matris v274**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va338_pet_beyin_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
