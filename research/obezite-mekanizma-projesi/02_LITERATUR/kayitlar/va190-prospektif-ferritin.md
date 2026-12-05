# ÇALIŞMA KAYDI (TASLAK) — VA-190 prospektif ferritin TEK-sorgu taraması

> ⚠ TASLAK — Fig/Supplement düzeyinde doğrulanmış prospektif ferritin→adipozite sayısı YOK (prospective-YOK, Fig-düzeyi). Aşağıdaki aday sayılar Europe PMC lite (ilk 100 başlık/özet düzeyi) + 2 adayda özet-düzeyi bağlam notudur; özet cümlesi VERİ değildir (K1). Tam metin Fig/Tab açılmadı → bu kayıttan İDDİA ÜRETİLMEDİ.
> Şablon: `99_SABLONLAR/calisma-kaydi.md`. Figür+supplement-dışı sayı VERİ değildir.
> Tavanlar: TERS-TAVANI (obezite/inflamasyon→hepsidin/ferritin; ferritin→adipozite hükmü için ters-yön dışlanmalı) + CRP-ayar etiketi (CRP/inflamasyon ayarlı model yoksa ferritin katsayısı tavanı aşamaz) HER SATIRDA uygulandı. TUR T353 / VA-190; ledger/Z/sentez/iddia/INDEX'e dokunulmadı.

---

## KÜNYE
- **Başlık:** VA-190 — prospektif ferritin/hepsidin/iron-status × weight/BMI/obesity/adiposity × prospective/cohort/longitudinal TEK arama-dizesi taraması
- **Yazarlar / yıl / dergi:** tarama kaydı (deney değil); kaydeden: literature-swarm-worker / 2026-11-04
- **DOI / PMID:** yok (tarama kaydı; aday PMID'ler VERİ'de)
- **Tam metne erişildi mi:** hayır — yalnızca Europe PMC lite ilk-100 başlık düzeyi + 2 adayda özet-bağlam okundu; Fig/Tab okunmadı → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (R-adaylarda `hasSuppl=Y` lite-üstverisi var ancak supplement-PDF açılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T353-VA-190 worker
- **Arama kaydı (TEK sorgu — verbatim, görev-emri):** `TITLE_ABS:((ferritin OR hepcidin OR "iron status") AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND TITLE_ABS:(prospective OR cohort OR longitudinal))` → hitCount **957**
- **REST URL:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(ferritin%20OR%20hepcidin%20OR%20%22iron%20status%22)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity%20OR%20adiposity)%20AND%20TITLE_ABS:(prospective%20OR%20cohort%20OR%20longitudinal)&format=json&pageSize=100&resultType=lite`
- **Tarih damgası:** 2026-11-04 (hitCount anlıktır; indeks değişir). `resultType=lite`, `pageSize=100`; ilk 100 kayıt başlık-düzeyinde elendi. Ek sorgu/EXT_ID/core doğrulama yapılmadı (TEK-sorgu görevi).

## SINIFLANDIRMA
- **D kodu:** **D4 (tavan)** — K12f gereği: Fig/Supplement düzeyinde doğrulanmayan tüm nicel bulgular D4 tavanını aşamaz. Adaylarda kohort/RKÇ sinyali lite-düzeyinde var, Fig/Tab doğrulanmadı → D4.
- **E kodu:** **E3 (tavan)** — maruziyet Fig-düzeyinde ölçülmedi/doğrulanmadı (ferritin/hepsidin kesit + inflamasyon-karışımı; doz/maruziyet karşılaştırması kurulamaz) → E3.
- **İlgili katman(lar):** L-kayıt (literatür-varlık taraması; L1–L10 biyoloji katmanına bulgu taşınmaz).
- **İlgili hipotez kartı/kartları:** VA-190 ferritin/hepsidin kartı takibi; bu kayıt H-kartına bulgu taşımaz.
- **Rakip model bağlantısı:** M-OBS/M-CIRC ayrımı yapılmadı; bu kayıt ferritin-lehine/aleyhine Fig-kanıtı üretmedi.
- **Tavan notu (tüm satırlara uygulanır):** **TERS-TAVANI** — obezite/inflamasyon→hepsidin/ferritin yönü dışlanmadan ferritin→adipozite nedenselliği kurulamaz; bazal-adipozite/inflamasyon ayarlı olmayan katsayı tavanı aşamaz. **CRP-ayar etiketi** — CRP/ultra-hassas-CRP/inflamasyon ayarlı model yoksa veya subset-only ise ferritin/hepsidin katsayısı VERİ sayılmaz; her satırda CRP-durumu ayrı yazıldı.

## TASARIM
- **Model sistemi:** insan-literatür taraması (deney değil). Bazal ferritin/hepsidin/iron-status + kilo/BMI/obezite/adipozite-sonlanımı + ileriye-dönük-izlem (prospective/cohort/longitudinal) üçlüsü arandı (kesitsel DEĞİL).
- **n:** sorgu-hitCount **957** + ilk-100 lite dilimi elendi; aday n'ler VERİ'de (lite/özet düzeyi; Fig DEĞİL).
- **Süre:** tarama-anlık (2026-11-04); aday izlem-süreleri VERİ'de lite/özet-düzeyinde (açılmadı).
- **Maruziyet / müdahale:** yok (tarama). Adayların kendi maruziyeti VERİ'de not edildi (bazal-ferritin/hepsidin; post-cerrahi-ferritin — sonuncusu TERS-TAVANI ile elendi).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** aday-içi karşılaştırma VERİ'de ayrı sütunda.
- **Randomizasyon:** yok (tarama düzeyi) · **Körleme:** yok.
- **Birincil sonlanım (bu taramanın):** "Fig/Tab düzeyinde doğrulanmış prospektif ferritin/hepsidin → kilo/BMI/yağ-değişimi var mı?" → **YOK (prospective-YOK, Fig-düzeyi)**.
- **Ölçüm yöntemi:** Europe PMC REST `search?query=...&format=json` (`hitCount` + `resultList[].pmid/title/pubType/hasSuppl`). Tam-metin/Fig okunmadı. Geri-çekilme taraması yapılmadı (core açılmadı).
- **Kayıt (registry) no ve protokol uyumu:** yok (registry sorgusu bu görevde yok).

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan-literatür taraması).
Hücre çalışması ise (§3.4): uygulanamaz.
> Not: bu kayıt prospektif-taraması olduğundan §3.3/§3.4 işletilmedi.

## VERİ  ⟵ *sayılar buraya; yorum yok*

K1 uyarısı: Aşağıdaki sayılar Europe-PMC-lite başlık/özet cümleleridir; lite/özet cümlesi VERİ değildir. Fig/Tab okunmadığı için tüm satırlar D4/E3 tavanında, iddia üretmez. **Her satırda TERS-TAVANI + CRP-ayar etiketi uygulanmıştır.**

**Fig-düzeyi prospektif ferritin→adipozite sayısı: YOK (explicit prospective-YOK).**

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bazal ferritin/hepsidin → izlemde kilo/BMI/yağ-değişimi (Fig/Tab, mutlak + baseline) | — | — | — | — | — | YOK (957 hitte Fig-düzeyi üçlü tamamlanmadı; TASLAK) |

### Aday tablosu (lite/özet düzeyi; VERİ DEĞİL — her satırda TERS-TAVANI + CRP-ayar)

| # | Aday (kaynak) | Tasarım / n (lite/özet; Fig DEĞİL) | Maruziyet (tavanlı) | Sonlanım (lite/özet; Fig DEĞİL) | TERS-TAVANI | CRP-ayar etiketi | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|---|
| R1 | Moreno-Navarrete-vd. 2023, Int J Mol Sci, Longitudinal Changes in SAT/VAT Volumetries Are Associated with Iron Status | prospektif 1-yıl MRI; n=131 bazal / 79 izlem; obezli/obezsiz sağlıklı; özet-düzeyi | bazal serum hepsidin + ferritin (transferrin/TIBC ters) | 1-yılda SAT/VAT artışı (iSAT/iVAT); özet: hepsidin β=0.406 p=0.007 (iSAT), β=0.306 p=0.04 (iVAT); ferritin p=0.02/0.01 — Fig doğrulanmadı → VERİ DEĞİL | TERS-TAVANI AÇIK: bazal-adipozite/inflamasyon→hepsidin/ferritin dışlanmadı; kadın + non-obez alt-grup ağırlıklı; ters-yön testi yok | CRP-ayar KISMİ (özet): ultrasensitif-CRP modelde kovaryat; ancak tam CRP-ayarlı Fig-tablosu açılmadı → CRP-ayarlı hüküm YOK (TASLAK) | PMID **36902180**; `hasSuppl=N` (lite). Fig/Tab açılmadı |
| R2 | 2026, J Invest Surg, The Effect of Ferritin on Weight Loss in Patients Undergoing Bariatric Surgery: A Prospective Cohort Study | prospektif kohort; bariatrik-cerrahi; n=135 (SG %86.7); 12-ay izlem; özet-düzeyi | 12-ay ferritin + Δ-ferritin (post-maruziyet; bazal-ferritin→kilo DEĞİL) | %TWL medyan 30.66, %EWL 88.44; özet: 12-ay ferritin→%EWL β=0.07 p=0.041; Δ-ferritin→%TWL β=-0.02 p=0.010 — Fig doğrulanmadı → VERİ DEĞİL | TERS-TAVANI ELER: cerrahi→kilo-kaybı→ferritin/inflamasyon-düşüşü; bazal-ferritin→kilo öngörüsü kurulmadı; post-maruziyet korelasyonu neden DEĞİL | CRP-ayar YOK (tam-kohort): hs-CRP yalnızca alt-grupta, anlamlı düşüş notu var; CRP-ayarlı ferritin→kilo katsayısı YOK → tavanı aşamaz | PMID **42179354**; `hasSuppl=N`. Fig/Tab açılmadı |
| R3 | de Cuevillas-vd. 2026, Nutrients, Baseline Ferritin and Body Composition as Correlates of Longitudinal Metabolic Changes During Energy-Restricted Mediterranean Intervention | enerji-kısıtlı Akdeniz-müdahalesi; fazla-kilolu 3 klinik koşul; boylamsal metabolik-değişim; lite-düzeyi | bazal ferritin + vücut-kompozisyonu (korelat; müdahale-içi) | metabolik-değişim (lite-detay yok; adipozite-değişimi üçlüsü lite-başlıkta kurulamadı) | TERS-TAVANI AÇIK: müdahale→kilo/metabolik-değişim→ferritin yönü ayrışmadı; bazal-adipozite karıştırıcısı | CRP-ayar BİLİNMİYOR (lite; Fig açılmadı) → hüküm YOK | PMID **42797027**, PMCID PMC13610525, `hasSuppl=Y` (açılmadı). Lite 2026-11-04 |
| E1–E97 (elenen ilk-100) | D0/yanlış-maruziyet/yanlış-sonlanım/kesitsel/derleme/preprint (Fig'e taşınmadı) | — | — | — | TERS-TAVANI ile elendi (obezite→demir/hepsidin ters-yön): örn. 42353970 pediatrik-obezitede Zn/Fe-inflamasyon kesitsel; 40332421 pediatrik-MetS'de ferritin-inflamasyon kesitsel; 39779726 obezitenin demir-metabolizmasına etkisi (ters-yön başlığı); 41932199 hepsidin→meme-kanseri-prognozu (sonlanım adipozite DEĞİL); 42822528 hepsidin→aşı-yanıtı (sonlanım adipozite DEĞİL); 42100998 demir→kanser-insidansı; 42481186/42436286/41703486 demir→GDM/preeklampsi (sonlanım adipozite DEĞİL); 42062773 akut-faz→KBH-insidansı (maruziyet ferritin/hepsidin DEĞİL); 39154180 hepsidin→mortalite/KV-olay (T2D; adipozite DEĞİL) | CRP-ayar eler: kesitsel ferritin-yüksekliği CRP-ayarsız inflamasyon-karışımlı (42353970, 40332421); prediyabet-küme demir-profili kohortu (42412350) CRP-ayarlı Fig olmadan taşınamaz | lite-dilim 2026-11-04: derleme (42884603 Peru-çerçeve; 39843408/39324337 meta/derleme), gebelik/infant dilimi (42353987, 38892681, 42451197, 40999656, 38048991 referans-değer kohortu), bariatrik-sonlanım-dışı (42120341, 42114438, 42295757, 41247876, 40726954), RCT-sekonder iştah/duygudurum (42061720; sonlanım adipozite DEĞİL), preprint (PPR866427 NHANES+MR — MR Fig açılmadı; PPR1266736, PPR1285541 vb.) prospektif-ferritin→adipozite üçlüsünü kurmuyor |

- **Dağılım ölçüsü:** lite/özet-düzeyinde SD/SEM/GA çekilmedi → dağılım-yok sayıldı.
- **Baz değer (baseline) ve mutlak ölçek:** (K8) hiçbir satırda lite-düzeyinde mutlak-ort/baz kurulamadı → K8 Fig-düzeyinde kurulamadı (R1/R2 özet-β'ları baz-ortamsız; VERİ DEĞİL).
- **Doz–yanıt (K4):** kurulamaz (Fig-eğrisi yok).
- **Zaman seyri:** kurulamaz (izlem-ara-ölçüm Fig'de doğrulanmadı; R1 1-yıl / R2 12-ay yalnızca özet-başlık düzeyi).
- **Etki büyüklüğü (standardize):** hesaplanmadı (Fig-SD yok).
- **Dropout / kayıp veri:** yok (tarama; R1 131→79 kaybı özet-düzeyi; kohort-kayıp Fig-düzeyinde çekilmedi).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı — K1).
- **Sorgu-izi:** tek-sorgu dizesi birebir yukarıda; 2026-11-04 anlık hitCount=957 geçerlidir, indeks zamanla değişir.
- **Geri çekilme:** çekilmedi (core açılmadı; lite `isRetracted` alanı yok).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-04 itibarıyla bu TEK-sorguda **Fig/Tab düzeyinde doğrulanmış prospektif ferritin/hepsidin → kilo/BMI/adipozite sayısı YOK (prospective-YOK, Fig-düzeyi)**. En-yakın 3 aday lite/özet-düzeyinde prospektif-sinyal taşır ancak hiçbiri Fig/Supplement-düzeyinde doğrulanmadı: R1 bazal-hepsidin/ferritin→1-yıl SAT/VAT artışı (n=131/79 MRI); R2 post-cerrahi-ferritin→%EWL/%TWL korelasyonu (n=135, 12-ay); R3 bazal-ferritin→boylamsal-metabolik-değişim (enerji-kısıtlı-müdahale).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu YOKLUK, prospektif-ferritin-ilişkisinin yokluğunu GÖSTERMEZ; yalnızca Fig-düzeyinde-doğrulanmış üçlünün bu tek-sorguda ilk-100 lite-dilimde bulunamadığını gösterir. R1 özet-β'larından (0.406/0.306) etki çıkarılamaz (K1 + TERS-TAVANI + CRP-borcu). R2'deki 12-ay-ferritin korelasyonu bazal-ferritin-öngörüsü DEĞİL (TERS-TAVANI eler). Kesitsel obez-ferritin-yüksekliği (42353970/40332421) akı-nedeni göstermez.
- **Nedensellik etiketi (K6):** **K6-uygulanamaz** (maruziyet-sonuç çifti Fig-düzeyinde yok; nedensellik kurulamaz). R1 tek-başına K6-alsaydı dahi TERS-TAVANI'nda **KORELE** tavanını aşamazdı (bazal-adipozite/inflamasyon ayarlı Fig yok); R2 KORELE'yi bile kuramaz (maruziyet post-sonlanım); R3 üçlüsü kurulmadı.
- **Ters nedensellik kontrolü (K7):** **Değerlendirilemez** (Fig-düzeyinde yön-testi yok; maruziyet-önceliği lite-iddiasından kurulamaz; Mendelian/geri-dönüş verisi bu taramada Fig-düzeyinde yok — PPR866427 MR-preprint Fig açılmadı). Mevcut en-yakın veri ters-yöne açıktır (obezite/inflamasyon→hepsidin/ferritin), K7'yi kapatmaz.
- **İnsana çeviri mesafesi:** çok-uzak — Fig-doğrulanmış prospektif-ferritin→adipozite karşılaştırması sıfırdır (Fig-düzeyi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- Moreno-Navarrete-vd. (R1, özet): Bazal hepsidin/ferritin 1-yılda SAT/VAT artışıyla ilişkili; transferrin/TIBC negatif; kadın + non-obez ağırlıklı; insülin-duyarlılığından bağımsız. Uyum: değerlendirilemez (Fig/Tab açılmadı; TERS-TAVANI + CRP-borcu açık).
- Bariatrik-ferritin kohortu (R2, özet): Serum ferritini kilo-kaybıyla pozitif ilişkili; izlem önerisi. Uyum: değerlendirilemez (Fig okunmadı; post-maruziyet + CRP-ayarsızlık nedeniyle bu kayıt sorusuna cevap vermez).
- de Cuevillas-vd. (R3, başlık): Bazal ferritin + vücut-kompozisyonu boylamsal metabolik-değişim korelatı (enerji-kısıtlı Akdeniz). Uyum: değerlendirilemez (Fig okunmadı; adipozite-sonlanımı lite-başlıkta kurulamadı).
- Elenen E-dilimi yazar-iddiaları bu kaydın konusu dışındadır; uyum-değerlendirmesi yapılmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Ana-sorgu TITLE_ABS-kısıtlıdır; başlık/özette geçmeyen kohort-BMI-verisini kaçırır. (2) 957 isabetin yalnızca ilk-100 lite-dilimi elendi; 857 isabet tek-tek elenmedi. (3) R1 131→79 kayıplı, kadın/non-obez-ağırlıklı; R2 bariatrik-post-maruziyet; R3 müdahale-içi-korelat — üçü de genel-popülasyon bazal-ferritin→serbest-yaşam-adipozite üçlüsü DEĞİL. (4) Ferritin akut-faz-reaktanıdır; CRP-ayarsız katsayı inflamasyon-karışımlıdır (TERS-TAVANI). (5) Core/EXT_ID doğrulama + geri-çekilme taraması yapılmadı (TEK-sorgu sınırı).
- **İstatistik sorunlar:** hitCount anlıktır; lite/özet-sayılarına CI/güç uygulanamaz. Sıfır-Fig-bulgusu, yokluğun-kanıtı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** fon-beyanı çekilmedi (tarama düzeyi) → değerlendirilemez.
- **Tekrarlanabilirlik (K10):** sorgu-dizesi + REST-URL + tarih birebir verildi; aynı REST ile tekrarlanabilir. Ancak indeks değişir; hitCount 2026-11-04 anlıktır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK; iddia-defterine satır yazılmadı — görev yasağı: ledger/Z/sentez/iddia/INDEX'e dokunulmadı).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (Fig-düzeyi YOK; aleyhte-kanıt taşınmadı).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (görev TEK-arama ile sınırlı; yeni okuma önerilmedi).
- **Açtığı veri açığı:** (1) R1-tam-metin Fig/Tab'de bazal-hepsidin/ferritin→Δ-iSAT/Δ-iVAT mutlak+baz+CRP-ayarlı tablo + supplement; (2) R2-tam-metinde bazal-ferritin→%TWL/%EWL Fig-tablosu + tam-kohort CRP-ayarlı model var mı; (3) R3-tam-metinde bazal-ferritin→adipozite-değişimi Fig-tablosu + CRP-ayar.
