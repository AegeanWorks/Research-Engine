# ÇALIŞMA KAYDI — VA-174 organotin zaman-serisi (T468 revival taraması)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` (bölümler birebir).
> **Kural K1:** VERİ bölümüne yalnızca Fig/Tab/supplement-düzeyi sayı girer; abstract cümlesi/sayısı veri değildir.
> Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer (bu kayıtta OKUNMADI — gerekçe aşağıda).

---

## KÜNYE

- **Başlık:** VA-174 organotin maruziyet ZAMAN SERİSİ — TBT-yasağı-sonrası insan/doku/çevre trendi taraması (T468 revival, birinci dalga)
- **Yazarlar / yıl / dergi:** — (tarama kaydı; tek çalışma değil)
- **DOI / PMID:** — (uygun YENİ birincil kayıt yok; aday PMID'ler VERİ tablosunda)
- **Tam metne erişildi mi:** hayır → kayıt **TASLAK**, iddia üretmez (adayların tümü kapalı-erişim; Fig/Tab doğrulanamadı)
- **Supplement okundu mu:** hayır (açılabilir supplement yok)
- **Kayıt tarihi / kaydeden:** 2026-11-07 / T468

## SINIFLANDIRMA

- **D kodu:** D0 (tarama kaydı; etki tahmini üretmez — GUIDELINE §3.1)
- **E kodu:** — · **Gerekçe:** kullanılan doz = yok (tarama izi) ; insanda ölçülen aralık = yok (Fig açılmadı) ; oran = hesaplanamaz (TASLAK)
- **İlgili katman(lar):** L2 (maruziyet-trendi / biyomonitoring) + L1 (insan-köprüsü yokluk-testi)
- **İlgili hipotez kartı/kartları:** H13 (VA-174; T258 mekanizma-omurgası yeniden okunmadı)
- **Rakip model bağlantısı:** yok (maruziyet-trend taraması; model testi değil)

## TASARIM

- **Model sistemi:** Europe PMC REST literatür taraması; insan-dokusu (kan/serum/yağ/plasenta/kordon/idrar) VEYA doku (seafood/balık-kas/karaciğer) VEYA çevre (sediman/imposex-doku) organotin düzeyi ≥2-zaman-noktalı serisi arandı (T468 operasyonel tanımı)
- **n:** taranan başlık/özet = Q1–Q6 toplam ilk-pencere ~190 kayıt (aşağıda sorgu-bazında); Fig/Tab düzeyinde okunan = 0 (tam-metin kapalı); üçlüyü (yasak-dışı + ≥2-nokta + Fig/Tab-doğrulanmış) taşıyan = **0**
- **Süre:** sorgu-filtresi PUB_YEAR:[2015 TO 2026]; aday seri-dönemleri 1991–2017 … 2012–2019 aralığında (başlık/özet düzeyi)
- **Maruziyet / müdahale:** yok (gözlemsel tarama; TBT-yasağı = tarihsel bağlam, müdahale değil)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok
- **Randomizasyon:** uygulanamaz · **Körleme:** katılımcı — / uygulayıcı — / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** matriks + yöntem + dönem + n dörtlüsünü Fig/Tab düzeyinde taşıyan, YASAK-18 dışı YENİ birincil zaman-serisi adayı var mı?
- **Ölçüm yöntemi:** Europe PMC REST `hitCount` + başlık/özet taraması + `isOpenAccess`/`inPMC`/`hasPDF` erişim bayrağı kontrolü; adaylarda Fig/Tab dörtlü kontrolü (tam-metin kapalı → tamamlanamadı)
- **Kayıt (registry) no ve protokol uyumu:** — (K9 uygulanamaz; tarama kaydı)

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3): uygulanamaz (tarama kaydı).
Hücre çalışması ise (§3.4): uygulanamaz (tarama kaydı).

- YASAK-PMID kontrolü (18 PMID; görev metnindeki "yukarıdaki 18 PMID" repo VA-174 omurga/tarama seti olarak yorumlandı, liste VERİ'de verbatim) + Europe PMC `EXT_ID` doğrulaması (kritik adaylarda hitCount=1, geri-çekme bayrağı YOK) + başlık-düzeyi ≥2-nokta eşleşme kontrolü + erişim-bayrağı (`isOpenAccess`/`inPMC`/`hasPDF`) kontrolü
- **UYGUNLUK KRİTERİ (önceden, T468):** (a) birincil ölçüm (derleme/preprint-metot-karşılaştırma sayılmaz), (b) ≥2 zaman noktası, (c) Fig/Tab-no (sayı Fig/Tab/supplement gövdesinden), (d) 2015–2026, (e) YASAK-18 dışı YENİ, (f) abstract yasak (tam-metin Fig/Tab şart)

## VERİ  ⟵ *sayılar buraya; yorum yok; abstract-taşınmadı (K1)*

### Sorgu izi (Europe PMC REST, 2026-11-07, `resultType=lite|core`)

| # | Sorgu (verbatim) | Dönen (hitCount) | Taranan | Fig-adayı |
|---|---|---|---|---|
| Q1 | `TITLE_ABS:(organotin AND trend) AND PUB_YEAR:[2015 TO 2026]` | **6** | ilk-6 (tümü) | 0 (tek-nokta/derleme/perspektif; trend-seri yok) |
| Q2 | `TITLE_ABS:(tributyltin AND ban) AND PUB_YEAR:[2015 TO 2026]` | **44** | ilk-25 | 5 tasarım-uygun (A1–A4,A6) ama tam-metin kapalı → Fig-doğrulanamaz |
| Q3 | `TITLE_ABS:(tributyltin AND seafood) AND PUB_YEAR:[2015 TO 2026]` | **15** | ilk-15 | 1 tasarım-uygun (A5) ama tam-metin kapalı → Fig-doğrulanamaz |
| Q4 | `TITLE:(imposex AND tributyltin) AND PUB_YEAR:[2015 TO 2026]` | **9** | ilk-9 (tümü) | 3 tasarım-uygun (A1,A2,A7) ama tam-metin kapalı → Fig-doğrulanamaz |
| Q5 | `TITLE:(butyltin) AND PUB_YEAR:[2015 TO 2026]` | **35** | ilk-25 | 3 tasarım-uygun (A3,A4,A7) ama tam-metin kapalı → Fig-doğrulanamaz |
| Q6 | `TITLE_ABS:(organotin AND "time trend") AND PUB_YEAR:[2015 TO 2026]` | **1** | 1 (tümü) | 0 (perspektif; birincil-seri değil — Koschorreck 2015 PMID 24770983) |
| Q-OA | `TITLE:(tributyltin) AND OPEN_ACCESS:Y AND PUB_YEAR:[2015 TO 2026]` | 64 | ilk-~60 başlık | 0 (tamamı deneysel toksikoloji; zaman-serisi yok) |

- Tekrar-üretim (örnek): `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(tributyltin%20AND%20ban)%20AND%20PUB_YEAR:[2015%20TO%202026]&format=json&pageSize=25&resultType=lite`

### YASAK-18 kontrolü (repo VA-174 omurga/tarama seti; bu kayda alınmadı)

`24388195 · 26398948 · 27621089 · 30458368 · 32835916 · 39299340 · 40179257 · 41666618 · 42191116 · 42637955 · 39147263 · 39502475 · 38630605 · 30497665 · 41931907 · 24899383 · 23520400 · 29763863`

- Aşağıdaki 7 aday bu 18 PMID'nin hiçbiriyle çakışmıyor (repo `grep` ile doğrulandı: `27345706|31437731|32319930|32738638|32753192|31426166` + `28986082|37517731|34171630` repo-dışı) → **kimlik-bazında YENİ**, ancak Fig-doğrulaması yok → VERİ'ye sayı girmedi.

### Aday eleme tablosu (tasarım-uygun × erişim-kilitli)

| Aday (PMID) | ≥2-nokta? (başlık/özet) | Matriks | Erişim bayrağı | Fig/Tab | Hüküm |
|---|---|---|---|---|---|
| A1 32738638 — Harrison 2020, N.Ireland imposex 2004–2017 | EVET (2004→2017 çok-yıllı) | gastropod-doku (ekolojik) | `isOpenAccess=N, inPMC=N, hasPDF=N` | açılmadı | ELENDİ (Fig-borcu) |
| A2 28986082 — Laranjeiro 2018, Portekiz 15-yıl imposex+TBT | EVET (on-beş-yıl) | gastropod-doku + TBT (ekolojik) | kapalı (RIA-depo erişilemedi) | açılmadı | ELENDİ (Fig-borcu) |
| A3 37517731 — Mil-Homens 2023, SW-Portekiz shelf sediman-koru temporal-trend (TBT/DBT/MBT) | EVET (kor-derinlik = zaman) | sediman (çevre) | `N/N/N` | açılmadı | ELENDİ (Fig-borcu) |
| A4 31437731 — Jokšas 2019, Klaipėda 9-yıl butiltin | EVET (9-yıl) | sediman (çevre) | `N/N/N` | açılmadı | ELENDİ (Fig-borcu) |
| A5 27345706 — Filipkowska 2016, Polonya-Baltık balık kas/karaciğer "ban başarılı mı?" | EVET-iddialı (başlık sorusu; dönem-karşılaştırmalı) | balık-doku (seafood-decline teması) | `N/N/N` | açılmadı | ELENDİ (Fig-borcu) |
| A6 32753192 — Wells 2020, Perth çeyrek-yüzyıl recovery | EVET (~25-yıl) | gastropod (ekolojik) | `N/N/N` | açılmadı | ELENDİ (Fig-borcu) |
| A7 34171630 — Gomes 2021, Cabo Verde 2012 vs 2019 doku-butiltin | EVET (2-nokta) | whelk-doku (çevre) | `N/N/N` | açılmadı | ELENDİ (Fig-borcu) |
| B1 27533729 — Zeidan 2017, Bahia tek-yaz 2014 (n=330, 8-nokta) | HAYIR (tek-zaman) | gastropod (ekolojik) | OA-değil (EPMC bayrağı) | — | ELENDİ (tasarım) |
| B2 PPR414334 — Ahkola 2021 preprint, Finlandiya-göl 2-yıl BTC izleme | kısmi (2-yıl ama metot-karşılaştırma; ban-trendi yok; hakemsiz) | yüzey-suyu (çevre) | açık (CC-BY) | — | ELENDİ (birincil-trend değil) |

- **Dağılım ölçüsü:** yok (Fig verisi yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** verilemedi — K8 karşılanamadı, D0 tavanı korunur
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** kurulamadı (Fig-doğrulanmış seri yok)
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** tarama-kapsama: ilk-pencere başlık/özet izi; kapalı tam-metinler kapsam-dışı (TEK-aile kuralı gereği ek-sorgu açılmadı)
- **Raporlanan ama tabloda olmayan / yalnızca abstractta kalan sayılar (K1 gereği tablo-dışı iz):** A7-özetinde 2019 VDSI 0–4.0 / RPL %0–84.4 / %I %0–100 / %S %0–5.1 ve TBT-maks ≈30 ng Sn/g dw + "2012'ye benzer" cümlesi — **abstract-sayısıdır, VERİ'ye girmedi** (K1)
- **Uygun YENİ birincil kayıt (yasak-dışı + ≥2-nokta + Fig/Tab-doğrulanmış):** **0 (sıfır)** → **YENİ-YOK**

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** 2015–2026 Europe PMC penceresinde TBT-yasağı-sonrası organotin zaman-serisi **tasarım-bazında MEVCUTTUR** (7 kapalı-erişim aday: 2…25-yıllık ekolojik/doku/sediman serileri) ama **Fig-düzeyinde DOĞRULANABİLİR YENİ kayıt YOKTUR** (tamamı abonelik-kilitli; abstract-sayıları K1 gereği VERİ sayılmaz). Açık-erişimde zaman-serisi tasarımı taşıyan birincil kayıt bu izde bulunamadı (Q-OA 64 başlığın tamamı deneysel).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) hitCount'lar (44/15/35/9) "trend-kanıtı" DEĞİLDİR (çoğunluk tek-nokta/toksikoloji + TBT-kısaltma gürültüsü); (ii) A7-özetindeki "2012'ye benzer" cümlesi Fig-kanıtı DEĞİLDİR (abstract yasak); (iii) ekolojik düşüş/kalıcılık (A1–A7 başlıkları) insan-maruziyet düşüşü DEMEK DEĞİLDİR (vekil-tavanı; insan-dokusu ≥2-nokta serisi bu izde de yok); (iv) 0-uygun, yokluk-kanıtı DEĞİLDİR (erişim-kilitli adaylar yeniden-denetime açıktır).
- **Nedensellik etiketi (K6):** değerlendirilemez · **Gerekçe:** Fig/Tab düzeyinde maruziyet-öncelikli eşleşme yok (erişim kilidi)
- **Ters nedensellik kontrolü (K7):** uygulanamaz — veri yok
- **İnsana çeviri mesafesi:** kurulamaz — insan-dokusu ≥2-nokta organotin serisi bu izde de gösterilmedi (önceki VA-174 taramalarıyla tutarlı: va174-tbt-seri-biyomonitoring "bulunamadı" hükmü korunur)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** OKUNMADI (kural: abstract asla veri/iddia kaynağı değildir; kapalı tam-metinler açılmadı)
- **Veriyle uyumlu mu:** değerlendirilemez · **Fark nerede:** Fig/supplement doğrulanmadı

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** (1) `TITLE_ABS`/`TITLE` sorguları tam-metinde geçen serileri kaçırır (başlık-dışı Fig'ler bu izde yakalanamaz); (2) 7 tasarım-uygun adayın tamamı kapalı-erişim → Fig-borcu; (3) B2-preprint hakemsiz + ban-trendi taşımaz; (4) "yukarıdaki 18 PMID" görev-bağlamı repo VA-174 seti olarak yorumlandı (liste VERİ'de verbatim) — yorum-farkı varsa kayıt revize edilir.
- **İstatistik sorunları:** Fig yokluğunda CI/p/etki verilemez; hitCount'lar kanıt-sayısı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (Fig-dışı; TASLAK tavanı)
- **Tekrarlanabilirlik (K10):** sorgu dizeleri + tekrar-üretim URL + hitCount + tarih (2026-11-07) yukarıda verbatim; Europe PMC REST ile yeniden çalıştırılabilir. Geri-çekme taraması: kritik aday çekirdek-kayıtlarında `retraction` pubType işareti görülmedi (core-meta düzeyi).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** YOK (TASLAK tarama; YENİ-YOK; iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (yokluk-hükmü değil, erişim-kilitli Fig-borcu)
- **Kaynak madenciliğinden çıkan, okunacak makaleler (Fig-borcu; kurumsal-erişimde öncelik sırasıyla):** A5 27345706 (balık-doku × ban-başarısı — seafood-decline temasına en yakın) · A1 32738638 (2004–2017 en uzun kesintisiz seri) · A3 37517731 (sediman-koru temporal-trend, TBT/DBT/MBT paneli) · A2 28986082 (15-yıl Portekiz) · A4 31437731 (9-yıl liman) · A6 32753192 (çeyrek-yüzyıl recovery) · A7 34171630 (2012 vs 2019 doku)
- **Açtığı veri açığı:** yasak-dışı, açık-erişimli, Fig-düzeyinde organotin zaman-serisi (insan/doku/çevre) + TBT-yasağı-sonrası düşüş/kalıcılık eğrisi hâlâ VA-174'te boş; insan-dokusu ≥2-nokta serisi bu izde de gösterilmedi.

---

- **Birim:** tarama kaydı (doğrudan Fig yok) · **Evren:** Europe PMC 2015–2026 başlık/özet + erişim-bayrağı · **Dönüm:** tasarım-uygun 7 / Fig-doğrulanmış YENİ 0 → **YENİ-YOK**
- **Arama damgası:** Q1–Q6 + Q-OA yukarıda verbatim, 2026-11-07 · **Statü:** TASLAK (Fig-borcu; K6 değerlendirilemez)
