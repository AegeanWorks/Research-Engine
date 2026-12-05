# VA-194 ÇÖZÜM-3 GÜNCELLEME — 2024-2026 plateau measurement validation taraması (T379)

> **TASLAK** — yalnızca API metadata (başlık/künye) tarandı; Fig/Supplement okunmadı → iddia üretmez.
> Kapsam: tam olarak TEK arama dizesi (T379 VA-194 AJAR-resolution-3).
> Kurallar: figures+supplements only · ÖLÇÜM-TAVANI + YÖN-TAVANI uygulandı.
> Ledger/Z/sentez/iddia/INDEX'e dokunulmadı.

---

## KÜNYE
- **Kayıt türü:** arama-güncelleme kaydı (tek çalışma kaydı değil; şablon `99_SABLONLAR/calisma-kaydi.md` üzerine kurulu)
- **Arama dizesi (verbatim, TEK):** `TITLE_ABS:((plateau OR "weight regain") AND TITLE_ABS:(2024 OR 2025 OR 2026) AND TITLE_ABS:(measurement OR validation OR scale))`
- **REST URL:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:((plateau%20OR%20%22weight%20regain%22)%20AND%20TITLE_ABS:(2024%20OR%202025%20OR%202026)%20AND%20TITLE_ABS:(measurement%20OR%20validation%20OR%20scale))&format=json&pageSize=25&resultType=core`
- **hitCount:** 159
- **Taranan:** ilk-25 (API dönüş sırası, `pageSize=25`)
- **Kayıt tarihi / sorgu tarihi (UTC):** 2026-11-05
- **Tam metne erişildi mi:** hayır (yalnızca başlık/metadata tarandı → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Fig okundu mu:** hayır (hiçbir adayda Fig/Supplement açılmadı)

## SINIFLANDIRMA
- **D kodu:** uygulanamaz (arama kaydı; tek maruziyet yok) — GUIDELINE §3.1'e göre kodlanmadı
- **E kodu:** uygulanamaz · **Gerekçe:** kullanılan doz = — ; insanda ölçülen aralık = — ; oran = —
- **İlgili katman(lar):** belirtilmedi (VA-194 çözüm-3 güncelleme taraması)
- **İlgili hipotez kartı/kartları:** yok (TASLAK tarama iddia bağlamaz)
- **Rakip model bağlantısı:** yok

## TASARIM
- **Model sistemi:** literatür taraması (Europe PMC REST, `resultType=core`); insan popülasyonu yok (kayıt düzeyi)
- **n:** toplam hit 159 ; taranan 25 ; **biyolojik replikat** — / teknik replikat —
- **Süre:** —
- **Maruziyet / müdahale:** — (tarama kaydı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** —
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı — / uygulayıcı — / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** Fig düzeyinde plateau / weight-regain ölçüm-validasyon güncellemesi var mı? (evet/hayır)
- **Ölçüm yöntemi:** — (Fig okunmadı)
- **Kayıt (registry) no ve protokol uyumu:** — (K9 uygulanamaz)

### Tasarım kontrol listesi
- Hayvan/hücre kontrol listesi uygulanamaz (arama kaydı).

### Tavan kuralları (bu kayda nasıl uygulandı)
- **ÖLÇÜM-TAVANI:** yalnızca Fig/Supplement'te doğrulanmış ölçüm-validasyon (scale validasyonu, ölçüm yöntemi Fig'i, kalibrasyon/tekrarlanabilirlik Fig'i) `update-found=EVET` sayılır. Başlık/abstract eşleşmesi, derleme sentezi, atıf sayısı veya hitCount etki büyüklüğü değildir. Fig açılmadan hiçbir sayısal değer yazılmadı.
- **YÖN-TAVANI:** kesitsel ilişkiden yön/nedensel iddia çıkarılamaz; temporal Fig kanıtı olmadan yön tavanı KORELE'de kalır.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| # | PMID | Yıl / Dergi | Başlık (kısa) | Eleme (Fig açılmadan, metadata) |
|---|---|---|---|---|
| 1 | 42766540 | 2026 / PLoS One | Ecological risk plateau wetland (migratory bird feces) | Konu-dışı (ekolojik plato = sulak alan); obezite ölçüm Fig yok → hariç |
| 2 | — (preprint) | 2026 / preprint RS | Loess-mudstone landslide Qinghai + remote sensing | Konu-dışı (jeolojik plato); obezite yok → hariç |
| 3 | 42534203 | 2026 / Cureus | Post-cessation Weight Regain After Weight Management Medications: SR + Meta-Analysis | Derleme-sentez (SR/MA); yeni birincil ölçüm-validasyon Fig yok → hariç (Fig açılmadı) |
| 4 | — (preprint) | 2026 / preprint | Cost Homogenization Plateau Laparoscopic Cholecystectomy | Konu-dışı (cerrahi maliyet "plato"); obezite ölçüm yok → hariç |
| 5 | 42760893 | 2026 / J Small Anim Pract | Tibial plateau levelling osteotomy dogs | Konu-dışı (tibial plato, veteriner ortopedi) → hariç |
| 6 | 42889061 | 2026 / Front Neurol | Parkinson mortality 1999-2025 + projections 2030 | Konu-dışı; yıl-sayısı false-positive ("2025", "2030") → hariç |
| 7 | — (preprint) | 2026 / preprint | Orbital Baseline as Measurement Instrument: CO2 forcing | Konu-dışı (iklim ölçümü); obezite yok → hariç |
| 8 | 42141019 | 2026 / Sci Data | Yarlung Zangbo Tibetan Plateau hydromet dataset 1961-2024 | Konu-dışı (coğrafi plato + yıl-sayısı); obezite yok → hariç |
| 9 | 42442797 | 2026 / Clin Respir J | Chest CT body composition COPD 90-day outcomes | Obezite-dışı sonlanım (COPD); plateau/regain ölçüm Fig yok → hariç |
| 10 | 42950426 | 2026 / JAVMA | Tibial plateau angle screws dogs | Konu-dışı (tibial plato) → hariç |
| 11 | — (preprint) | 2026 / preprint | Work Engagement Specialist Nurses | Konu-dışı; sayı false-positive → hariç |
| 12 | 42636450 | 2026 / Ann Intern Med | Adult Overweight/Obesity Management: VA/DoD Guidelines 2025 | Kılavuz güncellemesi; yeni birincil ölçüm-validasyon Fig yok → hariç |
| 13 | — | 2026 / Plant Ecol | Brocken tree limit: treeline/summit syndrome | Konu-dışı (ekoloji) → hariç |
| 14 | 42510991 | 2026 / Animals | Tibial Plateau Angle TPLO small-breed dogs | Konu-dışı (tibial plato) → hariç |
| 15 | 42925499 | 2026 / Curr Protoc | Single-Molecule Force/Fluorescence DNA-intercalator | Konu-dışı (ölçüm = optik cımbız; obezite yok) → hariç |
| 16 | 42375645 | 2026 / Environ Sci Ecotech | Qinghai-Xizang Plateau lakes sediment metals | Konu-dışı (coğrafi plato) → hariç |
| 17 | 42769131 | 2026 / Front Med | Perifracture index tibial plateau fractures | Konu-dışı (tibial plato kırığı) → hariç |
| 18 | — (preprint) | 2026 / preprint | Cropland vegetation Loess Plateau | Konu-dışı (coğrafi plato) → hariç |
| 19 | 42569852 | 2026 / Compr Rev Food Sci | High-Pressure Homogenization food processing | Konu-dışı ("homogenization" ≠ ölçüm-validasyon) → hariç |
| 20 | 42413145 | 2026 / J Mech Behav Biomed | Finite element tibial plateau fractures SR | Konu-dışı (tibial plato) → hariç |
| 21 | 42019934 | 2026 / Int J Sports Physiol | Weightlifting performances Masters 2000-2025 | Konu-dışı (spor performansı + yıl-sayısı); plato ölçüm Fig yok → hariç |
| 22 | — | 2025 / Int J Appl Earth Obs | FVC validation Qinghai-Tibetan Plateau grasslands | Konu-dışı (uydu validasyonu, coğrafi plato) → hariç |
| 23 | 42651426 | 2026 / Healthcare | Smartphone Screen Time, Sleep, Headache | Konu-dışı ("scale" = ekran-zaman anketi; obezite/plato yok) → hariç |
| 24 | 42896997 | 2026 / Zhongguo Xiu Fu | Tibial plateau fracture tiny fragments (Çince) | Konu-dışı (tibial plato) → hariç |
| 25 | — (preprint) | 2026 / preprint | Rainfall pollution pulses Erhai Lake monitoring | Konu-dışı (çevresel izleme); obezite yok → hariç |

- **Dağılım ölçüsü:** — (Fig okunmadı)
- **Baz değer (baseline) ve mutlak ölçek:** — (K8 uygulanamaz; Fig yok)
- **Doz–yanıt (K4):** kaç doz seviyesi — ; monotonik mi — ; eğrinin şekli —
- **Zaman seyri:** —
- **Etki büyüklüğü (standardize):** —
- **Dropout / kayıp veri:** — % ; nasıl ele alınmış —
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (Fig açılmadı)
- **Özet sayılar:** hitCount 159; taranan 25; taranmayan 134 (26–159, ilk-25 dışı); Fig düzeyinde doğrulanmış plateau / weight-regain ölçüm-validasyon güncellemesi **0**

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** verilen TEK dizeyle 159 hit döndü; ilk-25 metadata taramasında Fig düzeyinde doğrulanmış ölçüm-validasyon güncellemesi YOK. Tek weight-regain başlığı (#3) derleme-sentez (SR/MA), yeni Fig ölçümü değil.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** başlık/abstract eşleşmesi Fig kanıtı değildir; tibial plato / Tibet-Qinghai plato / yıl-sayısı (2024/2025/2030) eşleşmeleri false-positive'dir; derleme/kılavuz güncelleme sayılmaz.
- **update-found?:** **HAYIR (Fig düzeyi)** — figures+supplements only kuralı gereği abstract bulgusu EVET tetiklemez.
- **Nedensellik etiketi (K6):** KORELE (tavan) · **Gerekçe:** doğrulanmış Fig ölçümü yok; ÖLÇÜM-TAVANI aşılamadı, YÖN-TAVANI gereği yön iddiası kurulamaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil ; ayrıştırıcı veri var mı: hayır (Fig yok).
- **İnsana çeviri mesafesi:** değerlendirilemedi (Fig yok).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** — (tarama kaydı; tek yazar iddiası yok; abstract okunmadı)
- **Veriyle uyumlu mu:** — · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** yalnızca metadata taraması; iç içe `TITLE_ABS` sözdizimi + `plateau` terimi çok false-positive üretir (tibial plato ×7, Tibet/Qinghai/Loess plato ×5, yıl-sayısı eşleşmesi). Tek dizgi kuralı gereği daraltma yapılmadı.
- **İstatistik sorunları:** yok (tahmin çıkarılmadı; n<5 vb. değerlendirilmedi).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok ; etki büyüklüğü tekrarda —.
- **Durum:** **TASLAK** — Fig/Supplement doğrulanmadan iddia/sentez girişi yapılmaz.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK tarama iddia bağlamaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (Fig aşamasına geçen aday yok; #3 yalnızca Fig ekibi isterse SR/MA referans-listesi için aday, bu kayıtta açılmadı)
- **Açtığı veri açığı:** yok (yeni Fig kanıtı yok)
