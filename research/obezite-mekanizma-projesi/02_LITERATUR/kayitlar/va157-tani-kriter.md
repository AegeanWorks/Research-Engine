# ÇALIŞMA KAYDI — va157-tani-kriter (T405 Figür-düzeyi tanı-kriteri-tarihçesi + farkındalık-eğrisi)

> T405 tek-görev: MCAS tanı-kriteri-tarihçesi + farkındalık-eğrisi Figür düzeyinde tara (tanı-kayması-tavanı).
> Şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı. Abstract-cümlesi VERİ sayılmadı (K1).
> ledger / Z / sentez / chunk / INDEX / peer / trap dosyalarına dokunulmadı (bu kayıtta yazma yok, okuma-yok).

## KÜNYE
- **Başlık:** MCAS tanı-kriteri-tarihçesi (2010 öneri → 2012 consensus-1 → 2019 triptaz-formülü → 2020 consensus-2 → 2022 ECNM-AIM) + farkındalık-eğrisi (MarketScan 2017–2022 claims + California inpatient + doğrulama-kesitleri + LLM-spesifite) — tanı-kayması-tavanı kaydı
- **Yazarlar / yıl / dergi:** Çok-kaynaklı Figür-düzeyi derleme-kaydı (birincil iddia kaynağı yok; her sayı Fig/Tab-kaynaklı):
  1. Aleman ve ark. JAIP 2025;13(10):2855–2857 (MarketScan claims prevalans)
  2. Solomon & Khatri JACI 2024;155:213–218.e4 (konsensus vs alternatif spesifite + California ICD eğrisi)
  3. Valent ve ark. Int Arch Allergy Immunol 2012;157:215–225 (consensus-1)
  4. Valent ve ark. Int Arch Allergy Immunol 2019;180:44–51 (20%+2 gold-standard)
  5. Akin/Valent/Metcalfe JACI 2010;126:1099–1104.e4 (ilk öneri + 132-hasta serisi)
- **DOI / PMID:** Aleman PMID 40532872 PMCID PMC12439097 DOI 10.1016/j.jaip.2025.06.009 · Solomon PMID 39278360 PMCID PMC11700772 DOI 10.1016/j.jaci.2024.09.006 · Valent-2012 PMID 22041891 PMCID PMC3224511 · Valent-2019 PMID 31256161 PMCID PMC7115850 · Akin-2010 PMID 21035176 PMCID PMC3753019
- **Tam metne erişildi mi:** evet (5/5 PMC açık tam-metin 2026-11-06 okundu; sayılar yalnızca Fig/Tab/metin-tablodan alındı, abstracttan sayı alınmadı)
- **Supplement okundu mu:** evet (Solomon NIHMS2030915-supplement-1 varlığı kontrol edildi; Aleman Fig-E1/E2 PMC gömülü E-figler okundu; Valent-2012 Tablo 1–6 + Fig.1, Valent-2019 Fig.1+Tablo 1–2, Akin-2010 Tablo I–II + Fig.1 okundu)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T405 VA-157

## SINIFLANDIRMA
- **D kodu:** D4-tavan (gözlemsel claims-kesit + tanı-doğrulama kesitleri + hesaplamalı spesifite; randomize/nedensel yok — K12f gereği D4 aşılamaz)
- **E kodu:** yok · **Gerekçe:** kullanılan doz = yok (maruziyet yok, prevalans/kriter-kayması kaydı) ; insanda ölçülen aralık = prevalans/100.000 + triptaz ng/mL eşikleri ; oran = hesaplanamaz
- **İlgili katman(lar):** L9 (sınıflandırma/kodlama altyapısı + tanı-ölçüt geçerliği)
- **İlgili hipotez kartı/kartları:** H37 (histaminerjik modül / MCAS kolu — içerik eşleştirmesini ana oturum yapar, bu kayıt atama yapmaz)
- **Rakip model bağlantısı:** yok (eleme/tavan kaydı; M-EBM/M-CIM/M-PLV/M-UPF/M-LA/M-OBS/M-DEV/M-CIRC/M-MB/M-NEAT ataması yapılmadı)

## TASARIM
- **Model sistemi:** insan idari-claims (MarketScan Commercial 2009–2022, >260M yararlanıcı; California inpatient yatış) + insan sevk-kohortu doğrulama kesitleri (tam-metin içi ikincil alıntı) + konsensus-metin evrimi + LLM kümeleme-spesifite deneyi
- **n:** toplam MarketScan 2017–2022 sürekli-kayıtlı havuz (yıllık payda; 2022 standardize <65y ~275M tabanı, ~49.868 D89.40 + ~100.761 tüm-klonal/non-klonal) ; California inpatient yıllık yatış sayımları (Fig.1) ; doğrulama: 100 şüpheli (Buttgereit) + 703 şüpheli (Zaghmout) — tam-metin içi sayılar ; Akin-2010 132 sevk-hastası ; Solomon LLM 10.000 bootstrap × 6 model
- **Süre:** MarketScan 2017–2022 (6 nokta) ; California ICD-2016 sonrası yıllık ; kriter-tarihçesi 1988–2024
- **Maruziyet / müdahale:** yok (gözlemsel/tarihsel tarama); "maruziyet" yerine geçen: tanı-kriteri sürümü (2010 → 2012 → 2019 → 2020 → 2022) + ICD-10-CM kod-varlığı (D89.40 2016-10-01, D89.44 2021-10-01)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** (a) mastositoz kodu-trendi (SM/CM — aynı kod-sisteminde gerçek-insidans kontrolü), (b) SLE/Kawasaki/migren kriterleri (Solomon LLM kontrol-kriterleri), (c) hafif/lokal aktivasyon (Valent-2019 Fig.1b negatif-kontrol: MCAS-benzeri-olmayan mastositoz)
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (LLM tarafında model-ortalaması raporlandı, körleme yok)
- **Birincil sonlanım (önceden belirlenmiş):** (1) tanı-kriteri sürümlerinin Fig/Tab-eşiği kayması var mı? (2) kod-prevalans artışı gerçek-insidans mı / farkındalık-kodlama-kayması mı? (tavan-hüküm)
- **Ölçüm yöntemi:** ICD-10-CM kod-sayımı/100.000 (Fig.1/Fig.2/Fig.E1/E2) + serum total triptaz (fluoroimmune assay; 20%+2 formülü) + LLM tanı-olasılık dağılımı (Shannon/Bray-Curtis/cosine/edge-density)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz (registry taraması bu görevde yok; K9 sonlanım-kayması değerlendirilemedi — claims birincil-sonlanımı prevalans, obezite-sonlanımı yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanmaz
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanmaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanmaz
- [ ] Termonötralite belirtilmiş (___ °C) — uygulanmaz
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — uygulanmaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanmaz
- [ ] Her iki cinsiyet — uygulanmaz (insan claims: her iki cinsiyet Fig.E2'de var)

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — uygulanmaz
- [ ] Serum tipi/konsantrasyonu ___ — uygulanmaz
- [ ] O₂ gerilimi ___ % — uygulanmaz
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — uygulanmaz
- [ ] Hücre hattı + pasaj no ___ — uygulanmaz
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — uygulanmaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

### Tablo V1 — Tanı-kriteri-tarihçesi (Fig/Tab-eşikli, tam-metin)
| Yıl | Belge (tam-metin) | Kriter-eşiği (sayı) | Kaynak (Fig/Tab) |
|---|---|---|---|
| 1988 | Roberts — sistemik mast-hücre aktivasyonu kavram kökü | eşik yok (kavram) | Solomon-2024 tam-metin ref-listesi (kök-atıf) |
| 2007 | Akin Blood 110:2331-3 (idiyopatik anafilakside klonal alt-popülasyon) + Sonneck Int Arch 142:158-64 (MMAS kemik-iliği birikimi) | klonal azınlık gösterimi (sayı kohort-özel) | Akin-2010 tam-metin §Historical + Fig.1 (MMAS vs SM kemik-iliği); Solomon-2024 refs |
| 2010 | Akin/Valent/Metcalfe JACI 126:1099-1104.e4 — ilk MCAS önerisi | Tablo II: (1) ≥2 organ-sistemi epizodik semptom (deri/GİS/kardiyovasküler/solunum/nazo-oküler listeli), (2) anti-mediator yanıt, (3) bazal-üstü mediator artışı ≥2 atakta (bazal >15 ng/mL ise ≥1 atak), triptaz önerilen marker; (4) primer/sekonder dışlama. Seri: 132 sevk-hastasında 58 SM + 7 MMAS + 19 İA + 42 klonal-olmayan aktivasyon + 6 diğer | Akin-2010 PMC3753019 Tablo I, Tablo II, Fig.1 |
| 2012 | Valent Int Arch 157:215-225 — consensus-1 (3 kriter) | Tablo 2: (1) tipik semptom (Tablo 3: flushing %95, hipotansiyon %95, diyare %90 vb. konsensus-yüzdeli), (2) akut triptaz ≥ bazal×1.20 + 2 ng/mL (semptom-sonrası 4 sa içinde; örn. 10 ng/mL → >14 ng/mL), (3) histamin-reseptör blokeri/MC-hedefli yanıta major yanıt. Fig.1 algoritma: MCA ön-tanı → primer/sek/idioyopatik ayrımı. Tablo 4/5: primer/sek/idio + global 4-kategori | Valent-2012 PMC3224511 Tablo 2, Tablo 3, Tablo 4, Tablo 5, Fig.1 |
| 2019 (ilkbahar-güz) | Valent Int Arch 180:44-51 (20%+2 gold-standard) + Weiler AAAAI JACI 144:883-896 (kılavuz benimseme) | Fig.1a işleyen örnek: bazal 40.1/41.2 ng/mL → atak 71.3 ng/mL; eşik 41.2+8.24+2=51.44 ng/mL (aşıldı = MCAS-kriteri). Fig.1b: MCAS-benzeri şiddetli olayda tanı-artışı YAKALANDI, hafif/lokal semptomda YAKALANMADI (negatif-kontrol). Tablo 2 bazal-aralıklar: HαT 15–50, kutanöz 5–15, indolen-SM 15–200, ileri-SM 100–1000, MDS 10–50, AML 10–1000 | Valent-2019 PMC7115850 Fig.1a, Fig.1b, Tablo 1, Tablo 2 |
| 2020 | Afrin Diagnosis 8:137-152 PMID 32324159 — global consensus-2 (alternatif hat) | semptom-havuzu 153 (konsensus 18'e karşı) — sayı Solomon-2024 tam-metin Introduction'dan (konsensus-2 metin-tablosu ikincil) | Solomon-2024 tam-metin §Introduction (153 vs 18) |
| 2021–2022 | Gülen JAIP 9:3918-28 (kritik derleme) + Valent Hemasphere 5:e646 + Valent JAIP 10:1941-50 PMID 35623575 (ECNM-AIM ICD-10-CM-uyarlı sınıflama: D89.40 = kriteri-olmayan unspecified/MCAD-NOS, D89.41/42/43/49/44 eşlemeli) | D89.40 tanı-kriteri YOK (MCAD-NOS/şüphe kodu) — sınıflama-tablosu | Aleman-2025 tam-metin ref-1 + Discussion (D89.40 "without specific, validated criteria") |

### Tablo V2 — Farkındalık-eğrisi (claims + inpatient, Fig-düzeyi)
| Sonlanım | Kontrol (bazal) | Müdahale/son (mutlak) | Mutlak fark | % / kat fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Tüm mast-hücre-bozukluğu kodu prevalansı (MarketScan) | 2017: 10.5/100.000 | 2022: 36.9/100.000 (HAT-hariç 35.4) | +26.4 (+24.9) | ×3.5 | CI yok (tanımlayıcı claims) | Aleman-2025 tam-metin Results + Fig.1 |
| D89.40 unspecified (kriteri-olmayan) | 2017: 2.47/100.000 | 2022: 18.77/100.000 (standardize <65y 18.1 → ~49.868 hasta) | +16.30 | ×7.6 (~8-kat; metinde "8-fold") | — | Aleman Fig.2 + standardizasyon paragrafı |
| SM kodu (D47.02) | 2017: 0.81/100.000 | 2022: 4.37/100.000 | +3.56 | ×5.4 | — | Aleman Fig.2 |
| CM kodu (D47.01) | 2017: 0.70/100.000 | 2022: 5.90/100.000 | +5.20 | ×8.4 (~8-kat) | — | Aleman Fig.2 |
| Kadın tüm-kod prevalansı | 2017: 13.1/100.000 | 2022: 54.7 (HAT-hariç 52.4) | +41.6 | ×4.2 | — | Aleman Fig.E1 |
| Erkek tüm-kod prevalansı | 2017: 7.9/100.000 | 2022: 18.5 (HAT-hariç 17.7) | +10.6 | ×2.3 | — | Aleman Fig.E1 |
| 2022 yaş-cinsiyet piki | — | erkek <5y pik; kadın 40–44y pik; >15y her stratumda kadın>erkek | — | — | — | Aleman Fig.E2 |
| 2022 toplam yük (standardize) | — | tüm klonal+non-klonal 36.6/100.000 (~100.761); HAT-hariç 35.0 (~96.531) | — | — | direkt standardizasyon (2020 Census) | Aleman Results paragrafı |
| Muhafazakar iMCAS tahmini (doğrulama-oranıyla) | — | %2 varsayımı → 0.7/100.000; %4 → 1.5; %10 → 3.7 | — | — | varsayımsal (iddia değil, tavan) | Aleman Discussion |
| California inpatient idiyopatik-MCAS yatış kodu | ICD-2016 öncesi bazal | sonrası 12.6-kat artış; 1 yıl içinde yıllık SM-yatışını geçti; mastositoz hızı sabit | — | ×12.6 | — | Solomon-2024 Results + Fig.1 |
| 2018 harici 30M-hasta tahmini | — | 6.2/100.000 | — | — | birincil belgeye erişilmedi (Aleman-içi ikincil) | Aleman Discussion (Akin-2024 editoryali üzerinden) |

### Tablo V3 — Aleyhte-veri (tanı-kayması-tavanını dolduran; Fig-düzeyi, tam-metin)
| # | Aleyhte bulgu | Sayı (Fig-düzeyi) | Neden aleyhte (yorumsuz olgu) | Kaynak (Fig/Tab) |
|---|---|---|---|---|
| A1 | Prospektif doğrulama oranı çok düşük | şüpheli 100'de 2 (%2.0); şüpheli 703'te 31 iMCAS (%4.4 = 31/703) + 13 cMCAS | D89.40 artışı (%8-kat) doğrulanmış-iMCAS havuzuyla ölçeklenemez; kod≠tanı | Aleman tam-metin refs (Buttgereit Allergy 2022 PMID 35364617; Zaghmout JAIP 2024 PMID 38056692) + Solomon tam-metin ref-12 |
| A2 | Konsensus-dışı kriter spesifitesi düşük | Shannon 5.8 (alternatif) vs 4.6 (konsensus) p=0.004; Bray-Curtis 0.07 vs 0.19 p=0.004; ağ cosine 0.55 vs 0.86 (SLE-kontrol) p=0.0022; edge-density 0.06 vs 0.03 p=0.04; semptom 153 vs 18; anafilaksi rank 1 vs 115; SM rank 5 vs 41 (Tablo 1) | alternatif-kriterle üretilen diferansiyel konsensus-dışı hastalıklara dağılır; D89.40 şişkinliğinin mekanizması | Solomon PMC11700772 Fig.2, Fig.3A–J, Fig.4A–D, Tablo 1 |
| A3 | Kod-artışı klonal-kodlarda da paralel | SM ×5.4, CM ×8.4 (gerçek klonal insidans bu hızda artamaz) | artış gerçek-insidanstan çok kodlama-pratiği/farkındalık + droplet-PCR erişimi + merkezleşme etkisi | Aleman Fig.2 + Discussion |
| A4 | Cinsiyet-yaş örüntüsü başvuru-örüntüsü | kadın artışı ×4.2 vs erkek ×2.3; pik kadın 40–44 + erkek <5y | biyolojik doz-yanıt değil, sevk/kodlama kompozisyonu sinyali | Aleman Fig.E1 + Fig.E2 |
| A5 | Triptaz-formülü hafif/lokal olguyu YAKALAMAZ | Valent Fig.1b: hafif/lokal semptomda eşik-aşımı YOK; yalnızca şiddetli sistemik olayda VAR | retrospektif arşivden (tek-bazal, akut-ölçümsüz) yeniden-sınıflandırma yapılamaz; pre-1980/2020-öncesi seri kurulamaz | Valent-2019 Fig.1b + Tablo 1 |
| A6 | Sevklerin yarısından fazlası öz-sevk/internet | %56 öz-değerlendirme/internet-kaynaklı sevk; triptaz-yüksekliği %3, MC-hedefli kontrol %21 (Solomon ref-12 serisi) | farkındalık-eğrisi tanı-eğrisiyle karışır; kod-artışı hastalık-artışı okunamaz | Solomon tam-metin §Introduction (ref-12 Buttgereit-kohortu içinden) |
| A7 | MCAS-kodlu obezite kohortu YOK | MarketScan prevalans çalışması BMI/adipozite sonlanımı içermez (0 kohort) | farkındalık-eğrisi obezite-nedenselliğine taşınamaz | Aleman tam-metin Methods/Results (BMI-sonlanım yok) |

- **Dağılım ölçüsü:** SD / SEM / IQR MarketScan prevalanslarında raporlanmadı (tanımlayıcı claims-hızı; dağılım yok sayıldı). Solomon LLM tarafında ±1 SE bandı Fig.3H gri-şerit + Wilcox p'ler (Fig.3I–J, Fig.4B–C) Fig-düzeyinde alındı.
- **Baz değer (baseline) ve mutlak ölçek (K8):** K8 karşılandı — her hızda payda (sürekli-kayıtlı yararlanıcı) + bazal-yıl (2017) + mutlak/100.000 verildi; triptazda bazal+akut çifti Fig.1a'da (40.1/41.2 → 71.3, eşik 51.44). Paydasız %17 tahmini VERİ'ye alınmadı (K8-dışı).
- **Doz–yanıt (K4):** kurulamaz — kriter-sürümü "doz" değildir; kod-yılı monotonik artış gösterir (Fig.1/Fig.E1) ama bu farkındalık-eğrisidir, biyolojik doz-yanıt değildir.
- **Zaman seyri:** kod-yürürlük D89.40 2016-10-01 → eğri-başlangıcı 2017; 6 yıllık kesintisiz yükseliş (Fig.1/2/E1); California'da ICD-2016 sonrası 1. yılda SM-geçişi (Solomon Fig.1).
- **Etki büyüklüğü (standardize):** hesaplanmadı (prevalans-hızı; LLM tarafında standardize etki yerine Shannon/Bray-Curtis/cosine farkları Fig-düzeyinde alındı).
- **Dropout / kayıp veri:** claims-sürekli-kayıt koşulu (>12 ay) payda-dışı bırakır (kayıp-değil tanım); kohort-doğrulama kayıpları bu turda Fig-düzeyinde çekilmedi.
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig.E2 yaş-stratum mutlak-hızları (tepe-dışı çubuk-yükseklikleri) sayısallaştırılmadı — yalnızca pik-stratum + kadın>erkek örüntüsü alındı (aşırı-okuma yasağı).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor (tanı-kayması-tavanı):** (1) Kriter 2010'da öneri → 2012'de 3-kriter (20%+2 dahil) → 2019'da formül-validasyonu → 2022'de ECNM-AIM kod-eşlemesi (D89.40=kriteri-olmayan NOS) çizgisi Fig/Tab-düzeyinde sabittir. (2) Farkındalık-eğrisi iki bağımsız Fig-setinde aynı yöndedir: MarketScan D89.40 ×~8 (2.47→18.77) + toplam ×3.5 (10.5→36.9) ve California ×12.6 (SM sabitken). (3) Bu eğri gerçek-insidans eğrisi olarak OKUNAMAZ — tavan kilitleri: klonal-kodlar da ×5–8 arttı (A3), doğrulama %2–4.4'te kaldı (A1), alternatif-kriter spesifitesi konsensusun anlamlı altında (A2), sevk %56 öz-sevk (A6), hafif/lokal olgu formülle yakalanamaz (A5).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** kod-artışı ≠ MCAS-sıklığı artışı; %2–4 doğrulama-oranı ≠ popülasyon-prevalansı; 153-semptom kapsayıcılığı ≠ duyarlılık-artışı (tam-tersi: spesifite-kaybı); kadın-ağırlığı ≠ hormonal-nedensellik (başvuru-kompozisyonu alternatifi elenmedi).
- **Nedensellik etiketi (K6):** KORELE (tavan) · **Gerekçe:** zaman-önceliği (kod-2016 → artış-2017–2022) var ama üçüncü-değişken (farkındalık/kodlama-pratiği/merkezleşme/PCR-erişimi) elenemedi; SM/CM-paralel-artışı nedensel-okumayı çürütür, korelasyon-okumayı korur.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — soru: "hastalık arttı → kod arttı" mı, "kod-kriter gevşedi/farkındalık arttı → kod arttı" mı? Ayrıştırıcı veri: SM/CM-kod artışı + %2–4 doğrulama + 153-vs-18 spesifite-kaybı ikinci yönü destekler; ama kesin-yön için kod-dışı vaka-doğrulamalı insidans-serisi gerekir (yok).
- **İnsana çeviri mesafesi:** sıfır-mesafe (insan claims doğrudan) ama obeziteye çeviri YOK — MCAS-kodlu BMI/DXA kohortu bu taramada sıfır (A7); bu kayıt obezite-nedenselliğine taşınamaz.
- **Tanı-kayması hükmü (T405 tavanı):** 2020-öncesi standart tek-değildi (2010 öneri, 2012 consensus-1, iki-hatlı bölünme 2020'ye sürdü); 2022 ECNM-AIM D89.40'ı tanı-dışı bıraktı; 20%+2 akut+ Bazal-çifti gerektirir (arşivde yok). O yüzden geriye-dönük standart-MCAS serisi (özellikle kırılma-öncesi) yapısal-olarak kurulamaz; ileriye-dönük seri bile D89.40-validasyonsuz şişkinlikle sakatlanır. Farkındalık-eğrisi tanı-eğrisinin tavanıdır, tabanı değil.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Aleman ve ark. 2025'in iddiası:** mast-hücre-kodları 2017–2022'de ~3.5-kat arttı; sürükleyici D89.40 (kriteri-olmayan); kadın-ağırlıklı; konsensus-dışı kriterle uygunsuz kod-kullanımı olabilir; klinisyenler kodu kesin-tanıdıklarına saklamalı; ICD-revizyonunda D89.40 "Concern for mast cell activation" olmalı.
- **Solomon & Khatri 2024'ün iddiası:** alternatif-kriterler konsensus-kriterlerden ayrı tanı-kümesine yakınsar, değişken/tutarsızdır; aşırı-tanı riski taşır; MCAD-unspecified nihai-tanı sayılmamalı, ileri-araştırma gerekir.
- **Valent-2019'un iddiası:** 20%+2 tüm-bazal-aralıklarında (düşük/normal/yüksek/masif) çalışan sağlam gold-standard; hafif/lokal formu bilerek yakalamaz (özellik, eksiklik değil).
- **Veriyle uyumlu mu:** evet (kısmi-farkla) · **Fark nerede:** yazarlar "kod-artışı ≠ hastalık-artışı" der; bu kayıt ek olarak "o yüzden geriye-dönük obezite-serisi de kurulamaz + D89.40-validasyonsuz her retrospektif-seri baştan sakattır" der (yazarların söylemediği, Fig-birleşiminden çıkan tavan-hüküm).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Buttgereit-%2 / Zaghmout-%4.4 birincil-Fig'leri bu turda yeniden açılmadı — Aleman+Solomon tam-metin içi sayılar olarak alındı (abstract-değil ama birincil-Fig-değil; güç-zayıflığı açıkça yazıldı). (2) ICD-11 foundation-arama yapılmadı (bu kaydın kapsamı ICD-10-CM + kriter-tarihçesi). (3) MarketScan Medicaid/Medicare/65+ /sigortasız-dışıdır; payda ABD-geneli değildir. (4) Europe PMC REST ile yeni sorgu koşturulmadı (bu görev Fig-doğrulama görevidir, arama-değil). (5) Akin-2010 132-serisi tek-merkez sevk-serisidir, popülasyon-değildir.
- **İstatistik sorunları:** prevalans-hızlarına CI/güç verilmedi (tanımlayıcı); LLM p'leri Wilcox rank-sum (çoklu-karşılaştırma düzeltmeli) Fig-düzeyinde alındı, yeniden-hesaplanmadı; Fig.E2 çubuk-yükseklikleri sayısallaştırılmadı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Aleman: Iweala Allakos/Blueprint/Novartis danışmanı + Genentech ortak-yayını; Valent-2019: çok-yazarlı Novartis/Blueprint/Deciphera/Thermo-Fisher honorariumları (dipnotta); Solomon: Gates/NIAID/DoD fonları. Kod-sayımlarını geçersiz kılmaz.
- **Tekrarlanabilirlik (K10):** 5 PMC-ID + Fig/Tab-no + erişim-tarihi (2026-11-06) bu kayıtta; aynı PMC sürümlerinden tekrarlanabilir.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum doldurur; öneri: tanı-kayması-tavanı + Z1-yapısal-kapalılık çerçevesi)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum doldurur; NOT: "D89.40-artışı = MCAS-salgını" ve "pre-2020/1980-kırılmalı standart-MCAS serisi kurulabilir" tipindeki her iddia bu kayıtla elenir — kod 2016, kriter 2012, formül 2019, D89.40 tanı-dışı 2022)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Valent 2022 JAIP PMID 35623575 (D89.40-49 eşleme-tablosu birincil-Fig için); Gülen 2021 JAIP PMID 34166845 (kritik-derleme); Buttgereit Allergy 2022 PMID 35364617 + Zaghmout JAIP 2024 PMID 38056692 (birincil-Fig K8 çıkarımı için aday — bu turda açılmadı); Afrin Diagnosis 2020 PMID 32324159 (consensus-2 birincil-metin)
- **Açtığı veri açığı:** (1) D89.40-validasyonlu (20%+2 + bazal-çiftli) ileriye-dönük MCAS-kohortunda yıllık-insidans + DXA/BMI-boyuna seri YOK; (2) ICTRP/EU-CTR'de MCAS×ağırlık-birincil kayıt varlığı bu görevde taranmadı; (3) ICD-11 foundation/postkoordinasyon araması eksik.
