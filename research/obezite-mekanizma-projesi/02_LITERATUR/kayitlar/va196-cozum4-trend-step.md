# ÇALIŞMA KAYDI — VA-196 cozum4 trend-step (tarama kaydı, gather-only)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md`
> Kural: figür+supplement yalnızca; abstract asla veri değildir.
> R1-TAVANI + KESIT-AYRIMI: T359/T360/T374 kesitleri TEKRAR-YOK (bu kayıt okunmadı, alıntılanmadı). İddia üretilmez.

---

## KÜNYE
- **Başlık:** VA-196 cozum4 trend-step — STEP 4 / STEP-1 / NWCR × regain/plateau × obesity trend taraması (Europe PMC, ilk-25 ekran, joint-count Fig-dogrulamalı)
- **Yazarlar / yıl / dergi:** tarama kaydı (tek çalışma değil); Europe PMC REST 2026-11-05
- **DOI / PMID:** yok (tarama kaydı; adayların DOI/PMID'leri VERİ tablosunda)
- **Tam metne erişildi mi:** kısmen (2 PMC fullTextXML yoklandı: PMC9542252, PMC8089318; diğer 5 adayda bu turda full-text Fig yoklaması YOK → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** PMC9542252 için media/supplement varlığı yoklandı (MEDIA 2, SUPPLEMENT_MENTIONS 33; içerik açılmadı — sayı çıkarılmadı); diğerlerinde hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / swarm worker T388 VA-196 AJAR-resolution-4

## SINIFLANDIRMA
- **D kodu:** D0 (tarama kaydı; tek çalışma sınıflaması yok)
- **E kodu:** yok · **Gerekçe:** kullanılan doz = — ; insanda ölçülen aralık = — ; oran = — kat
- **İlgili katman(lar):** L-kodu yok (gather-only; katman ataması yapılmadı)
- **İlgili hipotez kartı/kartları:** H yok (hipotez eşlemesi yapılmadı)
- **Rakip model bağlantısı:** yok

## TASARIM
- **Model sistemi:** Europe PMC REST `search` (resultType=core, pageSize=25); exactly ONE search string (verbatim):
  - `TITLE_ABS:(("STEP 4" OR "STEP-1" OR NWCR) AND TITLE_ABS:(regain OR plateau) AND TITLE_ABS:(obesity))`
- **n:** hitCount=7; RETURNED=7 (ilk-25 ekran = evrenin tamamı); bu turda Fig yoklaması yapılan=2
- **Süre:** tek sorgu 2026-11-05 (retry dahil; ilk denemede HTTP 503, ikinci denemede 200)
- **Maruziyet / müdahale:** yok (literatür taraması)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** joint-count (Fig-verified only): sorgudaki üç bloğu (STEP 4/STEP-1/NWCR + regain/plateau + obesity) figür/supplement düzeyinde birlikte doğrulayan kayıt sayısı
- **Ölçüm yöntemi:** Europe PMC JSON (hitCount/resultList) + PMC fullTextXML `<fig>`/`<table-wrap>`/`<media>` sayımı; abstract metni veri olarak kullanılmadı
- **Kayıt (registry) no ve protokol uyumu:** yok

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] uygulanamaz (tarama kaydı)

Hücre çalışması ise (§3.4):
- [ ] uygulanamaz (tarama kaydı)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| # | PMID / PMCID | Başlık (kısaltılmış) | Yıl | inPMC | Fig/Supp yoklaması (bu tur) | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| 1 | 42941232 / PMC13707256 | Weight Regain After Discontinuation of GLP-1 and GIP/GLP-1 RA: A Systematic Review | 2026 | Y | yoklandı-hayır (bu turda Fig açılmadı) | — (TASLAK) |
| 2 | 42060800 / PMC (Y) | Semaglutide in obesity and T2D: review of STEP 1-5 | 2026 | Y | yoklandı-hayır | — (TASLAK) |
| 3 | 41909366 / PMC (Y) | Weight Regain After GLP-1-Based Therapy Discontinuation: Failure, Physiology, or Follow-Up Gap | 2026 | Y | yoklandı-hayır | — (TASLAK) |
| 4 | 40515833 / — | Progress and challenges in obesity pharmacotherapy: semaglutide as milestone | 2025 | N | Fig-YOK (PMC yok) | — (TASLAK) |
| 5 | 36525677 / — | Semaglutide 2.4-mg injection as novel approach for chronic weight management | 2022 | N | Fig-YOK (PMC yok) | — (TASLAK) |
| 6 | 35441470 / PMC9542252 | Weight regain and cardiometabolic effects after withdrawal of semaglutide: The STEP 1 trial extension | 2022 | Y | yoklandı-evet: FIGCOUNT=3, TABLEWRAPCOUNT=2, MEDIA_HREFS=2, SUPPLEMENT_MENTIONS=33 | Fig 1A/1B/1C/1D + Tab 2/S1/S3/S4 (body atıflı; caption örn. Fig-0002/0003 doğrulandı) |
| 7 | — / PMC8089318 | Weight Loss Maintenance With Once-Weekly Semaglutide 2.4 MG ... (STEP 4) [trial kaydı] | 2021 | Y | yoklandı-evet: FIGCOUNT=0, MEDIA=0, SUPPLEMENT=0, LEN=10840 | Fig-YOK (kayıt metni; Fig doğrulaması YOK) |

- **Dağılım ölçüsü:** uygulanamaz (tarama kaydı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) uygulanamaz
- **Doz–yanıt (K4):** kaç doz seviyesi — ; monotonik mi — ; eğrinin şekli —
- **Zaman seyri:** —
- **Etki büyüklüğü (standardize):** hesaplanmadı (gather-only)
- **Dropout / kayıp veri:** uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (bu turda figürden sayı okunmadı; aşağıdaki joint-count yalnızca atıf-düzeyi Fig/Tab eşleşmesine dayanır, değer çıkarımı yapılmadı)
- **Joint-count (Fig-verified only):** 1 / 7 — yalnızca #6 (PMC9542252) figür+tablo atıflı joint eşleşme verdi (STEP-1 extension: Fig 1A/1B/1C/1D + Tab 2/S1/S3/S4). #7 (PMC8089318) Fig-YOK. #1–#5 bu turda Fig yoklaması yapılmadığı için TASLAK sayıldı, joint-pozitif sayılmadı. Abstract eşleşmesi joint-count'a dahil edilmedi.
- **R1-TAVANI:** uygulandı — oran/etki/idda yok; yalnızca tarama sayımı.
- **KESIT-AYRIMI (T359/T360/T374 TEKRAR-YOK):** bu kayıt T359/T360/T374 kesitlerini okumadı ve içermez; kesit ID'si `va196-cozum4-trend-step` yenidir; önceki `va196-cozum3-trend-step` dosyasına dokunulmadı/okunmadı.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Europe PMC'de verilen sorgu 7 kayıt döndürdü (ilk-25 = tamamı). Bu turda Fig-verified joint-count=1 (STEP-1 extension).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Abstract eşleşmesi Fig doğrulaması yerine geçmez; 7/7 title-abs eşleşmesi joint-kanıt sayılmaz. STEP 4 trial kaydı (PMC8089318) Fig içermez.
- **Nedensellik etiketi (K6):** yok · **Gerekçe:** gather-only tarama.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil; ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** değerlendirilmedi.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** okunmadı/kaydedilmedi (figür+supplement yalnızca kuralı; abstract veri değildir).
- **Veriyle uyumlu mu:** değerlendirilemez (TASLAK) · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ilk sorgu denemesinde HTTP 503 alındı; retry ile 200 alındı. Sorgudaki iç-içe `TITLE_ABS:(... AND TITLE_ABS:... )` yapısı Europe PMC tarafından 7 hit ile yanıtlandı; sözdizimi daraltıcı olabilir — genişletme yapılmadı (tek sorgu kuralı).
- **İstatistik sorunları:** Fig-verified joint-count bu turda 2/7 PMC'de yoklandı; 5 kayıtta Fig durumu bilinmiyor (TASLAK). Çoklu karşılaştırma/alt grup değerlendirmesi yapılmadı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı.
- **Tekrarlanabilirlik (K10):** sorgu URL'si tekrarlanabilir (hitCount=7, pageSize=25, resultType=core); bağımsız tekrar yok.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (gather-only; iddia-defteri satır no verilmedi)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** PMC9542252 full-text Fig 1 + Tab S1/S3/S4 ve supplement 2 dosya (ileride Fig-değer okuması için); PMC13707256 Fig yoklaması (yapılmadı)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı) — yeni satır açılmadı (INDEX/ledger/Z'ye dokunulmadı)
