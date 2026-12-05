# VA148 — Hipotalamus kısmi ölçümleri doğrulandı: sadece glukoz; matris v84

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; kısmi ölçüm, yanlış ölçüm değil.

## 1. Denetim

`mek:hipotalamus` (4 pozitif + 2 `PARTIAL_MEASUREMENT`) hedeflendi. İki kısmi kayıt doğrulandı:

- **PMID 37108533** (2023, n=31): IV glukoz vs saline, çift-kör crossover fMRI; **hipotalamik reaktivite ölçüldü, fruktoz kolu yok**.
- **PMID 28551112** (2017): ASL + fMRI; glukoz sonrası hipotalamik yanıt, ventral striatum food-cue yanıtını öngörüyor; **fruktoz kolu yok**.

Her iki kayıt için EPMC `CITES:` sorgusu **0 sonuç** verdi — fruktoz'a genişleten bir takip çalışması yok. Dolayısıyla `PARTIAL_MEASUREMENT` kenarları **korundu**: bu çalışmalar hipotalamusu gerçekten ölçtü ama **karşılaştırıcı şekerle** (glukoz), projenin hedef şekeriyle değil.

Bu, VA110 boşluğunun başka bir görünümü: insan hipotalamik glukoz algısı literatürü var, ama aynı paradigmada fruktoz kolu yok.

## 2. Yeni kayıtlar

Dört derleme doğrulandı: GLP-1RA insan nörogörüntüleme sistematik derlemesi (42762879, 37 çalışma), bilişsel talep/nörometabolik stres testi (42978998), dopamin/obezite (42776350) ve cinsiyet farkları beyin glukoz metabolizması (42271173). Bunlar hipotalamus, MRS/PET metodları ve iştah düğümlerine bağlandı.

## 3. Graf ve matris v84

| Ölçü | VA147 | VA148 |
|---|---|---|
| Kenar | 791 | **798** (+7) |
| Düğüm | 400 | **404** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 36999.4 > leptin 15656.0 > hipotalamus 15501.3 > **iştah 15255.3** > POMC-AgRP 11040.4 > iddia2263 6927.1. İştah ile hipotalamus arasındaki fark 246 puana indi.

## 4. Dürüst kısıt

- Dört yeni kaydın tamamı derleme; birincil deney bu turda yok.
- "0 atıf" EPMC indeksiyle sınırlı; başka veritabanında takip olabilir.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Beşinci çelişki denetiminde de doğru bir ihtiyat kenarı korundu. `PARTIAL_MEASUREMENT` tipi, "ölçüm var ama kapsam eksik" demenin yolu — ve bu eksikliğin niteliği (glukoz vs fruktoz) yalnızca kaynağı okuyunca anlaşılıyor. Yine ayrım kenar tipinde değil, kaynak kaydında saklı (VA146/VA147/VA135 ile aynı örüntü).

## 6. VA44 → VA148 zinciri

VA44–VA147 → **VA148: hipotalamik kısmi ölçümler glukoz-only olarak doğrulandı, fruktoz takibi bulunamadı; 798 kenar/404 düğüm; matris v84**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va148_hipotalamus_celiski.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
