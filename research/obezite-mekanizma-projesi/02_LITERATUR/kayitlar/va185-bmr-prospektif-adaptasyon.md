# VA-185 — BMR × kilo prospektif-bağ: tek-dize taraması (Fig/Tab üçlüsü)

> Kapsam notu: Bu dosyada YALNIZCA aşağıdaki tek arama-dizesi çalıştırıldı. Başka iş yapılmadı; deftere/ledger'a, Z-skoruna, senteze DOKUNULMADI. Omurga yeniden okunmadı. Sayı UYDURULMADI (K1); abstract VERİ sayılmaz.

## KÜNYE
- **Kayıt:** `02_LITERATUR/kayitlar/va185-bmr-prospektif-adaptasyon.md`
- **Tarih / tur:** 2026-11-04 / VA-185 prospektif
- **Soru:** BMR × kilo prospektif-bağı (adaptif termogenez / metabolik adaptasyon / REE)
- **Veritabanı:** Europe PMC REST (`resultType=core`)
- **Verilen tek dize (aynen):**
```
TITLE_ABS:(("adaptive thermogenesis" OR "metabolic adaptation" OR "resting energy expenditure") AND TITLE_ABS:(weight OR BMI OR obesity) AND TITLE_ABS:(prospective OR cohort OR randomized OR trial))
```
- **Çağrıda kullanılan eşdeğer (iç-içe TITLE_ABS düzeltmesi, tek çağrı):**
```
TITLE_ABS:("adaptive thermogenesis" OR "metabolic adaptation" OR "resting energy expenditure") AND TITLE_ABS:(weight OR BMI OR obesity) AND TITLE_ABS:(prospective OR cohort OR randomized OR trial)
```
- **Endpoint (sayfa 1):** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(...)&format=json&pageSize=25&resultType=core`
- **Dönen / isabit:** DÖNEN — `hitCount: 730`, sayfa 1'de 25 kayıt görüldü, damga 2026-11-04
- **Tam metin erişimi (bu tur):** yeni tam-metin açılmadı; Fig-sayıları va195 Fig-kaydından alıntı (PMC serbest tam-metin, K12f tavanıyla). Rosenbaum/Müller sayıları yazar-iddiası düzeyindedir (abstract/REST).

## SINIFLANDIRMA
- **D kodu:** D4 (arama-kaydı tavanı; kohort/RKÇ ayrımı bu dosyada hükme bağlanmaz — K12f)
- **E kodu:** E3 (protokol teyitsiz)
- **İlgili katman(lar):** L1 (enerji dengesi / ölçüm), L9 (adaptasyon)
- **İlgili hipotez kartı/kartları:** VA-185 (BMR × kilo prospektif-bağ)
- **Rakip model bağlantısı:** — (bu tarama iddia-defterine satır düşürmez)
- **Kural uyumu:** K1 (Fig/Tab-dışı sayı VERİ değil, uydurma yok); K8 (baz + mutlak ölçek B1'de); K12f (tavan D4/E3, iddia üretilmez)

## TASARIM
- **Model sistemi:** literatür taraması; hedef: insan prospektif kohort / RKÇ (BMR × kilo)
- **n:** 730 hit (sayfa 1: 25 kayıt tarandı); Fig/Tab üçlüsüne kalan çekirdek: B1 + B2 + B3 (aşağıda)
- **Süre:** tarama-anlık (2026-11-04); kohort izlem süreleri VERİ'de (B1: 6 yıl; B2: plato + 5-hafta leptin; B3: 1 hf aşırı-beslenme + 3 hf KR + 2 hf yeniden-beslenme / tarihsel 24 hf yarı-açlık + 20 hf toparlanma)
- **Maruziyet / müdahale:** yok (gözlemsel tarama)
- **Ölçüm yöntemi:** Europe PMC REST `resultType=core` + `EXT_ID:` ile PMID doğrulama + `isRetracted` geri-çekilme bayrağı taraması
- **Birincil sonlanım (tarama):** ölçüm-yöntemi + izlem-süresi + sonlanım üçlüsünü Fig/Tab düzeyinde taşıyan prospektif kayıtları ayıklamak

## VERİ

### V0. PMID doğrulama (Europe PMC REST, 2026-11-04; geri-çekilme taraması)

| PMID | Yıl | Başlık (kısa) | isRetracted | DOI |
|---|---|---|---|---|
| 27136388 | 2016 | Persistent metabolic adaptation 6 years after "The Biggest Loser" competition | yok | 10.1002/oby.21538 |
| 22535969 | 2012 | Metabolic slowing with massive weight loss despite preservation of fat-free mass (B1 30-hf kolu) | yok | 10.1210/jc.2012-1444 |
| 11994393 | 2002 | Low dose leptin administration reverses effects of sustained weight-reduction on EE (n=4) | yok | 10.1210/jcem.87.5.8628 |
| 16322796 | 2005 | Low-dose leptin reverses skeletal muscle, autonomic, and neuroendocrine adaptations (n=10) | yok | 10.1172/jci25977 |
| 18568078 | 2008 | Leptin reverses weight loss-induced changes in regional neural activity (fMRI) | yok | 10.1172/jci35055 |
| 26399868 | 2015 | Metabolic adaptation to CR and refeeding: Minnesota Starvation Experiment revisited (NCT01737034) | yok | 10.3945/ajcn.115.109173 |
| 9734736 | 1998 | Adaptive reduction in BMR in response to food deprivation (Minnesota yeniden-analizi) | yok | 10.1093/ajcn/68.3.599 |
| 33543573 | 2021 | Physiology of weight regain: Lessons from the classic Minnesota Starvation Experiment (derleme) | yok | 10.1111/obr.13189 |
| 42409173 | 2026 | POWELL-2 ergen 10-ay REE/AT-null (karşı-çapa) | yok | 10.1016/j.clnesp.2026.103463 |

- **Geri-çekilme notu:** Yukarıdaki 9 PMI'da `isRetracted` bayrağı YOK (2026-11-04 REST yanıtı).

### V1. B1 — Biggest Loser (Fig-sayıları; va195 Fig-kaydından alıntı, bu turda yeniden Fig açılmadı — K12f)

| Sonlanım | Bazal | 30 hf | 6 yıl | Kaynak (Fig/Tab) |
|---|---|---|---|---|
| Ağırlık | 148.9 ± 40.5 kg (n=14) | 90.6 ± 24.5 kg (−58.3 ± 24.9 kg, p<0.0001) | 131.6 ± 45.3 kg (30-hf'e +%45.3; bazale −%11.9 ± %16.8) | Tablo 1 + Fig 2A (va195) |
| FM / FFM | FM 73.4 ± 22.6 / FFM 75.5 ± 21.1 | FM 26.2 ± 13.6 / FFM 64.4 ± 15.5 | FM 61.4 ± 30.0 / FFM 70.2 ± 18.3 (FM-paydası ~%80 sabit, tercihli-yağ-regain YOK) | Tablo 1 + Fig 2B/C + Fig 3 (va195) |
| RMR ölçülen | 2607 ± 649 kcal/gün | 1996 ± 358 (−610 ± 483, p=0.0004) | 1903 ± 466 (−704 ± 427 vs bazal, p<0.0001; 30-hf'e p=0.3481 ns) | Tablo 1 + Fig 4A (va195) |
| Metabolik adaptasyon (ölçülen−öngörülen) | +29 ± 206 | −275 ± 207 (p=0.0061) | −499 ± 207 (p<0.0001; 30-hf→6-yıl artış p=0.0075) | Tablo 1 + Fig 4B (va195) |
| TEE (DLW) | 3804 ± 926 | 3002 ± 573 | 3429 ± 581 | Tablo 1 (va195) |
| İzlem-öncesi stabilite | — | — | 2-hf tartı eğimi −37.3 ± 84.6 g/gün (p=0.1; durağan) | Fig 1 (va195) |

- **Ölçüm-yöntemi (B1):** tartı (klinik + 2-hf Bluetooth) + DXA iDXA + endirekt kalorimetri (TrueOne, 12-sa açlık) + DLW (14-gün idrar, RQ 0.86 varsayımı) + TEF-varsayımlı PAEE türetmesi.
- **İzlem-süresi (B1):** 6 yıl, 3 nokta (bazal / 30-hf / 6-yıl).
- **Baz değer + mutlak ölçek (K8):** yukarıdaki bazal satırı (148.9 kg / FM 73.4 / FFM 75.5 / RMR 2607 / TEE 3804).

### V2. B2 — Rosenbaum-leptin (tasarım-üçlüsü; sayısal sonuç YAZAR İDDİASI'nda — K1)

| Kayıt | Ölçüm-yöntemi | İzlem-süresi | Sonlanım (Fig/Tab konumu) |
|---|---|---|---|
| 2002, PMID 11994393 (n=4) | vücut-kompozisyonu + endirekt kalorimetri + 24-sa EE hesabı; sabah 8 leptin replasmanı | %10-kayıpta stabil plato + 5-hafta leptin | TEE + tiroid (T3/T4) + leptin normalizasyonu |
| 2005, PMID 16322796 (n=10 yatan-hasta; 5E/5K) | kalorimetri + bisiklet-ergometre kas-verimi (10 W) + SNS/PNS blokajı + idrar katekolaminleri; likit-formül diyet | 3 koşul: başlangıç-kilo / %10-azaltılmış / %10-azaltılmış+leptin (plato başına) | TEE/NREE-kompozisyon ilişkisi (Fig 4) + kas-verimi GME + otonomik + tiroit |
| 2008, PMID 18568078 (n=6 yatan obez; fMRI) | gıda-görsel-uyaranlı fMRI (BOLD) | başlangıç + %10-azaltılmış (leptin vs plasebo) | beyin-bölgesel nöral yanıt (regülatuvar/hedonik) |

### V3. B3 — Minnesota (tasarım-üçlüsü; sayısal sonuç YAZAR İDDİASI'nda — K1)

| Kayıt | Ölçüm-yöntemi | İzlem-süresi | Sonlanım (Fig/Tab konumu) |
|---|---|---|---|
| Müller 2015, PMID 26399868 (n=32 nonobez erkek; NCT01737034) | kantitatif manyetik rezonans + tüm-vücut MRI + izotop-dilüsyon + nitrojen/sıvı-dengesi + REE | 1 hf +%50 aşırı-beslenme → 3 hf −%50 KR → 2 hf +%50 yeniden-beslenme | REE + AT + vücut-kompozisyonu + endokrin (insülin/leptin/T3/adiponektin) |
| Dulloo 1998, PMID 9734736 (Minnesota 32 erkek yeniden-analizi) | BMR + vücut-yağı/FFM (kontrol / S12 / S24 / R12) | 12 hf kontrol + 24 hf yarı-açlık + 12 hf kısıtlı-yeniden-beslenme | BMR-termojenez-indeksi (FFM+yağ-düzeltmeli) + yağ-deplesyon ilişkisi |
| Keys 1950 omurga + Dulloo 2021 derleme (PMID 33543573) | tarihsel BMR + kompozisyon + alım seyri (sistem-yaklaşımı) | 24 hf yarı-açlık + 20 hf toparlanma | yağsız-yağ bölüşümü + iştah/termogenez geri-bildirimleri |

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **YÖN-TAVANI — Satır A (kilo-kaybı-SONUCU adaptasyon; bu taramanın konusu):** B1'de aşırı-kayıp + 6-yılda RMR baskısı kalıcı (−499 ± 207 kcal/gün, tartı-durağan pencerede) ve 30-hf değerinden büyüktür; B2'de kilo-korumada TEE/NREE-kompozisyon ilişkisi + kas-verimi leptinle tabana döner; B3'te erken-KR'de AT ≈ 108 kcal/gün (REE düşüşünün ~%48'i; kompozisyon-düzeltmesi sonrası gerçek AT ~72 kcal/gün) ve ≤3 günde belirir. Üç kol da adaptasyonun kayıp-sonucu karşı-yanıt olduğunu taşır.
- **YÖN-TAVANI — Satır B (adaptasyon → kilo-ALIM nedeni; ayrı satır):** Bu taramada adaptasyonun geri-alımı ÖNGÖRDÜĞÜNE dair prospektif Fig-kanıtı YOKTUR. B1'de 30-hf adaptasyonu → geri-alım koreasyonu ns (r=−0.1); 6-yıl eşzamanlı korelasyon nedensellik değildir. B-nedeni bu dosyada hüküm DEĞİLDİR.
- **Ne gösteriyor:** Prospektif-bağ Fig-düzeyinde MEVCUTTUR (B1 6-yıl kalıcılık; B2 leptin-tersinirliği; B3 erken-AT kinetiği) — ancak bağlam-bağımlıdır (B1-aşırı-yarışma vs POWELL-2 ergen-10-ay-null ile gerilim: popülasyon × süre × kayıp-hızı heterojenitesi).
- **Ne göstermiyor:** Tipik-diyet popülasyonuna genelleme göstermez (B1 n=14 aşırı-kayıp; B2 n=4/10 yatan-plato; B3 nonobez erkek kısa-KR); alım-kanalını ayrıştırmaz (B1'de alım-kaydı yok); adaptasyon-yokluğu hükmü vermez.
- **Nedensellik etiketi (K6):** Satır A: KATKILI (manipülasyon + öncelik + doz-yönü var; yeterli/gerekli kurulamaz). Satır B: KORELE-NS / HÜKÜMSÜZ (öngörü-null).
- **Ters nedensellik (K7):** uygulanabilir (kilo-koruma çabası ↔ RMR-baskısı); ayrıştırıcı veri kısmi (öngörü-null + eşzamanlı-pozitif ayrışması; çaba/uyum ölçülmedi).

## YAZAR İDDİASI (ayrı tutulur, veri değildir)

- **B1 (Fothergill 2016):** "Metabolik adaptasyon uzun-dönemde sürer; çağdaş-kilo-düşürme çabasına karşı orantılı-ama-eksik yanıttır; 30-hf adaptasyonu regain'i öngörmedi." Veriyle uyumlu (va195 Fig-kanıtı); "set-point" dili yorumdur, ölçülmedi.
- **B2-2002 (Rosenbaum):** "Azalmış leptin, kilo-korumadaki endokrin/metabolik fenotipin bir kısmını açıklar; replasman-doz leptin TEE'yi (4/4 denekte) + T3/T4'ü normale döndürür." Yön B1/B3 ile uyumlu; n=4 olduğundan büyüklük-tavanlı (bu dosyada VERİ değil).
- **B2-2005 (Rosenbaum):** "Kilo-korumadaki TEE/NREE-kompozisyon ilişkisi + kas-verimi artışı (~%23 GME, 10 W) + SNS-tonusu + T4/T3 leptinle tabana döner; PNS artışı dönmez; REE/TEF'te kompozisyon-ötesi etki saptanmadı." Yazarın "görece-leptin-yetersizliği" çerçevesi veriyle yön-uyumlu; güç-düşük (n=10), bu dosyada VERİ değil.
- **B2-2008 (Rosenbaum fMRI):** "Kilo-kaybı-sonrası gıda-ipuçlarına nöral yanıttaki değişimlerin çoğu leptinle tersine döner." Davranışsal-kanal iddiasıdır; EE-sonlanımı değildir — Satır B'ye taşınmaz.
- **B3-2015 (Müller):** "Erken-kayıpta AT insülin-salınımı düşüşü + sıvı-dengesi ile ilişkilidir (r=0.92 / r=−0.90); SNS/leptin/ghrelin/T3 değişimleri AT ile ilişkili değildir." REE-kanalı iddiasıdır; B2-SNS-bulgusuyla yöntem-farkı notu düşülür (kısa-KR nonobez vs plato-leptin).
- **B3-1998 (Dulloo):** "Termojenez-baskılanması yağ-deplesyon derecesiyle ilişkilidir (r=0.5, p<0.01), FFM-deplesyonuyla değil; başlangıç-%yağ + kormik-indeks artık-varyansı öngörür." Antropometrik-yordayıcı iddiasıdır.
- **Veriyle uyum:** B1 Fig-kanıtlı uyumlu; B2/B3 yön-uyumlu ancak bu turda Fig-açılmadığı için iddia-tavanında (K12f).

## ZAYIFLIKLAR
- **Arama-özgüllüğü:** tek-dize TITLE_ABS OR-genişlemesi 730 hit (yüksek-geri-dönüş, düşük-özgüllük); sayfa-1 taraması + çekirdek-çapa (B1/B2/B3) yöntemiyle daraltıldı — yokluk-hükmü DEĞİL.
- **Fig-borcu:** bu turda yeni tam-metin/Fig açılmadı; B2/B3 sayıları VERİ sayılmaz (K1); B1 sayıları va195 Fig-kaydından alıntıdır, yeniden-doğrulama bu tura borç değil nottur.
- **Metodolojik tavanlar:** B1 n=14 tek-kol + kart-değişimi + TEF-varsayımı + düzeltmesiz-p'ler (va195 notu); B2 n=4/10 yatan-likit-formül (genelleme-tavanlı); B3 kısa-KR nonobez-erkek (ilaç-dönemi platosuna mesafeli); POWELL-2 abstract-düzeyi (tam-metin yok).
- **İstatistik:** B1 Fig 5 korelasyonları n=14 (CI geniş, raporlanmadı); B3 korelasyonları küçük-örnek (r=0.92 insülin bulgusu replikasyon ister).
- **Finansman/COI (K11, veriyi geçersiz kılmaz):** B1 NIH-intramural (COI yok beyanı, va195); B2/B3 bu turda teyit edilmedi.

## BAĞLANTILAR
- **Bu taramanın desteklediği iddia(lar):** YOK (bu tarama iddia-defterine satır düşürmez — K12f).
- **Bu taramanın zayıflattığı iddia(lar):** YOK (Satır B öngörü-null bir zayıflatma değil, kapsam-notudur).
- **Çekirdek Fig-kaynakları:** va195 Fig-kaydı (Fothergill 2016, Tablo 1–2 + Fig 1–5); Johanssen 2012 (PMID 22535969, B1 30-hf kolu); Rosenbaum 2002/2005/2008 (PMID 11994393 / 16322796 / 18568078); Müller 2015 (PMID 26399868) + Dulloo 1998/2021 (PMID 9734736 / 33543573); karşı-çapa Siroux POWELL-2 (PMID 42409173).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Johanssen 2012 tam-metin (30-hf bazal-kayıt); Rosenbaum 2005 Fig 4 + GME yöntem-eki; Müller 2015 supplement (organ-kütle + sıvı-dengesi tabloları); POWERS protokolü (PMID 41249847 — prospektif-karşılık).
- **Açtığı veri açığı:** VA-185 (ölçümlü-REE + bireysel-k + su-bölmesi ayrıştırmalı, alım-kayıtlı prospektif plato kohortu; Satır A/B ayrıştırmalı).
