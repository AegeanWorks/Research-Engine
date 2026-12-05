# VA197 ÇÖZÜM-3 TREND İKİZ — TWIN TREND UPDATE (T375/T360/T359-DIŞI) — TASLAK

> Round: T382 VA-197 AJAR-resolution-3 · twin trend update
> Kural: figures+supplements only, never abstracts. Abstracttan veri alınmadı.
> Ölçütler: ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI + KESİT-AYRIMI-İKİZ-3 uygulandı.
> Durum: **TASLAK** (REST hitCount doğrulandı, Fig ölçümü doğrulanmadı — Fig yok)

---

## ARAMA KÜNYESİ (tek arama — exactly ONE search string)

- **Arama dizesi (değiştirilmeden):**
  `TITLE_ABS:(("STEP 4" OR "STEP-1" OR NWCR) AND TITLE_ABS:(regain OR plateau) AND TITLE_ABS:(obesity))`
- **Kaynak:** Europe PMC REST (search)
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22STEP%204%22%20OR%20%22STEP-1%22%20OR%20NWCR%29%20AND%20TITLE_ABS%3A%28regain%20OR%20plateau%29%20AND%20TITLE_ABS%3A%28obesity%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** 7 (curl.exe 200, 2026-11-05; webfetch aynı tekil sorguda geçici 503 verdi, ek sorgu çalıştırılmadı)
- **Tarih:** 2026-11-05 (UTC)
- **REST yanıt özeti:** `{"version":"6.9","hitCount":7,"pageSize":25}` — resultList 7 kayıt döndü; request.queryString yukarıdaki arama dizesiyle birebir eşleşti.
- **Tam metne erişildi mi:** hayır (bu kayıtta Fig/supplement açılmadı → yalnızca arama kaydı, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / literature-swarm-T382-VA197-cozum3
- **Kapsam dışı (KESİT-AYRIMI-İKİZ-3):** T375, T360 ve T359 kesitleri bu ikiz kayda dahil edilmedi; omurga va197 / T375 / T360 / T359 kayıtları yeniden okunmadı.

---

## SINIFLANDIRMA

- **D kodu:** belirlenemedi (Fig yok)
- **E kodu:** belirlenemedi
- **İlgili katman(lar):** belirlenemedi
- **İlgili hipotez kartı/kartları:** yok (gather-only; iddia-defteri/ledger/synthesis/INDEX'e dokunulmadı)
- **Rakip model bağlantısı:** yok

## TASARIM

- **Model sistemi:** arama kaydı — uygulanamaz
- **n:** 0 (Fig-ölçümü doğrulanmış n yok; taranan first-25 = 7/7 başlık-dışı tarama)
- **Süre:** —
- **Maruziyet / müdahale:** —
- **Kontrol grubu:** —
- **Randomizasyon / Körleme:** —
- **Birincil sonlanım:** —
- **Ölçüm yöntemi:** ÖLÇÜM-TAVANI: yalnızca Fig/Tab + supplement ölçümleri geçerli; abstract cümlesi ölçüm sayılmaz — bu kayıtta Fig ölçümü yok.
- **Kayıt no / protokol uyumu (K9):** —

---

## VERİ ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (yok — Fig doğrulanmadı) | — | — | — | — | — | — |

- **Dağılım ölçüsü:** belirlenemedi
- **Baz değer (baseline) ve mutlak ölçek (K8):** belirlenemedi
- **Doz–yanıt (K4):** —
- **Zaman seyri:** —
- **Etki büyüklüğü (standardize):** —
- **Dropout / kayıp veri:** —
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (Fig açılmadı)

### İlk-25 tarama (first-25 screen)

- **Hedef:** first-25 kaydın başlık + REST bayrakları (hasSuppl/hasPDF/inPMC) taraması; abstracttan veri alınmadı, Fig açılmadı.
- **Taranan:** 7/7 (hitCount=7, pageSize=25 → first-25 = tüm sonuç).
- **Dahil edilen Fig-verili çalışma:** 0 (hiçbir kayıtta Fig/supplement ölçümü doğrulanmadı).
- **Dışlanan (ölçüm-dışı bırakılan):** 7/7 — gerekçe: Fig doğrulanmadan ÖLÇÜM-TAVANI aşılamaz; abstractlar kural gereği tarama-dışı.
- **Liste (başlık + yıl + bayrak; veri değildir):**
  1. Weight Regain After Discontinuation of GLP-1 and GIP/GLP-1 Receptor Agonists: A Systematic Review. (2026, doi:10.3390/metabo16100757) — hasSuppl=N, hasPDF=Y, inPMC=Y → Fig doğrulanmadı, dışlandı.
  2. Semaglutide in obesity and type 2 diabetes: A review of clinical trial evidence from 1 to 5 semaglutide treatment effect in people with obesity program. (2026, doi:10.4103/ijp.ijp_686_25) — hasSuppl=N, hasPDF=N, inPMC=Y → Fig doğrulanmadı, dışlandı.
  3. Weight Regain After GLP-1-Based Therapy Discontinuation: Failure, Physiology, or Follow-Up Gap. (2026, doi:10.7759/cureus.104259) — hasSuppl=N, hasPDF=Y, inPMC=Y → Fig doğrulanmadı, dışlandı.
  4. Progress and challenges in obesity pharmacotherapy: semaglutide as a milestone. (2025, doi:10.1007/s00210-025-04319-0) — hasSuppl=N, hasPDF=N, inPMC=N → Fig doğrulanmadı, dışlandı.
  5. Semaglutide 2.4-mg injection as a novel approach for chronic weight management. (2022, doi:10.37765/ajmc.2022.89293) — hasSuppl=N, hasPDF=N, inPMC=N → Fig doğrulanmadı, dışlandı.
  6. Weight regain and cardiometabolic effects after withdrawal of semaglutide: The STEP 1 trial extension. (2022, doi:10.1111/dom.14725) — hasSuppl=Y, hasPDF=Y, inPMC=Y → supplement mevcut görünüyor ancak açılmadı; Fig doğrulanmadı, dışlandı (aday, Fig bekliyor).
  7. Weight Loss Maintenance With Once-Weekly Semaglutide 2.4 MG in Adults With Overweight or Obesity Reaching Maintenance Dose (STEP 4) (2021, J Endocr Soc Suppl, Abstract kaydı) — hasSuppl=N, hasPDF=Y, inPMC=Y → Fig doğrulanmadı, dışlandı.
- **Not:** Abstractlar kural gereği sayım-dışı bırakıldı; abstracttan sayım yapılmadı. 6 no'lu kayıt supplement-adayı olarak işaretlendi ancak açılmadığı için ölçüme girmedi.

### Eklemli sayım (EKLEMLİ≠AYRI)

- **joint-count (eklemli):** 0 (TASLAK — Fig doğrulanmadı)
- **Ayrı sayım:** bu kayda yazılmadı (EKLEMLİ≠AYRI: eklemli ve ayrı sayımlar karıştırılmadı)
- **Gerekçe:** Fig doğrulanmadan eklemli sayım üretilemez; ÖLÇÜM-TAVANI aşılmadı.

---

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** hiçbir şey (doğrulanmış Fig verisi yok).
- **Ne göstermiyor:** regain/plateau/obesity kesişiminde STEP 4 / STEP-1 / NWCR trendi hakkında Fig-temelli sonuç üretilemez.
- **Nedensellik etiketi (K6):** belirlenemedi (Fig yok) · **Gerekçe:** K6 yalnızca Fig/Tab ölçümüne verilir.
- **Ters nedensellik kontrolü (K7):** uygulanabilirliği belirlenemedi; ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** değerlendirilemedi.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** alınmadı (kural: never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemedi.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** Fig/supplement açılmadı — 6 no'lu STEP 1 extension supplement-adayı bekliyor; webfetch geçici 503 verdi (curl.exe 200 ile doğrulandı).
- **İstatistik sorunları:** yok (veri yok).
- **Finansman / çıkar çatışması (K11):** —
- **Tekrarlanabilirlik (K10):** yok.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (gather-only)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (Fig açılmadan madencilik yapılmadı; yalnızca 6 no'lu kayıt Fig-adayı olarak not edildi)
- **Açtığı veri açığı:** 7 kaydın Fig/supplement ölçüm doğrulaması bekliyor (T375/T360/T359 dışı, tekil sorgu korunarak).
