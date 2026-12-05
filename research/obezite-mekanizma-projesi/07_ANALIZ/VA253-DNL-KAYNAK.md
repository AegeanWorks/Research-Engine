# VA253 — DNL kaynakça çeşitlendi (5. tur); matris v189

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; şeker özgüllüğü sınırı, bağlam bağımlılığı ve koruyucu yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA252-kanonik-v177.csv dosyasından sıfırdan hesaplandı. 20 kaynaklı kalan mek grubunda **DNL** (26 kenar) vardı; hedef DNL seçildi (son doğrudan hedef VA214). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va253.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42641959** (2026, Am J Clin Nutr) | İnsan n=24 randomize crossover | ²H₂O ile ölçülen tepe hepatik DNL, laktozda fruktoz içeren sukrozla **anlamlı farklı değil** (~%23 vs %23); laktoz plazma TG iAUC'sini de artırdı. |
| **39796558** (2024, Nutrients) | Fare, %30 fruktoz | Erkeklerde Boston chow ile kilo/glukoz intoleransı/steatoz, Lexington chow veya düşük yağlı diyette **yok**; dişiler insülin duyarlı kaldı. Sonuçlar bazal KHK/DNL baskılanmasıyla ilişkili. |
| **40267913** (2025, Cell Metab) | Fare suşları + izotop izleme | Oral fruktoz sonrası dolaşımdaki gliserat, ince bağırsak fruktoz temizlenmesini yansıttı ve kronik hepatik DNL/steatozun **daha zayıf** olmasını öngördü. |

Sonuç: farklı kaynak **20 → 23**; 6 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `not different`, `steatosis+did not`, `resilience`, `baseline diet+sex`.
- `not different` havuzunda **42641959** ve **39796558** çıktı: biri şeker özgüllüğünü, diğeri evrenselliği sorguluyor → ikisi de `PARTIAL_MEASUREMENT`.
- `resilience` havuzunda **40267913** çıktı: koruyucu yön, aynı 'fruktoz→DNL' hikâyesinin ters okunuşu.
- 42094865, 41408829 ve 40429553 zaten grafikte; tekrar sayılmadı.

## 4. Belirsizlik kataloğu

- **Şeker özgüllüğü:** 42641959 laktozun DNL'yi sukroz kadar uyardığını gösterdi → 'fruktoz DNL için özeldir' cümlesi bu insan denemesinde desteklenmiyor (`PARTIAL_MEASUREMENT`).
- **Bağlam bağımlılığı:** 39796558 aynı fruktoz dozunun bazal diyet, süre ve cinsiyete göre farklı sonuç verdiğini gösterdi → `ANIMAL_MECHANISM` + `PARTIAL_MEASUREMENT`.
- **Koruyucu yön:** 40267913 yüksek bağırsak temizlenmesinin daha az hepatik DNL ile ilişkili olduğunu gösterdi; periferik kompartman, merkeze aktarım yok.
- **Beşli açık:** insan DNL ölçümü var ama hipotalamus ve iştah/leptin yok.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (şeker özgüllüğü yok; bazal diyette etki yok; koruyucu gliserat) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — karaciğer/kas/kalp kompartmanı | **Tuttu** (hepsi periferik; K12e korundu) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 6 adayın 6'sı EPMC'de doğrulandı; 3'ü zaten grafikte |

## 6. Dürüst kısıt

İnsan kanıtı karaciğer DNL, hayvan kanıtı karaciğer/bağırsak; hiçbiri hipotalamus ölçmedi. §A.4 korundu; oral fruktoz tolerans testi kaynakta ölçüm aracıdır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v189

| Ölçü | VA252 | VA253 |
|---|---|---|
| Kenar | 1368 | **1374** (+6) |
| Düğüm | 738 | **741** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 121797.8 > iştah 58813.6 > hipotalamus 48093.8 > leptin 33465.4 > POMC-AgRP 21537.4 > inflamasyon 20122.4.

## 8. AIKit iç-işleyiş bulgusu

87 uygulamanın ardından rule 7, merkezi iddianın en güçlü periferik dayanaklarından birini (fruktoz→DNL) çeşitlendiriyor: aynı sonlanım farklı şekerlerle benzer, aynı şekerle farklı bağlamlarda farklı. 'Fruktoz DNL'yi artırır' artık koşullu bir cümle.

## 9. VA44 → VA253 zinciri

VA44–VA252 → **VA253: DNL 20→23 kaynağa çıkarıldı (laktoz≈sukroz DNL, bazal diyet/cinsiyet bağımlılığı, gliserat koruyucu yönü); 1374 kenar/741 düğüm; matris v189**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va253_dnl_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
