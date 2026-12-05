# ÇALIŞMA KAYDI — va192-cozum3-trio-tekrar (T377 VA-192 AJAR-resolution-3) — TASLAK

> **Durum: TASLAK** — tam-metin Fig/Supplement doğrulaması YAPILMADI; yalnızca Europe PMC REST başlık/özet taraması. Fig-seviyesi tekrar iddiası üretmez.
> **Tek sorgu (exactly ONE search string):** `(maternal AND TITLE_ABS:(offspring) AND TITLE_ABS:(obesity) AND TITLE_ABS:(sibling OR "paternal negative"))`
> **REST URL:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(maternal%20AND%20TITLE_ABS:(offspring)%20AND%20TITLE_ABS:(obesity)%20AND%20TITLE_ABS:(sibling%20OR%20%22paternal%20negative%22))&format=json&pageSize=25&resultType=core` (+ `cursorMark` 2. sayfa)
> **hitCount:** 34 · **tarih:** 2026-11-05 · **kaydeden:** T377 va192-cozum3 trio-tekrar işçisi
> **SONUÇ: repeat-found? HAYIR (Fig-seviyesinde) — repeat-YOK (TASLAK).** Fig-doğrulanmış sibling-dirençli sinyal YOK.
> **Kural:** figures+supplements-only. Abstract/özet cümleleri VERİ değildir; aşağıdaki sayılar VERİ'ye alınmadı.
> **SIBLING-TAVANI:** her hit'e uygulandı (within/between-oranı + Hausman-fark; yalnızca Fig/Tab-seviyesinde sibling-dirençli sinyal hüküm doğurur; Fig görülmeden TAVAN-değerlendirilemez → tekrar sayılmaz).
> **Sorgu-dışı okuma yok:** omurga/T370/T355 yeniden okunmadı; ledger/Z/sentez/iddia/INDEX'e dokunulmadı.

---

## KÜNYE
- **Başlık:** Trio/sibling-replikasyon avı — sorgu-kümesi kaydı (tek-string tarama; tek-çalışma kaydı değil)
- **Yazarlar / yıl / dergi:** — (arama-kaydı; yazar-yok)
- **DOI / PMID:** — (34 hit listesi aşağıda; bu kayıt kendisi PMID/DOI taşımaz)
- **Tam metne erişildi mi:** hayır (hiçbir hit'in tam-metni açılmadı) → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T377 va192-cozum3 trio-tekrar işçisi

## SINIFLANDIRMA
- **D kodu:** D0 (arama-kaydı; insan gözlensel tarama; tek-çalışma D-kodu verilmedi)
- **E kodu:** E-kapsam dışı · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat
- **İlgili katman(lar):** L1 (popülasyon fenotipi kapısı; trio-sibling kolu — kod senteze dokunmadan not)
- **İlgili hipotez kartı/kartları:** yazılmadı (sentez ekibince)
- **Rakip model bağlantısı:** yazılmadı

## TASARIM
- **Model sistemi:** Europe PMC REST `TITLE_ABS` taraması; insan + hayvan + derleme karışık küme; 34 hit (25 + 9; preprint-tekrar dahil)
- **n:** toplam 34 hit tarandı ; Fig-doğrulanan 0 ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün tarama (2026-11-05); izlem-yok
- **Maruziyet / müdahale:** sorgu: maternal-maruziyet + offspring + obesity + sibling/paternal-negative (başlık/özette)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** SIBLING-TAVANI referansı: within-kardeş vs between-aile (Fig-seviyesinde aranır; bu kayıtta hiçbir hit'te hesaplanamadı)
- **Randomizasyon:** yok (arama-kaydı) · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** Fig-seviyesinde sibling-dirençli offspring-adiposite/obezite sinyali (within≈between, Hausman-farksız) — doğrulanmadı
- **Ölçüm yöntemi:** — (Fig açılmadı)
- **Kayıt (registry) no ve protokol uyumu:** (K9) — bakılmadı → TASLAK

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (Arama-kümesi kaydı — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Fig-seviyesi sibling-dirençli trio-sinyali | — | — | — | — | — | YOK (hiçbir Fig/Tab açılmadı) |
| hitCount | — | 34 | — | — | — | REST `hitCount=34` (2026-11-05) |
| Fig-doğrulanan hit | — | 0 / 34 | — | — | — | — |

- **Dağılım ölçüsü:** — (Fig görülmedi; SEM/SD çevrimi yapılmadı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) — doğrulanmadı
- **Doz–yanıt (K4):** — (Fig olmadan değerlendirilemez)
- **Zaman seyri:** — (Fig olmadan değerlendirilemez)
- **Etki büyüklüğü (standardize):** hesaplanmadı (within/between-oranı hiçbir hit'te Fig'den kurulamadı)
- **Dropout / kayıp veri:** — (tam-metin akış-şeması açılmadı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** 34 hit'in Fig/Tab/Supplement'i HİÇ açılmadı — tamamı TASLAK-kapsamı dışı. Abstract sayıları VERİ'ye alınmadı.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Bu tek-string kümede (n=34) Fig-seviyesinde sibling-dirençli trio-tekrar YOK. En yakın trio-şablonlu adaylar (Lawlor 2011 AJCN GWG-sibling n=146894/136050 aile; Gothelf 2023 bariatrik-before/after sibling-matched) dahil hiçbir hit'in Tab/Fig/supplement-denklemi açılmadığı için within≈between kararı kurulamadı → tekrar-hükmü üretilemez.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Trio-tekrar yoktur" göstermiyor — yalnızca "bu kayıtta Fig-doğrulanmış tekrar yoktur" gösterir. Abstract-uyumu (örn. Lawlor-AJCN sibling-tasarımı, Razaz-sibling-controlled) Fig-kanıtı değildir. "Null kesindir" de göstermiyor.
- **SIBLING-TAVANI uygulaması (her hit — 34/34):** Fig açılmadığı için tüm hitler `TAVAN-DEĞERLENDİRİLEMEZ → tekrar-sayılmaz`. Trio-şablonuna göre triyaj:

| # | PMID | Kısa başlık | SIBLING-TAVANI kararı |
|---|---|---|---|
| 1 | 42678700 | Wang 2026 maternal-BMI/GWG → offspring-CVD | ELENDİ: sonlanım CVD (obezite değil); sibling-tasarım yok |
| 2 | 41112983 | Mikkelsen 2025 Tromsø ebeveyn→erişkin-offspring obezite | ELENDİ: sibling/paternal-negative tasarım yok (kohort izlem) |
| 3 | 39373215 | Zhu 2025 maternal-BMI → offspring-insomnia | ELENDİ: sonlanım insomnia |
| 4 | 41844145 | Lee 2026 maternal-diyabet → nörogelişim + pollutant yorumu | ELENDİ: sonlanım nörogelişim; primer-Fig yok (yorum) |
| 5 | 38916278 | Zhu 2024 maternal-BMI → offspring-apne | ELENDİ: sonlanım apne |
| 6 | 38872055 | Maslin 2024 interpregnancy-değişim → 2-yaş ağırlık/obezite null | ADAY-ama-Fig-YOK: trio-şablonlu ama Fig açılmadı; va192 setine taşınmadı |
| 7 | 37176496 | Gothelf 2023 bariatrik-before/after sibling-matched | ADAY-ama-Fig-YOK: cerrahi-diskordant trio-adayı; Fig açılmadı → sayılmaz |
| 8 | 37986665 | Beer 2024 maternal-BMI → offspring-bipolar | ELENDİ: sonlanım bipolar |
| 9 | 37692834 | Wu 2023 gebelik-sigara → 10-yaş boy/beden (UKB) | ELENDİ: maruziyet sigara (maternal-obezite değil) |
| 10 | 38492326 | Ibáñez 2024 obez-sıçan offspring kalp-iskemi | ELENDİ: sonlanım kardiyak; hayvan-mekanik; sibling-yok |
| 11 | 37340100 | Yu 2023 bariatrik-offspring scoping-review | ELENDİ: derleme; primer-Fig yok |
| 12 | (preprint) | Wu preprint (rs-2250389) sigara-boy/beden | ELENDİ: #9'un preprintfi (çift-kayıt); maruziyet-dışı |
| 13 | 37840377 | Luo 2023 GDM → beyin + adiposite-belirteci | ELENDİ: sibling/paternal-negative tasarım yok |
| 14 | 32559473 | Razaz 2020 maternal-obezite → offspring-CVD sibling-controlled | ELENDİ (trio-maruziyetli ama): sonlanım CVD; obezite-sonlanımlı tekrar değil |
| 15 | 32337582 | Li 2020 maternal-overweight/obezite → ADHD family-based | ELENDİ: sonlanım ADHD |
| 16 | 31804609 | Li 2020 enfeksiyon/antibiyotik → çocuk-obezite | ELENDİ: maruziyet enfeksiyon (maternal-adiposite değil) |
| 17 | 31809506 | Ahlqvist 2019 sezaryen → genç-erkek obezite | ELENDİ: maruziyet sezaryen |
| 18 | 30051496 | Razaz 2018 maternal-BMI → kızda-anoreksiya | ELENDİ: sonlanım anoreksiya (ters-yön) |
| 19 | 33133155 | Ozkan 2020 süt-kardeşliği epigenetik | ELENDİ: süt-kardeş evlilik-genetiği; obezite-sonlanımı yok |
| 20 | 26045508 | Gardner 2015 maternal-BMI/GWG → otizm sibling | ELENDİ: sonlanım otizm |
| 21 | 25794174 | Scheers 2015 GWG → 18-yaş KB sibling-pair null | ELENDİ: sonlanım KB/hipertansiyon |
| 22 | 28767144 | Aucott 2017 sigara-diskordant kardeş BMI-farkı | ELENDİ: maruziyet sigara |
| 23 | 28241183 | Mackay 2017 maternal-BMI/GWG → nonaffektif-psikoz | ELENDİ: sonlanım psikoz |
| 24 | 25231923 | Gaillard 2014 maternal-obezite/GWG review | ELENDİ: derleme; primer-Fig yok |
| 25 | 24058000 | Chen 2014 maternal-BMI → ADHD sibling-comparison | ELENDİ: sonlanım ADHD |
| 26 | 27358265 | Lindam 2016 maternal-BMI → ölü-doğum/bebek-ölümü sibling | ELENDİ: sonlanım mortalite |
| 27 | 23840945 | Guénard 2013 bariatrik-before/after metilasyon | ELENDİ: sonlanım metilasyon (adiposite değil) |
| 28 | 25364653 | Yeung 2014 DOHaD-CVD review | ELENDİ: derleme |
| 29 | 21562086 | Lawlor 2011 AJCN GWG → offspring-adiposite sibling (146894 erkek) | EN-GÜÇLÜ-ADAY-ama-Fig-YOK: trio-şablonuna tam uyar ama Tab/Fig açılmadı → sayılmaz |
| 30 | 23716672 | Guénard 2013 PNAS bariatrik-before/after metilasyon | ELENDİ: sonlanım metilasyon |
| 31 | 26901274 | Houghton 2016 fazla-GWG → 40-yıl-sonra kızda-fazla-kilo | ELENDİ: sibling/paternal-negative tasarım yok |
| 32 | 20430830 | Iliadou 2010 sigara → offspring-overweight (ailesel-konfounder) | ELENDİ: maruziyet sigara (tavan-örneği ama trio-dışı) |
| 33 | 16626616 | Hutcheon 2006 sibling-farkları birth-weight (glukoz/obezite/GWG) | ELENDİ: sonlanım doğum-ağırlığı (çocuk-obezitesi değil) |
| 34 | 19559168 | Parikh 2009 emzirme → erişkin-KVH-riski | ELENDİ: maruziyet emzirme; sonlanım KVH |

- **Nedensellik etiketi (K6):** DEĞERLENDİRİLEMEZ (TASLAK) · **Gerekçe:** Fig/Tab/supplement açılmadan within-oranı kurulamaz; aday-seviyede KORELE'yi aşan etiket verilemez
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET (gebelik-maruziyeti → çocuk/obezite-sırası) ; ayrıştırıcı veri YOK (Fig görülmedi; negatif-kontrol/paternal-simetri katsayıları doğrulanmadı)
- **İnsana çeviri mesafesi:** değerlendirilemez (Fig-seviyesi ölçüm-türü doğrulanmadı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** — (hiçbir hit'in yazar-iddiası bu kayda alınmadı; abstract-iddialar VERİ değildir)
- **Veriyle uyumlu mu:** değerlendirilemez (Fig görülmedi) → TASLAK

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-string `TITLE_ABS` taraması dar-duyarlıklıdır (Lawlor-Circulation diyabet-sibling gibi başlık-dışı varyantları kaçırabilir); Europe PMC synonym=false; preprint-çift-kayıt (#9/#12) hitCount'u şişirir; Fig-açılmadan maruziyet/sonlanım-tasarım eşleşmesi özet-seviyede kalır.
- **İstatistik sorunları:** hitCount=34 ham-kümedir; çoklu-hit taramasında çoklu-karşılaştırma Fig-seviyesinde ele alınmadı; within-gücü (diskordant-kardeş n) hiçbir hit'te doğrulanmadı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı.
- **Tekrarlanabilirlik (K10):** bu kayıt kendisi tekrar-avıdır; bağımsız tekrar sayılmaz; Fig-doğrulaması yapılmadan etki-tekrarda doğrulanmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yazılmadı (iddia-defterine dokunulmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yazılmadı
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Lawlor 2011 AJCN PMID 21562086 tam-metin Tab/Fig + supplement (xtreg-denklem; Fig-seviyesi trio-tekrar adayı); Gothelf 2023 PMID 37176496 tam-metin before/after sibling-Tab; Razaz 2020 PMID 32559473 sibling-controlled-Tab (sonlanım-CVD notuyla); Maslin 2024 PMID 38872055 tam-metin (va192-çift-kayıt kontrolüyle)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — yazılmaz) GWG/maternal-BMI → offspring-adiposite sibling within/between Fig-doğrulaması + paternal-negatif-kontrol katsayılı trio-tekrarı gerekli

---

*Fig/Suppl-damgası: hiçbir Fig/Tab/Supplement doğrulanmadı — TASLAK. SIBLING-TAVANI: 34/34 TAVAN-DEĞERLENDİRİLEMEZ → Fig-seviyesinde repeat-YOK. K6 DEĞERLENDİRİLEMEZ; K7 ayrıştırıcı-YOK. REST hitCount=34 (2026-11-05).*
