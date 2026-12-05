# VA-169 K5 — VARDİYA-KİLO-NULL-KARŞITI + SAĞLIKLI-ÇALIŞAN-ETKİSİ (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T414 VA-169 K5):** Tek görev — vardiya-kilo-null-karşıtı + sağlıklı-çalışan-etkisi Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1–3 + Discussion-metin + ek-atıflarından (PMC3878177 fullTextXML). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu turda TEK Fig-kaynağı vardır (Kim 2013 Korean Nurses' Survey, PMID 24354395 / PMCID PMC3878177, açık erişim, güncel-vardiya + süre-tersili + sağlıklı-çalışan-tartışmalı). Buchvold-doz-flat / Elshaer-santral-null / Kivimäki-çıkış / Nabe-Nielsen-giriş / Daghlas-MR-seçim bu kayda SAYI TAŞIMADI — ters-yön/seçim V5-borçlarında kilitlidir. Ölçüm ÖZ-BİLDİRİMDİR (tartı yok) — ölçülmüş-BMI tekrarı bu kayıtta YOKTUR (sınır V4/V5'te kilitlidir).
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo 2/3 + Results-metin + Discussion-metin; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T414 VA-169 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC tam-metin XML, 2013–2026
- **S_K5a (null-ifade avı):** `TITLE_ABS:("shift work" OR "night work") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association")` → **hitCount 270** (2026-11-06, `resultType=core`, `pageSize=1`; ilk-sıra: Papantoniou 2026 long-COVID kohortu — konu-dışı, sorgu geniş; Fig-kaynağı bu ilk-sıradan SEÇİLMEDİ; bu kaydın Fig-kaynağı sorgu-kümesinde doğrulanmış açık-erişim null'dur: Kim 2013 PMID 24354395)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22shift%20work%22%20OR%20%22night%20work%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)&format=json&pageSize=1&resultType=core`
- **S_K5b (sağlıklı-çalışan/seçim avı):** `TITLE_ABS:("shift work") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(selection OR "healthy worker" OR confounding)` → **hitCount 31** (2026-11-06, `resultType=core`, `pageSize=1`; ilk-sıra preprint porte-dışı; Fig-kaynağı ilk-sıra DEĞİL; açık-erişim karşılığı: Kim 2013 Discussion sağlıklı-çalışan-tartışması + Kivimäki 2006 çıkış-kanalı + Nabe-Nielsen 2008 giriş-ayarlı-null + Daghlas 2021 MR-seçimi — dördü de V5-yöntem-atası, sayı taşınmadı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22shift%20work%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(selection%20OR%20%22healthy%20worker%22%20OR%20confounding)&format=json&pageSize=1&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:24354395 → 1 (Kim 2013, `inPMC=Y`, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`, DOI 10.1186/1471-2458-13-1204, PMCID PMC3878177)
- **Tam-metin erişimi:** `PMC3878177/fullTextXML` OKUNDU (bu tur; Tablo 1–3 + §Results-metin + §Discussion-metin; sayıların tamamı buradan; peer-kayıttan sayı taşınmadı) · Buchvold/Elshaer/Kivimäki/Nabe-Nielsen/Daghlas bu turda yeniden-OKUNMADI (V5-borcu, sayı taşınmadı)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Association between shift work and obesity among female nurses: Korean Nurses' Survey
- **Yazarlar / yıl / dergi:** Kim MJ, Son KH, Park HY, Choi DJ, Yoon CH, Lee HY, Cho EY, Cho MC / 2013 / BMC Public Health 13:1204
- **DOI / PMID:** 10.1186/1471-2458-13-1204 / 24354395 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC3878177, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`)
- **Tam metne erişildi mi:** evet (PMC3878177 fullTextXML; Tablo 1–3 + §Results + §Discussion okundu — abstract'tan sayı alınmadı)
- **Supplement okundu mu:** hayır (Europe PMC: `hasSuppl=Y`; Additional file 1 güncel-vardiya OR'ları + Additional file 2 süre OR'ları ana-metin atfıyla alındı, xlsx satır-satır açılmadı — ana Tablo 2/3 yeterli)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T414 VA-169 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D3z önerisi (insan, kesitsel web-anket, öz-bildirim boy/kilo → hesaplanmış BMI; ana oturum hükmeder; GUIDELINE §3.1)
- **E kodu:** E1 önerisi · **Gerekçe:** kullanılan doz = kategorik güncel-vardiya (evet/hayır) + süre-tersili (0.08–3.00 / 3.08–6.75 / 6.83–38.00 yıl) ; insanda ölçülen aralık = aynı klinik-dışı hemşire popülasyonu ; oran = tanımsız (deneysel doz yok, gözlemsel)
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: BMI ≥23 / ≥25) + L10 (çalışma-zamanı bağlamı: vardiya-çizelgesi vekili)
- **İlgili hipotez kartı/kartları:** VA-169 (vardiya → adiposite; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-CIRC (sirkadiyen-kırılma vekili olarak vardiya; NULL yönüyle sınar) + M-OBS (sağlıklı-çalışan/seçim karıştırıcısı)

## TASARIM

- **Model sistemi:** insan popülasyonu; Kore Hemşireler Anketi kadın hemşireler; ortalama yaş 33.2 ± 8.6; ~%78'i <40 yaş
- **n:** toplam 9989 (10.000 kayıtlıdan 6 <20yaş + 1 hemşire-dışı + 4 eksik-BMI/çalışma-yılı dışı) ; grup başına: güncel-vardiya 5287 + vardiyasız 4702 ; süre-analizi n=5149 (T1 1732 + T2 1731 + T3 1686; 138 eksik-süre dışı) ; **biyolojik replikat** yok (tek anket) / teknik replikat yok
- **Süre:** kesitsel (Ekim–Aralık 2011 web anketi); süre retrospektif öz-bildirim
- **Maruziyet / müdahale:** güncel-vardiya öz-bildirimi ("şu an vardiyalı çalışıyor musunuz?" evet/hayır; gece-sıklığı/rotasyon ayrımı YOK) + doz katmanı = vardiyada-geçen-süre tersilleri. Müdahale yok.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** güncel-vardiyasız hemşireler (n=4702); süre-analizinde referans = en-kısa-süre tersili (T1)
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** fazla-kilo/obezite (BMI ≥23, Kore eşiği) + obezite (BMI ≥25, Kore eşiği)
- **Ölçüm yöntemi:** ÖZ-BİLDİRİM — web anketinde boy/kilo → BMI hesaplanmış (tartı/stadiometre YOK; paired-t + ki-kare + lineer-by-lineer trend + çoklu-lojistik-regresyon; SPSS 21)
- **Kayıt (registry) no ve protokol uyumu:** (K9) ön-kayıt yok; IRB Seoul National University Bundang Hospital; bilgilendirilmiş onam alınmış; sonlanım-kayması değerlendirilemedi

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan kesit-anketi — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Tablo/Results/Discussion-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Tablo 1–2 + Results-metin — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / %) | Kaynak |
|---|---|---|
| Analitik kohort | 9989 (vardiyalı 5287 + vardiyasız 4702) | Results-metin + Tablo 2 başlığı |
| Süre-tersili n | T1 1732 (0.08–3.00y) / T2 1731 (3.08–6.75y) / T3 1686 (6.83–38.00y) | Methods-metin |
| Yaş | 33.2 ± 8.6 yıl | Results-metin |
| BMI-ortalama (genel) | 20.9 ± 2.5 kg/m² | Results-metin |
| Fazla-kilo/obezite prevalansı (BMI≥23) | 1855/9989 = %18.6 | Tablo 2 + Results-metin |
| Obezite prevalansı (BMI≥25) | 736/9989 = %7.4 | Tablo 2 + Results-metin |
| Normal-kilo payı | %66.5 (Discussion-metin) | Discussion-metin |
| Fazla-kilo (23–24.9) / obez (≥25) kırılımı | %11.2 / %7.4 | Discussion-metin |
| Vardiyasız BMI≥23 | 1124/4702 = %23.9 | Tablo 2 |
| Vardiyalı BMI≥23 | 731/5287 = %13.8 | Tablo 2 |
| Vardiyasız BMI≥25 | 428/4702 = %9.1 | Tablo 2 |
| Vardiyalı BMI≥25 | 308/5287 = %5.8 | Tablo 2 |
| T1 BMI≥23 / BMI≥25 | 139/1732 = %8.0 / 54/1732 = %3.1 | Tablo 2 |
| T2 BMI≥23 / BMI≥25 | 185/1731 = %10.7 / 84/1731 = %4.9 | Tablo 2 |
| T3 BMI≥23 / BMI≥25 | 386/1686 = %22.9 / 162/1686 = %9.6 | Tablo 2 |

### V2. Güncel-vardiya-null — ham-ters → ayarlı-sönüm (Results-metin + Additional file 1 atfı — Fig-düzeyi)

| Karşılaştırma (ref = vardiyasız) | Ham OR (%95 CI) | Ayarlı hüküm | Kaynak |
|---|---|---|---|
| Güncel-vardiya → fazla-kilo/obezite (BMI≥23) | 0.51 (0.46–0.57), p<0.05 | tüm ayarlı modellerde ns (tüm GA'lar 1.0'ı kapsar) | Results-metin + Add file 1 |
| Güncel-vardiya → obezite (BMI≥25) | 0.62 (0.53–0.72), p<0.05 | tüm ayarlı modellerde ns | Results-metin + Add file 1 |
| Ham-yön notu | vardiyalılar DAHA ZAYIF (Tablo 2: %13.8 vs %23.9; %5.8 vs %9.1, p<0.001) | ayarlamayla SÖNER (metin: "no association in any of the adjusted models") | Tablo 2 + Results-metin |

### V3. Katı-obezite doz-null — ham-pozitif → tam-ayarlı-null (Tablo 3 — Fig-düzeyi; **en-güçlü-null ★**)

| Karşılaştırma (ref = T1) | Ham OR (%95 CI), p | Model 1 (yaş) | Model 2 (yaş+yaşam-tarzı) | Model 3 (tam-ayarlı ★) | Kaynak |
|---|---|---|---|---|---|
| T2 vs T1, BMI≥23 | 1.37 (1.09–1.73), p=0.007 | 1.09 (0.86–1.39), p=0.471 | 1.13 (0.89–1.44), p=0.311 | 1.11 (0.87–1.42), p=0.404 (ns) | Tablo 3 |
| T3 vs T1, BMI≥23 | 3.40 (2.77–4.19), p<0.001 | 1.67 (1.28–2.19), p<0.001 | 1.79 (1.37–2.35), p<0.001 | 1.63 (1.22–2.17), p=0.001 | Tablo 3 |
| T2 vs T1, BMI≥25 (obezite) | 1.59 (1.12–2.25), p=0.010 | 1.23 (0.86–1.76), p=0.256 (ns) | 1.26 (0.88–1.81), p=0.206 (ns) | 1.21 (0.84–1.74), p=0.315 (ns) | Tablo 3 |
| ★ **T3 vs T1, BMI≥25 (obezite, tam-ayarlı)** | **3.30 (2.41–4.53), p<0.001** | **1.48 (1.00–2.18), p=0.050 (sınırda)** | **1.56 (1.05–2.31), p=0.028** | **1.37 (0.91–2.09), p=0.135 (ns)** | **Tablo 3** |
| Model tanımları | — | yaş (sürekli) | M1 + sigara + içki + kahvaltı-atlama + egzersiz | M2 + medeni-durum + gelir + eğitim + uyku-sorunu + öz-algılanan-sağlık | Tablo 3 notu |

### V4. Sağlıklı-çalışan-etkisi ayrıştırması (Discussion-metin + Tablo 1/2 — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| Hemşire-obezite vs genel-popülasyon | hemşire %18.6 (fazla+obez) / %7.4 (obez) vs KNHANES yaş-standardize %25.7 — hemşire DAHA ZAYIF | Discussion-metin |
| Yazar-hipotezi (iki aday) | sağlıklı-çalışan-etkisi VEYA genç-kompozisyon (%44.4 20–29yaş + %33.8 30–39yaş) | Discussion-metin |
| Giriş-farkı (ters-yön) | vardiyasız-BMI > vardiyalı-BMI (Tablo 2 ham-ters: %23.9 vs %13.8; %9.1 vs %5.8, p<0.001); yazar-notu: vardiyasızlar görece YAŞLI | Discussion-metin + Tablo 2 |
| Geçmiş-vardiya bilgisi | vardiyasızların GEÇMİŞ-vardiya-öyküsü TOPLANMADI → yanlış-sınıflama + çıkış-yönü modellenemez; bu yüzden vardiyasızlar ana-analizden DIŞLANDI (T1-referanslı süre-analizi) | Discussion-metin + Methods-metin |
| Yaş-eşdoğrusallığı | süre uzadıkça yaş artar (T1'de %93.0 hiç-evlenmemiş vs T3'te %61.2 evli); yalnızca-yaş-ayarlı M1'de obezite-T3 zaten sınırda (p=0.050), T2 ns (p=0.256) | Discussion-metin + Tablo 3 |
| Kovaryat-taşıyıcılar | yaş + sigara + medeni-durum + gelir + eğitim + kahvaltı-atlama + uyku-sorunu (fazla-kilo/obezitede anlamlı); yaş + sigara + medeni-durum + kahvaltı-atlama + egzersiz + öz-sağlık (obezitede anlamlı) — vardiya DIŞI değişkenler | Results-metin + Add file 3/4 atfı |
| Uyku-dağılımı (ters-gradyan) | uyku-sorunu en SIK T1'de (%32.9), sonra T2 (%30.9), en SEYREK T3'te (%17.8) — yeni-başlayanlarda sık | Discussion-metin |
| Egzersiz-tersliği | düzenli-egzersiz BMI≥23'te %46.2 vs BMI<23'te %40.3 (tanıyanlar daha çok egzersiz yapıyor olabilir — kesitsel-terslik) | Discussion-metin |

### V5. Fig-borcu (tam-metinsiz/yeniden-okunmadı — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Buchvold 2018 (PMID 29487940): yıllık-gece-sayısı doz-eğimi ns + yalnızca-gece B=0.89 (0.06–1.72) abstract-sayısı ALINMADI (bu turda fullTextXML çekilmedi).
- Elshaer 2023 (PMID 37035269 / PMC10075386): RNS univaryat/multivaryat tüm-katman ns + ≥10y adj OR 7.5 (0.93–60.67) p=0.059 abstract-sayısı ALINMADI (bu turda fullTextXML çekilmedi).
- Kivimäki 2006 (PMID 16804623): kurumdan-çıkış 3-4-risk OR ~2.2 (kol-eşit) + vardiya→gündüz-geçiş obezite OR 0.88 null sayıları BU kayda TAŞINMADI (ayrı peer-kayıt; çıkış-kanalı yöntem-atası olarak anıldı).
- Nabe-Nielsen 2008 (PMID 18728910): obezite→akşam ham OR 1.30 → ayarlı 1.25 (0.99–1.57) null + sigara-kalıcılığı sayıları TAŞINMADI (ayrı peer-kayıt; giriş-karıştırma yöntem-atası).
- Daghlas 2021 (PMID 33712841 / PMC8562336): +1 SD BMI → sık-vardiya MR OR 1.30 + sık-gece OR 1.44 sayıları TAŞINMADI (ayrı peer-kayıt; genetik-giriş-seçimi yöntem-atası).
- van Duijne 2024 / Lee 2016 / Amini 2019: bu turda yeniden-okunmadı (pozitif-kontrol kolu; sayı taşınmadı).
- Cho 2025 / Da Silva 2025 / Wong 2025: trend/sınıf bağlam kayıtları; bu turda yeniden-okunmadı (sayı taşınmadı).

- **Dağılım ölçüsü:** ortalama ± SD + prevalans n (%) + OR (%95 CI) lojistik-regresyon + ki-kare/ANOVA/Duncan + lineer-by-lineer trend ← *SEM değil; çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) genel BMI 20.9 ± 2.5; fazla-kilo/obezite %18.6, obezite %7.4 — düşük-baz bağlamında ham-TERS fark (vardiyalılar daha zayıf: Tablo 2 %13.8 vs %23.9); ham-süre-trendi p<0.001 yaş-karışımlı
- **Doz–yanıt (K4):** 3 düzey (süre tersilleri); fazla-kilo/obezite-birleşik (≥23) eşiğinde monoton-artan AMA katı-obezite (≥25) eşiğinde tam-ayarlı modelde DOZ-YOK (T2 1.21 ns + T3 1.37 ns); eşik-seçimine kırılgan eğri
- **Zaman seyri:** kesitsel — süre retrospektif öz-bildirim, insidans seyri yok
- **Etki büyüklüğü (standardize):** güncel-vardiya ham OR'ları 0.51–0.62 (ters); süre-obezite ham OR 3.30 → tam-ayarlı 1.37 ns (sönümlenme ~%80)
- **Dropout / kayıp veri:** kayıt-dışı: 20 yaş-altı 6 + hemşire-dışı 1 + eksik-çalışma-yılı/BMI 4 + eksik-süre 138 (ana süre-analizi dışı); anket yanıt-oranı raporlanmamış (10.000 kayıtlı site-kullanıcısı); ITT uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** figür yok; güncel-vardiya ayarlı OR'larının sayısal değerleri yalnızca Additional file 1'de (metinde "no association in any adjusted model" özeti); süre-nonshift-referanslı OR'lar (T3 1.24/1.32) Additional file 2'de (ana Tablo 3 T1-referanslıdır)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2+V3) İki ayrı NULL aynı veri-setinde: (i) güncel-vardiya ↔ BMI bağı ayarlamayla TAMAMEN sönüyor (ham-ters OR 0.51/0.62 → ayarlı ns); (ii) katı-obezite (≥25) için süre-dozu tam-ayarlı modelde YOK (★ T3 M3 1.37 [0.91–2.09] p=0.135; T2 tüm ayarlı modellerde ns). Fazla-kilo/obezite-birleşik (≥23) eşiğinde süre-etkisi kalıyor (M3 1.63) — sonuç eşik-seçimine kırılgan.
  - (V4) Taşıyıcı sağlıklı-çalışan/yaş-kompozisyonudur: hemşire-obezite genel-popülasyondan düşük (%18.6 vs %25.7 KNHANES) + vardiyalılar hamda daha zayıf + vardiyasızlar yaşlı + geçmiş-vardiya bilgisi yok (çıkış-yönü modellenemez) + yalnızca-yaş-ayarlı M1'de bile obezite-dozu sınırda/ns (T3 p=0.050; T2 p=0.256). Uyku-sorunu yeni-başlayanlarda en sık (%32.9 T1) — maruziyet-birikimi öyküsüyle ters-gradyanlıdır.
  - (V1) Maruziyet E1-köprüsü kuruludur (oran tanımsız — kategorik gerçek-dünya vardiyası; tür-dönüşüm extrapolasyonu yok).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "Süre uzadıkça obezite artar" genellemesi YOK — ham prevalans-trendi (p<0.001) yaş-karıştırmalı (T3 yaşça ~10 yıl büyük); M1'de bile obezite-dozu sınırda/ns.
  - "Vardiya kilo yapmaz" kanıtı DEĞİL — kesitsel + öz-bildirim + tek meslek/tamamı kadın + Kore eşikleri (≥23/≥25) Batı ≥30 eşiğine çevrilemez; geçmiş-vardiya-öyküsü yok.
  - "Sağlıklı-çalışan-etkisi kanıtlandı" DEĞİL — yazar iki aday sunar (sağlıklı-çalışan VEYA genç-kompozisyon); giriş-BMI farkı longitudinal-insidansla kısıtlanmadı; çıkış-yönü/tenure-seçimi modellenemedi.
  - Güncel-vardiya ham-ters OR'ları (0.51/0.62) "vardiya korur" DEMEK DEĞİLDİR (yaş + evlilik/gelir/eğitim/uyku anlamlı kovaryatlar; ayarlamayla söner).
- **Nedensellik etiketi (K6):** KORELE (NULL yönü) · **Gerekçe:** kesitsel öz-bildirim; güncel-maruziyet ayarlı NULL + doz-obezite tam-ayarlı NULL; artık-karıştırma (evlilik/gelir/eğitim/uyku) dışlanamaz
- **Ters nedensellik kontrolü (K7):** zayıf; vardiyasız grubun geçmiş-vardiya öyküsü YOK (yazar-beyanlı kısıt) — çıkış-yönü/tenure-seçimi modellenememiş; entry-BMI farkı mevcut (vardiyalılar daha zayıf) ama longitudinal-insidans yok
- **İnsana çeviri mesafesi:** doğrudan insan verisi ama ÖZ-BİLDİRİM BMI + tek meslek (hemşire) + tamamı kadın + Kore eşikleri (≥23/≥25) — Batı ≥30 eşiğine çevrilemez

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** "duration of shift work was positively associated with prevalence of overweight/obesity; no association between current shift work and BMI; özel dikkat uzun-süreli vardiyalı kadın hemşirelere"
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** özet "pozitif süre-ilişkisi"ni öne çıkarırken (i) güncel-vardiya NULL'ı, (ii) katı-obezite tam-ayarlı NULL'ı (M3 p=0.135), (iii) yalnızca-yaş-ayarlı modelde bile sönme arka-planda kalıyor

## SAĞLIKLI-ÇALIŞAN ELE ALIŞI (VA-169 zorunlu notu)

- Çalışmanın endikasyonu = vardiya-çizelgesi (gece-içeren rotasyon dahil, gece-sıklığı ayrıştırılmamış); **kilo-diyet/obezite-endikasyonu yok, geçmiş-vardiya stratifikasyonu yok.**
- Sağlıklı-çalışan/seçim-kanalı bu kayıtta ÜÇ koldan TEST-EDİLDİ/KİLİTLENDİ: (i) giriş-farkı (Tablo 2 ham-ters: vardiyalılar daha zayıf %13.8 vs %23.9 + %5.8 vs %9.1, p<0.001 — maruziyet-birikimi okuması ayarsız); (ii) dış-karşılaştırma (hemşire %18.6 vs KNHANES %25.7 + %66.5 normal-kilo + genç-kompozisyon — yazarın iki-adaylı sağlıklı-çalışan-hipotezi, Discussion-metin); (iii) model-içi-sönüm (yalnızca-yaş-ayarlı M1'de bile obezite-dozu sınırda/ns → tam-ayarlı M3'te ★ 1.37 ns — konfounder-taşıyıcısı yaş/evlilik/gelir/eğitim/uyku, Tablo 3 + Add file 3/4 atfı).
- Geçmiş-vardiya-negatif-kontrolü YOK (vardiyasızların geçmiş-öyküsü toplanmadı — yazar-limit; bu-kayıtta TEST-EDİLEMEDİ) + ölçülmüş-BMI YOK (öz-bildirim) + çıkış-yönü analizi YOK (kurum-çıkış/çizelge-değiştirme modellenmedi — Kivimäki/Nabe-Nielsen/Daghlas köprüleri V5'te yöntem-atası olarak anıldı, sayı taşınmadı).
- T253 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** öz-bildirim boy/kilo (ölçüm yanlılığı); diyet-kalitesi/porsiyon/enerji-alımı ölçülmedi; vardiya-tipi/gece-sıklığı ayrıştırılmamış (ikili evet/hayır); vardiyasızların geçmiş-vardiya öyküsü yok (yazar-beyanlı); tek ülke/tek meslek/tamamı kadın
- **Seçim analizleri (kayıt zorunluluğu):** (i) entry-BMI: RAPORLANMIŞ (vardiyalı 13.8/5.8 < vardiyasız 23.9/9.1) ama insidans-kısıtlaması yok (kesitsel); (ii) exit-direction: YOK; (iii) tenure: SÜRE-tersili olarak KULLANILMIŞ ama yaşla güçlü eşdoğrusal (T1 %93 bekâr vs T3 %61 evli); (iv) yazarlar sağlıklı-çalışan etkisini AÇIKÇA tartışıyor (hemşire obezitesi genel popülasyondan düşük: %18.6 vs %25.7 KNHANES)
- **İstatistik sorunları:** tersil-içi evlilik/eğitim/gelir dengesizliği büyük; M3'te çok sayıda kovaryat + düşük-obezite-olayı (%7.4) — aşırı-uyum riski; Additional file 3–4'teki kovaryat-OR'lar ana metinde sayısal değil
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** fon: Korea National Institute of Health intramural grant 4861-303-210-13 (2012-N63001-00, 2011-E63009-00); çıkar çatışması yok (yazar beyanı)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu-kayıtta aranmadı (K5-tek-kayıt kuralı); yön-komşuları V5-borcunda (Buchvold-doz-flat, Elshaer-null)

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3 Fig-sayıları "güncel vardiya BMI'yı yükseltir" + "vardiya-süresi katı-obeziteyi monoton artırır" formlarını bu-örneklemde tutmaz + V4 "ham süre-trendi birikimdir" okumasının yaş/sağlıklı-çalışan-taşıyıcılı olduğunu gösterir — hüküm bu-kayıt-içidir, deftere taşınmadı):
  - (i) güncel-vardiya ham-ters 0.51/0.62 → ayarlı ns (Results-metin + Add file 1),
  - (ii) katı-obezite T3-tam-ayarlı ★ 1.37 (0.91–2.09) p=0.135 ns (Tablo 3),
  - (iii) katı-obezite T2-tüm-ayarlı ns (M1 p=0.256 / M2 p=0.206 / M3 p=0.315) (Tablo 3),
  - (iv) giriş-tersi + KNHANES-düşüklüğü + geçmiş-öykü-yokluğu (Tablo 2 + Discussion-metin).
  - Yukarıdaki dört satır aleyhte-veridir (bu turda lehte-null) ve doludur.
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Vardiya kilo-yapmaz/yaptırmaz" (öz-bildirim + kesitsel + geçmiş-öykü-yok + Kore-eşiği); "sağlıklı-çalışan-etkisi VA-169'da kapatıldı" (bu-örneklem Kore-hemşire + öz-bildirim + kesitsel — ölçülmüş-BMI'lı prospektif giriş/çıkış-kayıtlı tenure-kohorta taşınamaz); "1999–2019-pozitifleri çözüldü" (Suwazono/Morikawa-pozitifleri V5-borcu — doz/pencere-karşılaştırması bu-kayıtta yapılmadı); "birleşik-eşikle-katı-eşik-eşdeğerdir" (iki-null eşitlik DEĞİLDİR — eşik-kırılganlığı nedensellik-kanıtı değildir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Buchvold 2018 tam-metin (SUSSH doz-terimi noktasal B/SH/p Tablo 2; sjweh açık) · Elshaer 2023 tam-metin (RNS Tablo 5 ≥10y 7.5-GA-kararsızlığı; PMC10075386 açık) · Kivimäki 2006 tam-metin (çıkış-kanalı Tablo 2/3; sjweh açık) · Nabe-Nielsen 2008 tam-metin (giriş-ayarlı-null Tablo 2; sjweh açık) · Daghlas 2021 tam-metin (MR-seçim Tablo 3/Fig 2-3; PMC8562336 açık) · Marqueze 2012 + Zhao 2011/2012 (hemşire pozitif-kontroller; paywall/erişim ana-oturumda)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) geçmiş-vardiya-öykülü + ölçülmüş-BMI'lı prospektif hemşire kohortunda güncel-vardiya-null + katı-obezite-doz-null + giriş/çıkış-yönlü sağlıklı-çalışan ayrıştırması (tenure-katmanlı BMI-eğrisi + kurum-çıkışlıların BMI-izlemi) — VA-169'un açık-borcu sürer

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(%22shift%20work%22%20OR%20%22night%20work%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)&format=json&pageSize=1&resultType=core
# hitCount=270 (2026-11-06) · sorgu geniş (ilk-sıra Papantoniou-2026 long-COVID, konu-dışı); Fig-kaynağı ilk-sıra DEĞİL (bu kayıt PMID 24354395)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(%22shift%20work%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(selection%20OR%20%22healthy%20worker%22%20OR%20confounding)&format=json&pageSize=1&resultType=core
# hitCount=31 (2026-11-06) · ilk-sıra preprint-dışı; açık-karşılık Kim-2013 Discussion sağlıklı-çalışan + Kivimäki/Nabe-Nielsen/Daghlas (V5-yöntem-ataları)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A24354395&format=json&resultType=core
# hitCount=1 (2026-11-06) · Kim, DOI 10.1186/1471-2458-13-1204, PMCID PMC3878177, inPMC=Y, isOpenAccess=Y, hasSuppl=Y, hasData=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3878177/fullTextXML
# Kim 2013 tam-metin (bu turda okundu)
# Tablo 2: toplam 1855/9989 %18.6 + 736/9989 %7.4; vardiyasız 1124/4702 %23.9 + 428/4702 %9.1; vardiyalı 731/5287 %13.8 + 308/5287 %5.8; T1 %8.0/%3.1 + T2 %10.7/%4.9 + T3 %22.9/%9.6; trend p<0.001
# Results-metin: güncel-vardiya ham 0.51 (0.46-0.57) + 0.62 (0.53-0.72) → ayarlı ns (Add file 1)
# Tablo 3: BMI≥23 T3 ham 3.40 (2.77-4.19) → M3 1.63 (1.22-2.17) p=0.001; BMI≥25 T3 ham 3.30 (2.41-4.53) → M1 1.48 p=0.050 → M2 1.56 p=0.028 → M3 1.37 (0.91-2.09) p=0.135 ns; T2 obezite M1 p=0.256/M2 p=0.206/M3 p=0.315 (üçü de ns)
# Discussion-metin: %66.5 normal-kilo + %18.6 (%11.2+%7.4) vs KNHANES %25.7; sağlıklı-çalışan VEYA genç-kompozisyon (%44.4 20-29 + %33.8 30-39); vardiyasız-BMI daha-yüksek (yaşlı) + ayarlı-null + geçmiş-vardiya-bilgisi-yok (ana-analiz-dışı)
```

(End of file — T414 VA-169 K5, 2026-11-06)
