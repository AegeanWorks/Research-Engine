# VA-196 Çözüm-3 Trend — STEP / NWCR (regain|plateau) — TASLAK

> **Durum: TASLAK** — figür/supplement doğrulanmadı, abstracttan iddia üretilmez.
> **Round:** T381 VA-196 AJAR-resolution-3 · **Tür:** trend tarama (tek arama) · **Kayıt tarihi:** 2026-11-05
> **Şablon:** `99_SABLONLAR/calisma-kaydi.md` (trend uyarlaması; tek-çalışma VERİ tablosu bu dosyada işletilmedi)
> **Kurallar:** figures+supplements only, never abstracts · ÖLÇÜM-TAVANI · EKLEMLİ≠AYRI · KESİT-AYRIMI (T359/T360-tekrar-yok)
> **Kapsam-dışı:** ledger / Z / synthesis / iddia-defteri / INDEX'e dokunulmadı. Omurga VA-196, T374/T359/T360 kayıtları yeniden okunmadı.

---

## 1) ARAMA (tam — tek search string)

- **Search string (exact):**
  `TITLE_ABS:(("STEP 4" OR "STEP-1" OR NWCR) AND TITLE_ABS:(regain OR plateau) AND TITLE_ABS:(obesity))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A((%22STEP%204%22%20OR%20%22STEP-1%22%20OR%20NWCR)%20AND%20TITLE_ABS%3A(regain%20OR%20plateau)%20AND%20TITLE_ABS%3A(obesity))&format=json&pageSize=25&resultType=core`
- **hitCount:** 7
- **Tarih (UTC):** 2026-11-05
- **pageSize:** 25 · **resultType:** core · **Dönen:** 7/7 (first-25 içinde tamamı)

## 2) İLK-25 TARAMA (başlık-seviyesi eleme; abstracttan veri alınmadı)

| # | EuropePMC ID / PMID | Yıl | Başlık | DOI (REST'te görülen / doğrulanacak) | Eleme notu |
|---|---|---|---|---|---|
| 1 | 42941232 / PMID 42941232 | 2026 | Weight Regain After Discontinuation of GLP-1 and GIP/GLP-1 Receptor Agonists: A Systematic Review. | 10.3390/metabo16100757 | Derleme; figür/supplement bakılmadı → TASLAK |
| 2 | 42060800 / PMID 42060800 | 2026 | Semaglutide in obesity and type 2 diabetes: A review of clinical trial evidence from 1 to 5 semaglutide treatment effect in people with obesity program. | 10.4103/ijp.ijp_686_25 | Derleme (STEP 1–5); figür bakılmadı → TASLAK |
| 3 | 41909366 / PMID 41909366 | 2026 | Weight Regain After GLP-1-Based Therapy Discontinuation: Failure, Physiology, or Follow-Up Gap. | — (TASLAK, REST detay doğrulanacak) | Başlık-düzeyi aday; figür bakılmadı → TASLAK |
| 4 | 40515833 / PMID 40515833 | 2025 | Progress and challenges in obesity pharmacotherapy: semaglutide as a milestone. | — (TASLAK, REST detay doğrulanacak) | Başlık-düzeyi aday; figür bakılmadı → TASLAK |
| 5 | 36525677 / PMID 36525677 | 2022 | Semaglutide 2.4-mg injection as a novel approach for chronic weight management. | — (TASLAK, REST detay doğrulanacak) | Başlık-düzeyi aday; figür bakılmadı → TASLAK |
| 6 | 35441470 / PMID 35441470 | 2022 | Weight regain and cardiometabolic effects after withdrawal of semaglutide: The STEP 1 trial extension. | — (TASLAK, REST detay doğrulanacak) | STEP-1 uzatma; figür bakılmadı → TASLAK |
| 7 | PMC8089318 (MED dışı / preprint ya da kitap kaydı görünümü) | 2021 | Weight Loss Maintenance With Once-Weekly Semaglutide 2.4 MG in Adults With Overweight or Obesity Reaching Maintenance Dose (STEP 4) | — (TASLAK, REST detay doğrulanacak) | STEP-4 kaydı; figür bakılmadı → TASLAK |

- **Tarama yöntemi:** yalnızca REST başlık/künye listesi; abstract özeti veri sayılmadı.
- **Tam metne erişildi mi:** hayır (bu turda erişim yok) → kayıt **TASLAK**, iddia üretmez.
- **Supplement okundu mu:** hayır.

## 3) EKLEMLİ-SAYIM (EKLEMLİ≠AYRI + ÖLÇÜM-TAVANI + KESİT-AYRIMI)

- **joint-count (doğrulanmış):** 0
- **Aday (figür-bekleyen):** 7
- **ÖLÇÜM-TAVANI:** figür/supplement ölçümü görülmeden sayı işletilmedi; tavan = 0.
- **EKLEMLİ≠AYRI:** eklemli (joint) vs ayrı ölçümler figürde görülmeden ayrıştırılmadı; bölme yapılmadı.
- **KESİT-AYRIMI (T359/T360-tekrar-yok):** T359/T360 kesitleri bu taramaya dahil edilmedi; yukarıdaki 7 başlık o kesitlerle eşleştirilmedi, tekrar sayım yok. T359/T360 kayıtları açılmadı.

## 4) K6 / K7 (trend düzeyi — figür yokken atanamaz)

- **Nedensellik etiketi (K6):** atanamaz (TASLAK) — figür/supplement nedensellik verisi yok; abstracttan K6 üretilmedi.
- **Ters nedensellik kontrolü (K7):** uygulanamadı (TASLAK) — ayrıştırıcı veri yok.
- **Gerekçe:** figures+supplements only kuralı; bu dosyada VERİ tablosu işletilmedi.

## 5) SINIFLANDIRMA (trend — tek-çalışma kodları işletilmedi)

- **D kodu:** — (TASLAK)
- **E kodu:** — (TASLAK)
- **Katman / hipotez / rakip model:** — (gather-only; synthesis'e yazılmadı)

## 6) SONRAKİ ADIM (bu dosyayı tamamlamak için, bu turda yapılmadı)

1. 7 adayın tam metin + supplementine eriş, yalnızca Fig/Tab/Suppl ölçümlerini `calisma-kaydi.md` VERİ tablosuna işle.
2. ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI'yı figürde uygula, joint-count'u güncelle.
3. T359/T360 ile çakışma kontrolünü kesit-seviyesinde belgele (kayıtları bu turda açma kuralı kalkınca).
4. K6/K7'yi yalnızca figür verisine dayanarak ata; abstract iddiasını YAZAR İDDİASI'na ayrı yaz.
