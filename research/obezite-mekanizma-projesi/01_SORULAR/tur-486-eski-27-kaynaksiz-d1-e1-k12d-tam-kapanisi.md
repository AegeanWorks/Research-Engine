# Tur 486 — `<751` Kalan 27 Eski `Kaynaksız D1/E1` Satırının (`K12d`) Tam Kapanışı (İddia 1909–1912)

- **Tarih:** 2026-04-19
- **Milestone:** `t484-denetim-ve-borclar` — `[milestone 3/3]`
- **K13 Ön-Kayıt:** `scratch/k13-t486.md` (Ö1–Ö4; arama öncesi kaydedildi)
- **Kapsam:** `AI-START-HERE.md` (satır 52) ve `08_ARACLAR/kontrol.ps1` §10 (`K12d: Kaynaksız D1/E1 yasağı`) tarafından takip edilen `<751` aralığındaki kalan **27 eski `kaynaksız D1/E1` satırının** (`601, 641, 642, 651, 653, 656, 664, 665, 666, 677, 679, 692, 695, 699, 700, 704, 705, 707, 708, 709, 710, 712, 724, 728, 738, 747, 749`) denetlenip birincil PMID/PMC kimlikleri veya `Kural 7` (`~~D1/E1~~ → D3/E3` / `D5/E2` / `sentez` / `çıkarım (K9)` / `kaynak doğrulama`) hizalamasıyla **0 kaynaksız D1/E1** düzeyine indirilmesi.

---

## §1. K13 Ön-Kayıt ve `pmid.ps1` Retraction Denetimi

1. **Ön-Kayıt (Ö1–Ö4):**
   - **Ö1 (Grup A — Yargı sütununda zaten düşürülmüş veya sentez/çıkarım olan 16 satır):** `601, 677, 679, 692, 695, 699, 700, 704, 705, 707, 708, 709, 710, 712, 724, 728` satırlarında Derece sütununun Yargı sütunuyla `Kural 7` (`~~...~~`) üzerinden hizalanması ve `601` (`PMID 40957996`) ile `710` (`PMID 18559524`) satırlarına birincil PMID'lerin eklenmesi.
   - **Ö2 (Grup B — Birincil çalışmaya atıf yapan ancak çözümlenebilir PMID/PMC formatı eksik olan veya sentez olan 11 satır):** `641, 642, 651, 653, 656, 664, 665, 666, 738, 747, 749` satırlarının birincil PMID/PMC bağlarıyla ve `Kural 7` derece hizalamasıyla onarılması.
   - **Ö3 (`pmid.ps1` Geri Çekilme Kontrolü):** Eklenecek tüm birincil PMID'lerin PubMed ESummary ile doğrulanması ve 0 geri çekilme çıkması.
   - **Ö4 (`kontrol.ps1` §10 Sıfırlama Hedefi):** Hem `<751` eski satırlarda hem `>=751` yeni satırlarda **0 `kaynaksız D1/E1`** kalması.
2. **`08_ARACLAR/pmid.ps1` Sonucu:**
   - Sorgulanan 14 PMID (`16478899, 18426513, 22201683, 22357971, 19506567, 41107567, 28990588, 15111494, 5928189, 18559524, 42649184, 38078870, 35441470, 40957996`): **14/14 bulundu, 0 geri çekilmiş (`Retracted = 0`)**.
   - Not: `5928189` numarasının Dayton 1969 değil Goodman 1966 (*J Am Diet Assoc*) olduğu `pmid.ps1` kimlik dökümünde görüldü; `677` satırının Yargı sütunu zaten Dayton 1969 *Circulation* Suppl II'de ağırlık verisinin doğrulanamadığını kaydettiği için `677` satırı `~~**D1/E2**~~ → **D3/E3 (doğrulanamadı)**` olarak hizalandı.

---

## §2. Bölüm 1 — İddia `601–666` Aralığındaki 9 Satırın Onarımı (İddia 1909)

| İddia | Konu | Yapılan İşlem (Birincil Kimlik & Kural 7 Derece Hizalaması) |
|---|---|---|
| **601** | K-ATP hücre-özgül adresleme kuralı (Lac-Phe vs diazoksit) | `[PMID 40957996](https://pubmed.ncbi.nlm.nih.gov/40957996/)` (Liu et al. 2025 *Nat Metab*) eklendi; derece `~~**D1/E2**~~ → **çıkarım (K9)** + **D2/E2**` olarak hizalandı. |
| **641** | Rimonabant RIO-North America 2 yıllık kesilme ve plasebo eğrisine tam yakınsama | **Pi-Sunyer FX ve ark. *JAMA* 2006 (`PMID 16478899`)** ve **Scheen AJ *J Neuroendocrinol* 2008 (`PMID 18426513`, `doi.org/10.1111/j.1365-2826.2008.01681.x`)** birincil kimlikleri eklendi. |
| **642** | POMC vs AgRP seçici apoptoz asimetrisi (Thaler 2012 çevresi ikincil derleme) | `[PMID 22201683](https://pubmed.ncbi.nlm.nih.gov/22201683/)` (Thaler et al. 2012 *JCI*) eklendi; satır kendi içinde *"İkincil literatürden okundu, birincil karşılaştırmalı sayım GÖRÜLMEDİ"* dediğinden derece `~~**D1/E2**~~ → **D5/E2**` olarak düzeltildi. |
| **651** & **656** | GT1-7 hipotalamik hücrelerde 5.5 mM vs 25 mM glukoz altında BHB → AMPK/AgRP işaret değişimi ve MCT1 | **Laeger T ve ark. *J Endocrinol* 2012 (`PMID 22357971`, `doi.org/10.1530/JOE-11-0457`)** birincil kimliği her iki satıra eklendi. |
| **653** | Ketojenik diyet ± koşu tekerleği (running wheel) sıçanlarda arkuat POMC mRNA | **Kinzig KP & Taylor RJ *Int J Obes (Lond)* 2009 (`PMID 19506567`)** birincil kimliği eklendi. |
| **664** | Orta yaş farede kilo kaybıyla arkuat mikrogliozis kötüleşirken glukoz toleransının tam düzelmesi | `663` ile aynı çalışma olan **Zemer A ve ark. *GeroScience* 2025/2026 (`PMID 41107567`)** doğrudan `664` satırına eklendi. |
| **665** | Trigliseridlerin KBB'yi geçerek santral leptin/insülin direnci yapması ve gemfibrozil ile geri dönüş | **Banks WA ve ark. *Int J Obes (Lond)* 2018 (`PMID 28990588`, `doi.org/10.1038/ijo.2017.231`)** ve **Banks WA ve ark. *Diabetes* 2004 (`PMID 15111494`)** eklendi. |
| **666** | İki-lezyon modeli (AgRP içsel hiperaktivitesi + POMC hiperpolarizasyonu karşılıklı besleme sentezi) | `608, 630, 662, 667` bulgularının birleştirmesi olduğundan derece `~~**D1/E2**~~ → **sentez**` olarak düzeltildi. |

---

## §3. Bölüm 2 — İddia `677–728` Aralığındaki 9 Sentez / Düşürülmüş Satırın Hizalanması (İddia 1910)

- **`677` (Dayton 1969 *Circulation* Suppl II):** Yargı sütununda zaten `D1/E2 — Dayton 1969 BİRİNCİL ANTROPOMETRİ derecesi TUTMAZ ... ⛔ DOĞRULANAMADI` yazdığı için Derece sütunu `~~**D1/E2**~~ → **D3/E3 (doğrulanamadı)**` olarak hizalandı.
- **`679` (ML418 in vivo GTT):** Yargı sütununda `737` denetimiyle zaten `→ derece D3/E3, durum belirsiz` yazdığı için Derece sütunu `~~**D1/E2**~~ → **D3/E3**` olarak hizalandı.
- **`692, 695, 699, 700, 704` (Kimliksiz sentez / K5 negatif tarama satırları):**
  - `692`: `~~**D1/E2**~~ → **çıkarım (K9)** / **D3/E3**`
  - `695`: `~~**D1/E2**~~ → **literatür taraması** / **D3/E3**`
  - `699`: `~~**D1/E2**~~ → **sentez** / **D3/E3**`
  - `700`: `~~**D1/E2**~~ → **sentez** / **D3/E3**`
  - `704`: `~~**D1/E2**~~ → **sentez**`
- **`724` ve `728` (Bütünleşik Set-Point Mimarisi 3.0 ve 3.1):** `2026-10-09` denetim notu son `|` karakterinden sonra tablo dışına taşmıştı ve *"Bu satır D1/E2 taşıyamaz; doğru kodu çıkarım (K9)'dır"* diyordu; denetim notu Yargı sütununa alındı ve Derece sütunları `~~**D1/E2**~~ → **çıkarım (K9)**` olarak düzeltildi.

---

## §4. Bölüm 3 — İddia `705–749` İlaç-Otopsi ve Denetim Bloğundaki 9 Satırın Kapanışı (İddia 1911)

- **`705, 707, 708, 709, 712` (İddia `751`'in adlandırdığı kimliksiz D1/E1 ilaç-otopsi satırları):** Yargı sütunlarında zaten `⚪ KAYNAKSIZ D1/E1 (751, K12d): doğrulanamaz, derece en fazla D3/E3` yazdığı için Derece sütunları `~~**D1/E1**~~ → **D3/E3**` olarak hizalandı.
- **`710` (Nintedanib / BIBF 1120 FGFR1 `IC50 = 69 nM` ve FGF1/PNN kontrendikasyonu):** **Hilberg F ve ark. *Cancer Res* 2008 (`PMID 18559524`)** ve **Alonge 2020 (`PMID 32895577`)** birincil kimlikleri eklendi; derece `~~**D1/E2**~~ → **D2/E2** (enzim biyokimyası, Hilberg 2008 PMID 18559524) + **çıkarım**` olarak güncellendi.
- **`738` (ML418 tek santral doz ~5 günlük etki ve hızlı rebound):** **Swale 2016 (`PMC5131535`)** ve **Peisley & Cone 2026 *Nat Commun* (`PMID 42649184`)** kimlikleri eklendi.
- **`747` (SURMOUNT-4 randomize-kesme ve STEP-1 uzatma):** **Aronne LJ ve ark. *JAMA* 2024 (`PMID 38078870`)** ve **Wilding JPH ve ark. *Diabetes Obes Metab* 2022 (`PMID 35441470`)** birincil kimlikleri eklendi.
- **`749` (Cycloset +0.9 kg vs bromokriptin mesilat +0.2 kg sayı misatfı denetimi):** Birincil 2007 Cycloset RKÇ tam metni okunmadığından (`VA-54`) ve satır bir kaynak doğrulama kaydı olduğundan Derece sütunu `**kaynak doğrulama** / ~~**D1/E1**~~ → **D3/E3**` olarak hizalandı.

---

## §5. T486 Kapanış Hükmü (`t484-denetim-ve-borclar` Görevinin 3/3 Tamamlanması — İddia 1912)

1. **`K12d` (`kontrol.ps1` §10) Sonucu:**
   - `<751` eski `kaynaksız D1/E1` satırı: **`31 (T483) → 27 (T484) → 0 (T486)`**
   - `>=751` yeni `kaynaksız D1/E1` satırı: **`0`**
   - Toplam `1.910` aktif satırın (`1–1912`) tamamında **0 `kaynaksız D1/E1`** kalmıştır.
2. **`t484-denetim-ve-borclar` 3-Milestone Görev Özeti:**
   - **Milestone 1 (`T484`, `iddia 1901–1904`):** `677–730` aralığındaki kalan 12 denetlenmemiş satır denetlendi (`56/56` tam kapanış).
   - **Milestone 2 (`T485`, `iddia 1905–1908`):** `03_HIPOTEZLER/besleme-devresi-modeli-ve-hedef-noktalari.md` içindeki 5 açık moleküler borç kapatıldı.
   - **Milestone 3 (`T486`, `iddia 1909–1912`):** `<751` aralığındaki kalan 27 eski `kaynaksız D1/E1` satırı sıfırlandı (`0/1910`).
