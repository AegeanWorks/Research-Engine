# ÇALIŞMA KAYDI (TASLAK) — VA-187 prospektif-kohort TEK-sorgu taraması (L2)

> ⚠ TASLAK — Fig/Supplement düzeyinde doğrulanmış prospektif GI→kilo sayısı YOK (prospective-YOK). Aşağıdaki sayılar abstract/Europe-PMC-core düzeyidir; K1 gereği VERİ sayılmaz, bu kayıttan İDDİA ÜRETİLMEDİ (K12f: abstract-düzeyi bulgu tabloya sayı/kimlikle girmez). Tam metin/Fig okunursa taslak kaldırılır.
> Şablon: `99_SABLONLAR/calisma-kaydi.md`. Figür+supplement-dışı sayı VERİ değildir.

---

## KÜNYE
- **Başlık:** VA-187 L2 — prospektif GI-kohort TEK arama-dizesi taraması (GI/GL + kilo/BMI/obezite/adipozite + prospektif/kohort/longitudinal)
- **Yazarlar / yıl / dergi:** tarama kaydı (deney değil); kaydeden: literature-swarm-worker / 2026-11-04
- **DOI / PMID:** yok (tarama kaydı; aday PMID'ler VERİ'de)
- **Tam metne erişildi mi:** hayır — yalnızca Europe PMC lite (ilk 25) + 3 adayda core üstverisi + abstract okundu; Fig/Tab okunmadı → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (Mogensen-2025 `hasSuppl:Y` kaydı var ancak supplement-PDF okunmadı; Neves-2026/Shyam-2025 `hasSuppl:N` + kapalı erişim)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T350-VA-187-L2 worker
- **Arama kaydı (TEK sorgu — verbatim):** Europe PMC REST, 2026-11-04. Sorgu: `TITLE_ABS:(("glycemic index" OR "glycemic load" OR "refined grain" OR "white rice") AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND TITLE_ABS:(prospective OR cohort OR longitudinal))` → hitCount **290**
- **REST URL:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:((%22glycemic%20index%22%20OR%20%22glycemic%20load%22%20OR%20%22refined%20grain%22%20OR%20%22white%20rice%22)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity%20OR%20adiposity)%20AND%20TITLE_ABS:(prospective%20OR%20cohort%20OR%20longitudinal))&format=json&pageSize=25&resultType=lite`
- **Tarih damgası:** 2026-11-04 (hitCount anlıktır; indeks değişir). `resultType=lite`, `pageSize=25`; ilk 25 kayıt tarandı. Aday doğrulama: `search?query=EXT_ID:<pmid>&format=json&resultType=core` (Mogensen-40999063 / Neves-42179114 / Shyam-39970054; her biri hit=1).

## SINIFLANDIRMA
- **D kodu:** **D4 (tavan)** — K12f gereği: Fig/Supplement düzeyinde doğrulanmayan tüm nicel bulgular D4 tavanını aşamaz. Adayların üçünde de kohort + GI-maruziyeti abstract-düzeyinde var, Fig/Tab doğrulanmadı → D4.
- **E kodu:** **E3 (tavan)** — maruziyet Fig-düzeyinde ölçülmedi/doğrulanmadı (FFQ-öz-bildirim; doz/maruziyet karşılaştırması kurulamaz) → E3.
- **İlgili katman(lar):** L-kayıt (literatür-varlık taraması; L1–L10 biyoloji katmanına bulgu taşınmaz).
- **İlgili hipotez kartı/kartları:** H01-bağımlılık-tavanı takibi (T350 §0); bu kayıt H-kartına bulgu taşımaz.
- **Rakip model bağlantısı:** M-UPF/M-EBM ayrımı yapılmadı (H01-tavanı: UPF/ED/protein/lif-ayarlanmamış GI-etkisi bağımsız-kanıt DEĞİL).
- **Tavan notu (tüm satırlara uygulanır):** **FFQ-TAVANI (D3z)** — FFQ-öz-bildirim GI/karbonhidrat maruziyeti D3z-tavanını aşamaz. **H01-TAVANI** — H01/UPF/ED/protein/lif-ayarlanmamış GI-karşılaştırması bağımsız-sürücü kanıtı DEĞİL; ayarlı-analiz tavan-aşımı değil tavan-belirtimidir.

## TASARIM
- **Model sistemi:** insan-literatür taraması (deney değil). GI/GL-maruziyeti + kilo/BMI/adipozite-sonlanımı + ileriye-dönük-izlem üçlüsünü taşıyan adaylar arandı (kesitsel DEĞİL).
- **n:** sorgu-hitCount **290** + ilk-25 lite dilimi elendi; aday kohort-n'leri VERİ'de (Mogensen 17.551 gebe; Neves 3.816; Shyam ~6.000 PREDIMED-Plus).
- **Süre:** tarama-anlık (2026-11-04); aday izlem-süreleri VERİ'de (18-yıl yavru-izlemi / çok-dalga CUME / 2-yıl PREDIMED-Plus).
- **Maruziyet / müdahale:** yok (tarama). Adayların kendi maruziyeti VERİ'de not edildi (FFQ-tavanlı).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** aday-içi karşılaştırma VERİ'de ayrı sütunda (MPMGI / alt-CQI-kantil / alt-pasta-servisi).
- **Randomizasyon:** yok (tarama düzeyi) · **Körleme:** yok.
- **Birincil sonlanım (bu taramanın):** "Fig/Tab düzeyinde doğrulanmış prospektif GI/GL/rafine-tahıl/beyaz-pirinç → kilo/BMI/yağ-değişimi var mı?" → **YOK (prospective-YOK, Fig-düzeyi)**.
- **Ölçüm yöntemi:** Europe PMC REST `search?query=...&format=json` (`hitCount` + `resultList.result[].pmid/title`) + aday-doğrulama `search?query=EXT_ID:<pmid>&format=json&resultType=core` (`publicationStatus`, `inEPMC/inPMC/hasPDF/hasSuppl`, DOI/PMC). Geri-çekilme için `publicationStatus`/`isRetraction` kontrolü. Tam-metin/Fig okunmadı (403/abonelik engeli dahil).
- **Kayıt (registry) no ve protokol uyumu:** yok (registry sorgusu bu görevde yok; K5c ayrı dalgada).

### Tasarım kontrol listesi
Hayvan (§3.3) / hücre (§3.4) uygulanamaz (insan-literatür taraması).
> Not: bu kayıt kohort-taraması olduğundan §3.3/§3.4 işletilmedi.

## VERİ  ⟵ *sayılar buraya; yorum yok*

K1 uyarısı: Aşağıdaki sayılar Europe-PMC-abstract/core cümleleridir; abstract cümlesi VERİ değildir. Fig/Tab okunmadığı için tüm satırlar K12f → D4/E3 tavanında, iddia üretmez. **Her satırda FFQ-TAVANI (D3z) + H01-TAVANI uygulanmıştır.**

| # | Aday (kaynak) | Tasarım / n (abstract) | Maruziyet (FFQ-tavanlı) | Sonlanım (abstract; Fig DEĞİL) | Mutlak + baz (K8; abstract) | FFQ-TAVANI (D3z) | H01-TAVANI | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|---|---|
| R1 | Mogensen-2025, EJCN, DNBC hedef-deneme-öykünmesi | gebe-kohort n=17.551; yavru-izlem 18-yaşa kadar; lineer-karma-model | HPLGI (yüksek-protein + düşük-GI) vs MPMGI (orta-protein + orta-GI); FFQ-gebelik-diyeti | yavru kilo/BMI 18-yaş | HPLGI-anne baz: gebelik-öncesi **+1,67 kg** ağırlık, **+0,49 kg/m²** BKİ (MPMGI'ye göre); GWG-farkı yok. Yavru 18-yaş: **+2,59 kg** ağırlık, **+0,72 kg/m²** BKİ (HPLGI vs MPMGI). SD/CI Fig'de yok → K8 eksik | FFQ-gebelik-GI + protein-birleşik-maruziyet; D3z-tavanını aşamaz | protein-GI-birleşikliği: GI-özgüllüğü YOK; H01/UPF-ayarı Fig'de doğrulanmadı → bağımsız-kanıt DEĞİL | PMID **40999063** (EXT_ID hit=1, ppublish, retract yok), DOI 10.1038/s41430-025-01666-2, PMCID PMC12580314, `hasSuppl:Y` (supplement okunmadı). Abstract/core 2026-11-04 |
| R2 | Neves-2026, IJFSN, CUME-Brezilya | longitudinal n=3.816 üniversite-kohortu; GLMM; kilo öz-bildirim-takipli | Karbonhidrat-Kalite-İndeksi (CQI: lif + GI + tam-tahıl-oranı + katı-KH-oranı); bazal-FFQ | ortalama-vücut-ağırlığı (zaman-içi) | En-üst-CQI-kantili: ortalama-ağırlık **exp(β)=0,95 (%95 GA 0,93–0,96, p<0,001)** (daha-düşük). Baz-kilo/BKİ mutlak-ort±SD abstract'ta yok → K8 eksik; lif/tam-tahıl/kompleks-KH alt-bileşenleri aynı-yönlü (abstract-sayı-detayı yok) | bazal-tek-FFQ + öz-bildirim-kilo; D3z-tavanını aşamaz | CQI-birleşik-göstergesi (lif/tam-tahıl/GI karışık): GI-özgüllüğü YOK; UPF/ED-ayarı Fig'de doğrulanmadı → bağımsız-kanıt DEĞİL | PMID **42179114** (EXT_ID hit=1, ppublish, retract yok), DOI 10.1080/09637486.2026.2673049, `inEPMC:N/inPMC:N/hasPDF:N/hasSuppl:N` (kapalı erişim; Fig doğrulanamadı). Abstract/core 2026-11-04 |
| R3 | Shyam-2025, J-Am-Nutr-Assoc, PREDIMED-Plus | longitudinal ~6.000 yaşlı-yüksek-KMR (≥50% kadın, fazla-kilo/obez); 2-yıl kilo/BKİ/bel + 1-yıl kan-belirteçleri; ISRCTN89898870 | makarna-tüketimi (düşük-GI-nişasta-vekil): kümülatif-ortalama FFQ, enerji-ayarlı (rezidü) + günlük-porsiyon; baz-kuru-makarna **9±7 g/gün (Y1), 8±6 g/gün (Y2)** | 2-yıl kilo/BKİ/bel-değişimi | her-ek-porsiyon-makarna (tam-ayarlı): kilo **−2,23 kg (%95 GA −3,47,−0,98)**, BKİ **−0,86 kg/m² (−1,27,−0,34)**, bel **−1,92 cm (−3,46,−0,38)**. Eşdeğer-porsiyon beyaz-ekmek/beyaz-pirinç/patates→makarna-ikamesi aynı-yönlü (abstract-sayı-detayı Fig'de doğrulanmadı). Diğer-sonlanımlarla ilişki-yok (abstract) | kümülatif-FFQ + düşük-miktar-alımı (tavan-etkisi); D3z-tavanını aşamaz | Akdeniz-diyeti-bağlamı + UPF/ED-ayarı Fig'de doğrulanmadı → bağımsız-GI-kanıtı DEĞİL; ikame-analizi yön-tavanlı | PMID **39970054** (EXT_ID hit=1, ppublish, retract yok), DOI 10.1080/27697061.2025.2463454, `inEPMC:N/inPMC:N/hasPDF:N/hasSuppl:N` (kapalı erişim; Fig doğrulanamadı). Abstract/core 2026-11-04 |
| E1–E22 (elenen ilk-25) | D0/yanlış-sonlanım/yanlış-tasarım (Fig'e taşınmadı) | — | — | — | — | FFQ-TAVANI + H01-TAVANI elenenlerde de arandı; Fig'e taşınacak sayı yok | — | lite-dilim 2026-11-04: derleme/vaka-kontrol/kesitsel/kanser/KV-olay/over-rezervi/TyG-BMI/metabolik-sendrom-prevalansı vb. prospektif-GI→kilo üçlüsünü kurmuyor (örn. 40708780 vaka-kontrol; 41192848 kesitsel; 42265191/38814364 KV/kanser-sonlanımlı; 42517082/42963492 derleme) |

- **Dağılım ölçüsü:** R3'te ortalama±SD (makarna g/gün) + %95 GA (etki) abstract-düzeyinde var; R1'de +kg/+BKİ farkları noktasal (SD/GA abstract'ta yok); R2'de exp(β)+%95 GA var. Hiçbiri Fig-düzeyinde doğrulanmadı → dağılım-yok sayıldı.
- **Baz değer (baseline) ve mutlak ölçek:** (K8) R1 kısmi-baz (+1,67 kg / +0,49 BKİ anne-farkı; yavru mutlak-ort yok); R2 baz-yok; R3 baz-alım-ort±SD var (9±7 / 8±6 g/gün) ancak baz-kilo/BKİ mutlak-ort abstract'ta yok → K8 hiçbir satırda Fig-düzeyinde kurulamadı.
- **Doz–yanıt (K4):** kurulamaz (Fig-eğrisi yok; R2 kantil-sinyali + R3 porsiyon-sinyali abstract-düzeyinde, Fig-doğrulanmadı).
- **Zaman seyri:** R1 18-yıl; R2 çok-dalga (dalga-sayısı Fig'de doğrulanmadı); R3 2-yıl kilo + 1-yıl kan-belirteci (ara-ölçüm Fig'de doğrulanmadı).
- **Etki büyüklüğü (standardize):** hesaplanmadı (Fig-SD yok).
- **Dropout / kayıp veri:** yok (tarama; kohort-kayıp Fig-düzeyinde çekilmedi).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı — K1).
- **Sorgu-izi:** tek-sorgu dizesi birebir yukarıda; 2026-11-04 anlık hitCount=290 geçerlidir, indeks zamanla değişir.
- **Geri çekilme:** doğrulanan 3 PMID'in (40999063, 42179114, 39970054) hiçbirinde `isRetraction`/geri-çekilme notu görülmedi (`publicationStatus` ppublish).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-04 itibarıyla bu TEK-sorguda **Fig/Tab düzeyinde doğrulanmış prospektif GI→kilo/BMI/adipozite sayısı YOK (prospective-YOK, Fig-düzeyi)**. En-yakın 3 aday (R1/R2/R3) abstract-düzeyinde prospektif-sinyal taşır ancak hiçbiri Fig/Supplement-düzeyinde doğrulanmadı: R1 protein-GI-birleşik + maternal-aktarım; R2 CQI-birleşik-göstergesi + öz-bildirim-kilo; R3 düşük-miktar-makarna + Akdeniz-bağlamı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu YOKLUK, prospektif-GI-ilişkisinin yokluğunu GÖSTERMEZ; yalnızca Fig-düzeyinde-doğrulanmış üçlünün bu tek-sorguda ilk-25 + 3-core-doğrulamada bulunamadığını gösterir. Abstract'taki "+2,59 kg / exp(β) 0,95 / −2,23 kg" cümlelerinden etki çıkarılamaz (K1). R1'deki +2,59 kg "düşük-GI-yararı" DEĞİL (HPLGI-yönü ters-yönlü + protein-karışımlı). R2/R3'teki düşük-ağırlık-sinyalleri GI-özgüllüğü DEĞİL (CQI/makarna-birleşik-vekil + H01-ayarlanmamış).
- **Nedensellik etiketi (K6):** **K6-uygulanamaz** (maruziyet-sonuç çifti Fig-düzeyinde yok; nedensellik kurulamaz). R1/R2/R3'ün her biri tek-başına K6-alsaydı dahi FFQ-D3z + H01-tavanında **KORELE** tavanını aşamazdı (deneysel-manipülasyon yok + birleşik-maruziyet).
- **Ters nedensellik kontrolü (K7):** **Değerlendirilemez** (Fig-düzeyinde yön-testi yok; maruziyet-önceliği abstract-iddiasından kurulamaz; Mendelian/müdahale verisi bu taramada yok).
- **İnsana çeviri mesafesi:** çok-uzak — Fig-doğrulanmış prospektif-GI→kilo karşılaştırması sıfırdır (Fig-düzeyi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- Mogensen-vd. (R1): gebelikte HPLGI-diyeti 18-yaş yavru-ağırlık/BKİ ile pozitif-ilişkili; maternal-diyet-kompozisyonu uzun-dönem-büyüme/obezite-riski için önemli olabilir. Uyum: değerlendirilemez (tam-metin/Fig okunmadı).
- Neves-vd. (R2): yüksek-CQI zaman-içi daha-düşük-ortalama-ağırlıkla ilişkili; makro-besin-kalitesi önerilerini destekler. Uyum: değerlendirilemez (kapalı erişim; Fig okunmadı).
- Shyam-vd. (R3): beyaz-ekmek/beyaz-pirinç/patatesin eşdeğer-porsiyon-makarnayla-ikamesi yaşlı-Akdeniz-fazla-kilo/obezlerde 2-yıl KMR-azalmasına yardım edebilir. Uyum: değerlendirilemez (kapalı erişim; Fig okunmadı).
- Elenen E-dilimi yazar-iddiaları bu kaydın konusu dışındadır; uyum-değerlendirmesi yapılmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Ana-sorgu TITLE_ABS-kısıtlıdır; başlık/özette geçmeyen kohort-BMI-verisini kaçırır. (2) 290 isabetin yalnızca ilk-25 lite-dilimi + 3-core ile elendi; 265 isabet tek-tek elenmedi. (3) R1 maternal-maruziyet → yavru-sonlanım (doğrudan-yetişkin-kilo DEĞİL); R2 öz-bildirim-kilo; R3 düşük-miktar-alım + Akdeniz-bağlamı — üçü de GI-özgül-maruziyet DEĞİL. (4) T271-omurgası + K5a (Wan/Lim) bilerek okunmadı (görev yasağı); zincir-bağı kurulmadı.
- **İstatistik sorunlar:** hitCount anlıktır; abstract-sayılarına CI/güç uygulanamaz. Sıfır-Fig-bulgusu, yokluğun-kanıtı değildir. R1'de anne-baz-farkı (+1,67 kg) karıştırıcı-uyarısıdır (denge-bozukluğu).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** fon-beyanı çekilmedi (tarama düzeyi) → değerlendirilemez.
- **Tekrarlanabilirlik (K10):** sorgu-dizesi + REST-URL + tarih + EXT_ID-doğrulamalar birebir verildi; aynı REST ile tekrarlanabilir. Ancak indeks değişir; hitCount 2026-11-04 anlıktır. Europe-PMC 403/abonelik-engeli (Mogensen-HTML 403; Neves/Shyam kapalı) tekrar-erişimi kısıtlar.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK; iddia-defterine satır yazılmadı — görev yasağı: ledger/Z/sentez/iddia/INDEX'e dokunulmadı).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (Fig-düzeyi YOK; aleyhte-kanıt taşınmadı).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (görev TEK-arama ile sınırlı; yeni okuma önerilmedi).
- **Açtığı veri açığı:** (1) R1-tam-metin Tablo/Fig'de HPLGI-vs-MPMGI 18-yaş +2,59 kg/+0,72 BKİ'nin Fig-düzeyinde doğrulanması + protein-ayrıştırması; (2) R2-CUME tam-metninde CQI-kantil mutlak-kilo/BKİ-bazı + öz-bildirim-doğrulaması; (3) R3-PREDIMED-Plus tam-metninde porsiyon-başı −2,23 kg/−0,86 BKİ Fig-tablosu + H01/UPF-ayarlı-ikame-analizi.
