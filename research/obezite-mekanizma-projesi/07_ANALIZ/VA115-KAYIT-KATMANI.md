# VA115 — Kayıt katmanı: 6 tamamlanmış protokol, 0 yayınlanmış sonuç; matris v51

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; kayıt, sonuç kanıtı değil.

## 1. Dördüncü bağımsız tarama: ClinicalTrials.gov

`fructose AND leptin` sorgusu **25 kayıt** döndürdü. Altı anahtar protokolün API v2 detayları alındı:

| NCT | Ölçülen kol | Durum | Sonuç yayınlandı? |
|---|---|---|---|
| NCT00651001 | fruktoz alımı ↔ serum leptin (FFQ, n=800) | COMPLETED 2009 | **Hayır** |
| NCT06671756 | fruktoz vs glukoz → çözünür leptin reseptörü | COMPLETED 2025 | **Hayır** |
| NCT01797042 | fruktoz/glukoz/HFCS/sükroz → leptin, grelin, ürik asit | COMPLETED 2014 | **Hayır** |
| NCT03032120 | leptin **0–300 dk** + prospektif yem alımı | COMPLETED 2012 | **Hayır** |
| NCT01808846 | glukoz yüklemesine serebral kan akımı yanıtı | COMPLETED 2017 | **Hayır** |
| NCT02876796 | fruktoz solüsyonu → DNL + leptin | COMPLETED 2015 | **Hayır** |

**Altısının tamamı tamamlanmış, hiçbirinde sonuç post edilmemiş** (`hasResults=false`). Bu yüzden hepsi `REGISTERED_NO_RESULTS` kenarıyla bağlandı — "ölçülmedi" ile "ölçüldü ama yayınlanmadı" ayrı şeyler.

⚠ NCT03032120'nin **300 dakikalık leptin penceresi**, VA109'da eksikliği saptanan uzun örnekleme aralığına tam olarak karşılık geliyor. Yine de sonuç yok; bu bir kanıt değil, kayıt.

## 2. Görüntüleme taraması kayıtlarda da boş

| Sorgu | Sonuç |
|---|---|
| fructose + fMRI | **0** |
| fructose + cerebral blood flow | **0** |
| fructose + leptin + imaging | 4 — hepsi ilgisiz (CAH doğurganlık, süt şekeri büyüme, serebral kan akımı **glukoz** yanıtı) |

Dört koşullu VA110 protokolü kayıt katmanında da yok. Boşluk artık **dört bağımsız yolla** doğrulandı: atıf listesi (VA111), konu AND-araması (VA112), görüntüleme AND-araması (VA113) ve klinik kayıtlar (VA115).

## 3. Yeni düğüm: `mek:CBF`

VA101'de insan hipotalamik ASL-CBF ölçümü vardı ama grafikte **CBF diye bir düğüm yoktu**. NCT01808846 ile birlikte `mek:CBF` düğümü oluşturuldu ve `mek:hipotalamus`'a bağlandı. betweenness sıralamasında hipotalamus 6604 → **6927** yükseldi.

## 4. Graf ve matris v51

| Ölçü | VA114 | VA115 |
|---|---|---|
| Kenar | 394 | **412** (+18) |
| Düğüm | 234 | **241** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 12978.2 > leptin 7253.1 > hipotalamus 6927.0 > POMC-AgRP 6105.3 > iddia2263 4156.3 > üçlü çalışma 2829.8.

## 5. Dürüst kısıt

- `hasResults=false` alanı, sonucun hiç üretilmediğini değil **ClinicalTrials.gov'da post edilmediğini** söyler; yayın başka yerde var olabilir.
- Kayıt outcome'ları ölçüm *niyetini* gösterir, sonucu değil.
- 25 kaydın 19'u ayrıntılı doğrulanmadı; grafe bağlanmadı.
- §A.4 korundu; ledger'a yazılmadı.

## 6. AIKit iç-işleyiş bulgusu

Gap-record, "ölçüldü mü?" sorusunu bilemediği gibi **"kaydedildi ama sonuç post edilmedi"** durumunu da temsil edemez. Altı protokolün tamamı bu kategoriye düşüyor ve literal olarak kayıt altında; yine de ledger'da karşılıkları yok.

## 7. VA44 → VA115 zinciri

VA44–VA114 → **VA115: ClinicalTrials.gov katmanı eklendi — 6 tamamlanmış protokol / 0 post edilmiş sonuç, 4 kolu birleştiren kayıt yok; `mek:CBF` düğümü; 412 kenar/241 düğüm; matris v51**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va115_registry_layer.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir (ham JSON girdi olarak saklanır).
