# VA-170 Cozum3 — PFAS Trend Taramasi (T383) — TASLAK

> **DURUM: TASLAK** (dogrulanmadi — Fig/Suppl tek tek okunmadi, abstract kanit sayilmadi)
> **Tur:** arama kaydi (tekil calisma kaydi degil). Sablon `99_SABLONLAR/calisma-kaydi.md` basliklari korunarak uyarlandi.
> **Kurallar:** figures+supplements only, never abstracts. IKAME-TAVANI + EKLEMLI≠AYRI uygulandi. Ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadi. Toplama-only.

## KUNYE (arama)

- **Tek arama stringi (exactly ONE, degistirilmedi):**
  `TITLE_ABS:(PFAS AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))`
- **REST URL (Europe PMC, query aynen kodlandi, pageSize=25):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A(PFAS%20AND%20TITLE_ABS%3A(trend%20OR%20%22time%20series%22)%20AND%20TITLE_ABS%3A(obesity%20OR%20BMI))&format=json&pageSize=25&resultType=lite`
- **hitCount:** 19
- **Tarih:** 2026-11-05 (UTC; local +03:00 2026-11-05T11:43)
- **Baslik:** PFAS trend update (VA-170 AJAR-resolution-3, T383)
- **DOI / PMID:** yok (arama kaydi)
- **Tam metne erisildi mi:** hayir (tarama duzeyi) → TASLAK, iddia uretmez
- **Supplement okundu mu:** hayir (tek tek Fig/Suppl dogrulanmadi)
- **Kayit tarihi / kaydeden:** 2026-11-05 / T383 VA-170 worker
- **Not:** `resultType=core` ayni query'de 503 dondu; `resultType=lite` ayni query string ile 19 dondu. Kayit icin calisan lite URL esas alindi. Query string degistirilmedi.

## SINIFLANDIRMA

- **D kodu:** uygulanmaz (arama kaydi)
- **E kodu:** uygulanmaz
- **Ilgili katmanlar:** uygulanmaz
- **Hipotez karti / Rakip model:** yok (TASLAK taramada atama yok)
- **IKAME-TAVANI:** uygulandi — synonym/ikame terim eklenmedi, tavan = verilen string. `PFAS`, `trend`/`"time series"`, `obesity`/`BMI` disinda terimle genisletme yok.
- **EKLEMLI≠AYRI:** uygulandi — PFAS-trend ile obesity/BMI ayni Fig/Suppl icinde eklemli gorulmedikce joint sayilmaz. AyrI ayri gecen kayitlar joint sayilmadi.

## TASARIM (tarama)

- **Model sistemi:** Europe PMC REST `search`, `TITLE_ABS` alanlari, `pageSize=25`
- **n:** hitCount 19; taranan 19/19 (first-25 icinde tamam)
- **Süre:** tek seferlik trend-update taramasi
- **Maruziyet / mudahale:** yok (literatur taramasi)
- **Kontrol:** yok
- **Randomizasyon / Korleme:** uygulanmaz
- **Birincil sonlanim (onceden belirlenmis):** joint-count (PFAS trend + obesity/BMI ayni Fig/Suppl'de)
- **Olçum yontemi:** REST `hitCount` + `hasSuppl`/`hasPDF` bayraklari; abstract metni kanit disi
- **Kayit (K9):** uygulanmaz

## VERI (ilk-25 tarama — sayilar; yorum yok; abstract kanit degil)

| # | ID (source) | Yil | Baslik (kisaltilmis) | hasSuppl | hasPDF/open | Fig/Suppl joint dogrulandi mi |
|---|---|---|---|---|---|---|
| 1 | 41967749 MED | 2026 | PFAS and incident metabolic syndrome in midlife women (SWAN) | N | N | hayir (bakilmadi) |
| 2 | 40490542 MED/PMC12583146 | 2025 | Longitudinal and cross-sectional PFAS and kidney function | Y | Y | hayir (bakilmadi) |
| 3 | 39319151 MED/PMC11419868 | 2024 | Sex and obesity influence PFAS–lean body mass (NHANES 2011-2018) | Y | Y | hayir (bakilmadi) |
| 4 | 39260512 MED | 2024 | Metabolic changes associated with PFAS exposure in firefighters | N | N | hayir (bakilmadi) |
| 5 | 41023872 MED/PMC12482879 | 2025 | Estimating causal effects of exposure mixtures (method) | Y | Y | hayir (bakilmadi) |
| 6 | 37561199 MED | 2023 | Serum PFAS and growth/development in US adolescents | N | N | hayir (bakilmadi) |
| 7 | 38423340 MED | 2024 | Serum PFAS mixtures and lipid levels (Jinan) | N | N | hayir (bakilmadi) |
| 8 | 39195715 MED/PMC11359323 | 2024 | PFAS vs pregnancy/live birth numbers | Y | Y | hayir (bakilmadi) |
| 9 | 38377901 MED | 2024 | Liver cancer effect on PFAS accumulation/transport | N | N | hayir (bakilmadi) |
| 10 | 36965679 MED | 2023 | PFAS in early pregnancy, GDM risk (nested case-control) | N | N | hayir (bakilmadi) |
| 11 | 35399113 MED/PMC9177697 | 2022 | PFAS and incident diabetes in midlife women (SWAN) | Y | Y | hayir (bakilmadi) |
| 12 | PPR411409 PPR (preprint) | 2021 | Chlorinated PFESAs vs overweight/obesity (adults) | N | N | hayir (bakilmadi) |
| 13 | 34333293 MED/PMC8490287 | 2021 | Temporal trends of PFAS among adults with overweight/obesity (DPP+NHANES) | Y | Y | hayir (bakilmadi; baslikta ADAY) |
| 14 | 33984575 MED | 2021 | PFAS in early pregnancy, glucose homeostasis, GDM risk | N | N | hayir (bakilmadi) |
| 15 | 31931806 MED/PMC6958662 | 2020 | PFAS with blood lipids/apolipoproteins (POUNDS-lost) | Y | Y | hayir (bakilmadi) |
| 16 | 29758015 MED/PMC5982028 | 2018 | Determinants and Temporal Trends of PFAS in pregnant women (Hokkaido) | Y | Y | hayir (bakilmadi) |
| 17 | 36673742 MED/PMC9859396 | 2023 | Psychological First Aid e-Orientation (alakasiz — query noise) | N | Y | hayir (disi) |
| 18 | 30731307 MED | 2019 | PFAS and PCOS-related infertility | N | N | hayir (bakilmadi) |
| 19 | 27003842 MED | 2016 | PFAS in older male anglers in Wisconsin | N | N | hayir (bakilmadi) |

- **Dagilim olcusu:** uygulanmaz (tarama)
- **Baz deger (K8):** uygulanmaz
- **Doz-yanit (K4):** degerlendirilemedi (Fig okunmadi)
- **Zaman seyri:** degerlendirilemedi (Fig okunmadi)
- **Etki buyuklugu (standardize):** yok
- **Dropout / kayip veri:** uygulanmaz
- **Raporlanan ama tabloda olmayan / yalnizca figurden okunabilen veriler:** henuz Fig okunmadi → TASLAK sebebi

## VERIDEN CIKARDIGIMIZ (bizim yorumumuz)

- **Ne gosteriyor:** Ayni string ile 19 hit var; 19/19 listelendi. Basliga gore en guclu ADAY 1 kayit: `34333293` (overweight/obesity kohortunda PFAS temporal trends, Suppl=Y). Fig/Suppl dogrulanmadigi icin kanit sayilmadi.
- **Ne gostermiyor:** Trend + obesity/BMI eklemli Fig/Suppl kaniti gostermiyor (cunku bakilmadi). Abstract/title eslesmesi joint kanit degildir (EKLEMLI≠AYRI).
- **joint-count:** **0 (dogrulanmis)**; aday 1 (34333293, Fig-dogrulama bekliyor). 17 no'lu kayit topic-disi noise olarak joint-disi birakildi.
- **Nedensellik etiketi (K6):** degerlendirilemedi (Fig/Suppl yok) — GEREKLI/YETERLI/KATKILI/IZIN VERICI/KORELE atanamaz.
- **Ters nedensellik kontrolu (K7):** uygulanamadi; ayristirici veri yok (trend + BMI temporal sira Fig'de gorulmedi).
- **Insana ceviri mesafesi:** degerlendirilemedi (TASLAK).

## YAZAR IDDIASI (ayri tutulur, veri degildir)

- **Abstract/Discussion'da ne iddia ediliyor:** taranmadi — kural geregi abstractlar okunmadi/kayda alinmadi.
- **Veriyle uyumlu mu:** degerlendirilemedi.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** Fig/Suppl dogrulamasi yok; `resultType=core` 503 verdi, lite bayraklarla yetinildi; preprint (PPR411409) ve noise kayit (36673742) var.
- **Istatistik sorunlari:** degerlendirilemedi (Fig yok).
- **Finansman / cikar catismasi (K11):** taranmadi.
- **Tekrarlanabilirlik (K10):** bagimsiz tekrar yok (tarama kaydi).

## BAGLANTILAR

- **Bu calismanin destekledigi iddia(lar):** yok (TASLAK; iddia-defteri satir no verilmedi)
- **Bu calismanin zayiflattigi iddia(lar):** yok
- **Kaynak madenciliginden cikan, okunacak makaleler:** 34333293 Fig+Suppl oncelikli; sonra 39319151, 40490542, 29758015 (Fig/Suppl-only okuma gerekir)
- **Actigi veri acigi:** PFAS-trend × obesity/BMI eklemli Fig/Suppl dogrulamasi acik (Fig taramasi yapilmadi)
