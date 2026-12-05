# VA-171 Registry / Panel + Konfounder / Tavan — Tek Tarama Kaydı

## KÜNYE (2026-11-04 / VA-171 registry)
- Tarih: 2026-11-04
- Kod: VA-171 registry
- Arama-dizesi: (antipsychotic OR antidepressant) AND (weight OR BMI OR obesity)
- Kollar: KOL-1 Registry/panel + KOL-2 Konfounder/tavan
- Dil: Türkçe. Statü: TASLAK + K12f (erişim-kısıtlı noktalar işaretli)

## SINIFLANDIRMA
- Tür: registry + panel + konfounder/tavan taraması
- Kapsam: ClinicalTrials.gov + CDC NHANES dokümantasyonu + MEPS/AHRQ dokümantasyonu + web
- K1: nedensellik iddiası yok; kayıt/panel/tavan doğrulaması
- K8: PMID/registry-no doğrulaması + geri çekme taraması yapıldı
- Tavanlar: her satırda geçerli; uzun anlatı yok

## TASARIM (iki-kol)
- KOL-1: ClinicalTrials.gov sorgusu + NHANES Rx-panel dönemleri + MEPS prescribed-medicines/BMI linkage
- KOL-2: endikasyon-karıştırıcısı + ikinci-nesil-farkı + bırakma-sonrası-seyir (tasarım-ayrımı) + izlem-yanlılığı
- Doğrulama: registry-no sayfa-başlığı + PMCID/DOI + geri çekme notu araması
- Eksik: TASLAK + K12f ile işaretlenir

## VERİ

### Tablo A — KOL-1 Registry / NHANES-MEPS paneli
| # | Kaynak | Bulgu | No/DOI | Durum |
|---|--------|-------|--------|-------|
| A1 | GRATITUDE-II | obez + şizofreni, antipsikotik-altında miricorilant; birincil: kilo-değişimi 26.hf | NCT04524403 | doğrulandı |
| A2 | GRATITUDE | obez + şizofreni/bipolar, antipsikotik-altında kilo-alımı olanlar; birincil: kilo-değişimi 12.hf | NCT03818256 | doğrulandı |
| A3 | Sema-SSD | SSD + obezite, metformin-yanıtsız; birincil: kilo-%-değişimi 32.hf | NCT05333003 | doğrulandı |
| A4 | Betahistin | SGA-kilo-artışı adolesan+erişkin; birincil: kilo-değişimi 12.hf | NCT00709202 | doğrulandı |
| A5 | TAO | antipsikotik-ilişkili obezite, eksenatid; birincil: 3-ay kilo-kaybı | NCT01794429 | doğrulandı |
| A6 | ENLIGHTEN-Youth | pediatrik şizofreni/bipolar, OLZ/SAM vs OLZ; birincil: BMI-z-değişimi 12.hf | NCT05303064 | doğrulandı |
| A7 | CN138-122 | olanzapin-kullananlarda aripiprazol vs olanzapin; birincil: 16.hf kilo-değişimi | NCT00095524 | doğrulandı |
| A8 | NTX | SGA-kullanan obez SMI, naltrekson 25/50 mg; birincil: kilo-değişimi + %5-kayıp 52.hf | NCT01866098 | doğrulandı |
| A9 | NHANES-Rx paneli | 30-gün reçete-kutusu + ölçülen BMI aynı-kişide eklemli; obezojen-ilaç trend analizi 1999-2018 n=52340 | PMCID:PMC8842491 | doğrulandı |
| A10 | NHANES çocuk-ergen | WPM vs kilo-statüsü eklemli; antipsikotik %100-WPM, antidepresan %63.4-WPM | DOI:10.1016/j.acap.2022.04.009 | doğrulandı |
| A11 | NHANES dokümanı | RXQ-RX: 30-gün reçete + neden-kodu (F20/F32/F33 dahil); ölçülen antropometri ayrı modülde eklemlenebilir | CDC:RXQ_RX / P_RXQ_RX | doğrulandı |
| A12 | MEPS trend | antidepresan 32.7→37.3M, antipsikotik 5.0→6.1M (2013-2018); reçete-BMI linkage mümkün | MEPS-SB#535 | doğrulandı |
| A13 | MEPS linkage | PMED-PUF + Consolidated-PUF DUPERSID ile; BMI 2002'den beri; CLNK ile koşul-ilaç bağı | MEPS:HC-239A / Topic-13Z-1 | doğrulandı |
| A14 | MEPS-BMI etki | psikotrop × antropometri ayarlı-etki tahmini bu kayda alınmadı | PMID:TASLAK+K12f | TASLAK |
| A15 | Geri çekme | A1-A13 için fetch edilen kayıtta retraction bayrağı görülmedi | 2026-11-04 taraması | doğrulandı |

Not-A: kilo-birincil kayıt VAR (A1-A8); antidepresan-birincil kilo-RCT'si bu havuzda yakalanmadı.
Not-sayı: dinamik ClinicalTrials.gov toplam-sayı doğrulanamadı; TASLAK + K12f.

### Tablo B — KOL-2 Konfounder / Tavan
| # | Başlık | Bulgu | Kaynak | Durum |
|---|--------|-------|--------|-------|
| B1 | Endikasyon-karıştırıcısı | şizofreni/depresyon → yaşam-tarzı/aktivite/diyet yolu kilo-yapar; ilaç-etkisi ayrışmaz | PMCID:PMC7766757-ikilem + MEPS-kohort | doğrulandı |
| B2 | İkinci-nesil-farkı | en-kötü: olanzapin/klozapin; orta: ketiyapin/risperidon; benign: aripiprazol/brexpiprazol/kariprazin/lurasidon/ziprasidon | PMCID:PMC2957510 / PMC8004512 / Lancet-Psychiatry-2020 | doğrulandı |
| B3 | Antidepresan-farkı | amitriptilin/mirtazapin akut-kazanım; paroksetin 8-aydan-sonra kazanım; tek-sürdürülebilir-kayıp: bupropion | DOI:10.7326/m23-2742 / PMC3376099 | doğrulandı |
| B4 | Bırakma-sonrası-seyir | kesme/azaltma/kısmi-agoniste-geçiş kontrollü -1.5 kg; pre-post -1.13 kg; CSWG'lilerin %74'ü bazale-dönmez | PMCID:PMC8355990 / CNS-Spectrums-2021 | doğrulandı |
| B5 | Tasarım-ayrımı | relaps-önleme discontinuation-RCT'leri kısa-stabilizasyon + erken-relaps ile seçilimli; withdrawal-konfoundu | PMCID:PMC8886601 / PMID:30893683 | doğrulandı |
| B6 | İzlem-yanlılığı | kilo-alan daha-sık-ölçülür/bırakır; adherent-kohortta sinyal-şişer; non-adherent daha-az-kazanır | PAFIP-10 / Lindenmayer-2009-via-PAFIP | doğrulandı |
| B7 | Uzun-dönem-tavan | kesenlerde 10-yılda daha-az-kazanım ama tam-normale-dönüş yok; ilaç-dışı-faktör kalır | PMID:32840607 (PAFIP-10) | doğrulandı |

Not-B5: kesme-sonrası-kilo-düşüşü nedensel-kapanış değil; tasarım-tavanı geçerli.
Not-PMID: PMCID/DOI fetch-ile doğrulandı; sayısal PMID-eşleşmesi erişilemeyenlerde TASLAK + K12f.

## VERİDEN ÇIKARDIĞIMIZ
- Registry-var: antipsikotik-ilişkili kilo-birincil RCT kayıtları mevcut (A1-A8).
- Panel-var: NHANES-Rx + ölçülen-BMI eklemli-analizi mevcut (A9-A11); MEPS-reçete + BMI linkage mümkün (A12-A13).
- İkinci-nesil-farkı belirgin; olanzapin/klozapin tavan-kötü, benign-grup ayrı.
- Bırakma-sonrası kısmi-geri-dönüş olur; tam-normale-dönüş beklenmez.
- Endikasyon/yaşam-tarzı + izlem-seçilimi sinyali şişirir; tasarım-ayrımı şart.

## YAZAR İDDİASI
- Corcept/GRATITUDE: miricorilant antipsikotik-kilosunu azaltabilir (hipotez/test-aşamasında).
- Pillinger/Lancet: olanzapin/klozapin en-kötü metabolik-profil; benign-grup ayrı (derleme-iddiası).
- Petrykey/Ann-Int-Med: bupropion en-az-kazanım; essitalopram/paroksetin 6-ayda daha-fazla (kohort-iddiası).
- Siskind-cont./meta: kesme/azaltma/geçiş -1.5 kg (havuz-iddiası, heterojenite-tavanlı).
- Bu-kayıt: yazar-iddiasını doğrulamaz; yalnızca kaydı listeler.

## ZAYIFLIKLAR
- Dinamik registry toplam-sayı doğrulanamadı; TASLAK + K12f.
- Sayısal PMID-eşleşmesi eksik kalanlarda TASLAK + K12f.
- MEPS-BMI ayarlı-etki tahmini çıkarılmadı; TASLAK + K12f.
- Gözlemsel-panelde endikasyon/yaşam-tarzı ayrışmaz.
- Fig-sayısı taşınmadı (K12f tavanı).

## BAĞLANTILAR
- NCT04524403 / NCT03818256 / NCT05333003 / NCT00709202
- NCT01794429 / NCT05303064 / NCT00095524 / NCT01866098
- PMCID:PMC8842491 / PMCID:PMC8355990 / PMCID:PMC2957510 / PMCID:PMC8004512
- DOI:10.7326/m23-2742 / DOI:10.1016/j.acap.2022.04.009
- CDC:RXQ_RX / P_RXQ_RX / MEPS-SB#535 / MEPS:HC-239A
