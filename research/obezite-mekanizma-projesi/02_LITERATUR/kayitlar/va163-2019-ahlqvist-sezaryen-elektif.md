# ÇALIŞMA KAYDI — va163 Ahlqvist elektif-acil-sezaryen

> Karşı-kanıt zinciri kaydı (va163): ELEKTİF-vs-ACİL ayrımlı + maternal-BMI ayarlı + tam-kardeş sabit-etkili register-kohortu; ham-pozitif sinyal ayarlamayla TAMAMEN NULL'a sönümleniyor (elektif ve acil ikisi de).
> Europe PMC sorgusu (damga 2026-11-04): TITLE_ABS:(cesarean OR caesarean) AND TITLE_ABS:(obesity OR BMI OR overweight) AND TITLE_ABS:(child* OR offspring) AND TITLE_ABS:(prospective OR cohort OR longitudinal) — bu kayıt sorgu-kümesinden seçildi; PMID/DOI Europe PMC core-kayıt ile doğrulandı.
> Sibling-pair önceliği: tam-kardeş fixed-effects (multinomial S7 + lineer S8) içerir; elektif/acil ayrımı bu serideki TEK büyük-ölçekli kayıttır.

---

## KÜNYE
- **Başlık:** Elective and nonelective cesarean section and obesity among young adult male offspring: A Swedish population-based cohort study
- **Yazarlar / yıl / dergi:** Ahlqvist VH, Persson M, Magnusson C, Berglind D / 2019 / PLoS Medicine 16(12):e1002996
- **DOI / PMID:** 10.1371/journal.pmed.1002996 / PMID 31809506 (PMCID PMC6897402; Europe PMC core-kayıt ile doğrulandı 2026-11-04)
- **Tam metne erişildi mi:** evet (PMC açık erişim tam metin; Tablo 1–2 + metin-içi S-tabloları doğrulandı — abstract'tan sayı alınmadı)
- **Supplement okundu mu:** evet (S1–S11 listelendi; S4 havuzlanmış-CS, S5 ikili-obezite, S6 sürekli-BMI, S7 diskordant-kardeş multinomial, S8 kardeş-lineer, S11 BMI-tek-ayar; Europe PMC hasSuppl Y)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va163 (literatür okuma alt-ajanı)

## SINIFLANDIRMA
- **D kodu:** D4 önerisi (total-popülasyon register-kohortu + tam-kardeş fixed-effects; maruziyet Medical Birth Register, sonlanım askerlik-yoklaması ölçümü — ana oturum hükmeder; GUIDELINE §3.1)
- **E kodu:** E1 önerisi · **Gerekçe:** kullanılan doz = sezaryen-tipi (elektif/acil, ikili) ; insanda ölçülen aralık = kohort-içi %8,5 sezaryen (elektif %4,3 + acil %4,2) ; oran = 1 kat (gözlemsel)
- **İlgili katman(lar):** L1 (popülasyon fenotipi: genç-erişkin obezite/BMI)
- **İlgili hipotez kartı/kartları:** H— (sentez ekibince; sezaryen → offspring-adiposite nedensel kartına ALEHTE veri)
- **Rakip model bağlantısı:** M-OBS (gözlemsel; endikasyon-karıştırıcısı elektif/acil-ayrımı + kardeş-içi ile test edilmiş)

## TASARIM
- **Model sistemi:** insan popülasyonu; İsveç register-linkage (Askerlik Yoklama + Medical Birth Register + Multi-Generation + nüfus/konut-sayımları); 1982–1987 doğumlu TEKİL erkekler, yoklama-medyan 18 yaş; maternal yaş-ort 28,5±4,9, prepregnancy-BMI-ort 21,9±3,0
- **n:** toplam 97.291 (vajinal 89.024 ; elektif 4.147 ; acil 4.120) ; eşleşen tam-kardeş 9.676 ; diskordant-kardeş multinomial-FE 3.346 ; lineer-FE 9.676 ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** doğum 1982–1987 → 2006-öncesi yoklama (median 18 yaş); tek-tarama sonlanımı
- **Maruziyet / müdahale:** doğum-şekli (MBR): (1) vajinal, (2) elektif-sezaryen = prelabor, (3) acil-sezaryen = eylem-başlangıcı-sonrası; duyarlılıkta enstrümantal-vajinal ayrımı (S2)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** vajinal doğum = AÇIK referans (tüm modellerde ref)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (idari kayıt + standardize-yoklama-ölçümü)
- **Birincil sonlanım (önceden belirlenmiş):** WHO-BMI-kategorisine göre obezite (≥30; referans normal 18,5–24,9; multinomial RRR) — klinik-trials.gov NCT03918044 ön-kayıtlı
- **Ölçüm yöntemi:** yoklamada hemşire/doktor-gözetimli standardize terazi + stadiometre → BMI kg/m² (ölçüm-hatası düşük)
- **Kayıt (registry) no ve protokol uyumu:** NCT03918044 gözlemsel-olarak kayıtlı (17-04-2019); analiz-planı önceden yazıldı (K9 uyumlu)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan register-kohortu — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Obezite prevalansı (ham) | vajinal %4,9 (%95 GA 4,7–5,0; 4.334/89.024) | elektif %5,5 (229/4.147); acil %5,6 (231/4.120) | +0,6 / +0,7 puan | — | elektif-vs-vajinal p=0,057; acil p=0,032 | Tablo 1 |
| Ort BMI (ham) | vajinal 22,8 (SD 3,6) | elektif 23,0 (SD 3,8, p=0,010); acil 23,1 (SD 3,8, p<0,001) | +0,2 / +0,3 | — | — | Tablo 1 |
| Ham RRR obezite-vs-normal | vajinal ref 1,00 | elektif 1,14; acil 1,17 | — | — | elektif %95 GA 0,99–1,30, p=0,069; acil 1,02–1,34, p=0,027 | Tablo 2 (ham) |
| **Ayarlı RRR obezite-vs-normal (birincil)** | **vajinal ref 1,00** | **elektif 1,02; acil 0,96** | **—** | **—** | **elektif %95 GA 0,88–1,18, p=0,826; acil 0,83–1,10, p=0,532** | **Tablo 2 (ayarlı)** |
| Ayarlı RRR fazla-kilo-vs-normal | vajinal ref | elektif 0,99; acil 0,99 | — | — | elektif 0,90–1,08, p=0,818; acil 0,90–1,08, p=0,764 | Tablo 2 (ayarlı) |
| Havuzlanmış-CS ayarlı RRR obezite | vajinal ref | tüm-CS 0,98 | — | — | %95 GA 0,89–1,09, p=0,775 | S4 |
| İkili-obezite (BMI≥30 vs <30) ayarlı | vajinal ref | elektif 1,02; acil 0,96 | — | — | elektif p=0,772; acil p=0,603 (metin; GA S5) | S5 |
| Sürekli-BMI ort-fark ayarlı | vajinal ref | elektif +0,05; acil +0,02 kg/m² | +0,05 / +0,02 | — | elektif %95 GA −0,06–0,16, p=0,338; acil −0,09–0,14, p=0,675 | S6 |
| Yalnızca-maternal-BMI-ayarlı RRR | vajinal ref | elektif 0,99; acil 1,01 (ham 1,14→0,99; 1,17→1,01) | — | sönüm %15 / %16 | S11 | S11 |
| **Diskordant-kardeş FE multinomial (n=3.346)** | **vajinal-kardeş ref** | **acil-fazla-kilo RRR 1,99 (%95 GA 1,05–3,77, p=0,04); diğer tüm FE-tahminleri null** | — | — | **S7** | **S7** |
| Tam-kardeş FE lineer BMI (n=9.676) | vajinal-kardeş ref | null (anlamlı-fark yok) | — | — | S8 | S8 |

- **Dağılım ölçüsü:** %95 GA (multinomial/lojistik/lineer; kardeş-kümelenmesine robust-sandviç SE); prevalans %95 GA'lı
- **Baz değer (baseline) ve mutlak ölçek:** (K8) obezite %4,9 (4.794/97.291); ham-fark yalnızca +0,6/+0,7 puan; ort-BMI-farkı +0,2/+0,3
- **Doz–yanıt (K4):** uygulanamaz (ikili maruziyet); elektif-vs-acil gradingi doz-vekilidir → İKİSİ de null (gradyan yok)
- **Zaman seyri:** tek-tarama (median 18 yaş); preterm-dışı/at-term-kısıt + gestasyon-ayarsız modeller sonucu değiştirmedi (S9)
- **Etki büyüklüğü (standardize):** raporlanmadı; ayarlı RRR'ler 0,96–1,02 bandında (null); sürekli-farklar <0,1 kg/m²
- **Dropout / kayıp veri:** yoklama-verisiz 76.410 + kovaryet-eksik 55.826 dışlandı (229.632 → 97.291, %42 tutuldu); yazar karşılaştırdı (S1: ebeveyn-üniversite tutulanlarda %41,5 vs eksiklerde %36,1); ITT yok
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 akış-şeması (örneklem-türetimi); S2 enstrümantal-vajinal ayrımı ana-sonucu değiştirmedi (sayısız özet); gestasyonel-kilo-alımı alt-örneği (n=96.050) + önceki-sezaryen-ayarlaması tutarlı-null (S3)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Ham-pozitif (özellikle acil 1,17) ayarlamayla tamamen sönümleniyor (elektif 1,02 + acil 0,96, ikisi de null); en çok sönümleyen tek-kovaryet maternal-prepregnancy-BMI (%15–16); havuzlanmış-CS 0,98 + sürekli-BMI + ikili-obezite + kardeş-lineer hep null. Elektif/acil GRADYANI YOK → endikasyona-bağlı-mekanik (stres/mikrobiyota-maruziyeti) öyküsü bu veride desteklenmiyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Sezaryen korur" göstermiyor (acil 0,96 GA 0,83–1,10 null). Kardeş-FE'deki TEK anlamlı (acil-fazla-kilo 1,99) nedensellik-kanıtı DEĞİL — küçük-diskordant-örnek + paylaşılmayan-konfounder + ölçüm-tartışmasıyla yazarın kendisi "konfounder" yorumu yapıyor; obezite-sonlanımında FE null.
- **Nedensellik etiketi (K6):** KORELE (öneri — ana oturum hükmeder) · **Gerekçe:** maternal-BMI + kardeş-kontrolü sonrası etki-kalmıyor; kalan tek-sinyal izole-fazla-kilo ve tutarsız
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (doğum → 18-yaş; ayrıştırıcı veri yok)
- **İnsana çeviri mesafesi:** doğrudan insan ama YALNIZCA erkek + 1982–1987 İsveç-doğumlular (sezaryen-hızı günümüzden düşük) → kadınlara + güncel-kohortlara genelleme-sınırlı; MBR elektif/acil pretermlerde yanlış-sınıflamalı (yazar-duyarlılığı tutarlı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "We found no evidence of an association between elective or nonelective CS and young adulthood obesity… suggests that there is no clinically relevant association… CS may not serve a role in the obesity epidemic and should not be a target for intervention."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — yazar null-sonucu abartmıyor; "further large-scale studies… examine differentiated forms" çağrısı + kadın-örneklem + Robson-sınıflama ihtiyacını açıkça yazıyor.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** yalnızca-erkek (%100); %42-tutulma seçim-yanlılığı (konskripsiyon-muafiyeti + eksik-veri; ebeveyn-eğitimi tutulanlarda yüksek); kayıt-tanılı maternal-komorbidite (hafif-olgular kaçar); 1973-öncesi önceki-sezaryen eksik-yakalanır; pretermlerde elektif/acil yanlış-sınıflaması (duyarlılıkla giderilmiş); formal-olmayan BMI-dışı adiposite-ölçümü yok.
- **İstatistik sorunlar:** kardeş-FE paylaşılmayan-konfounder'a + ölçüm-hatasına daha-duyarlı (yazar-uyarılı); diskordant-multinomial n=3.346 → acil-fazla-kilo GA geniş (1,05–3,77); çoklu-duyarlılıkta düzeltme bildirimi yok.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Stockholm County Council ALF 20180266; çıkar-çatışması beyanı yok.
- **Tekrarlanabilirlik (K10):** bu kayıtta bağımsız tekrar yok; yön-tutarlılığı Hawkins 2019 FE-null + Rifas-Shiman 2018 within-null ile aynı (ayrı kayıtlarda).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — yazılmaz; ana oturum hükmeder)
- **Bu çalışmanın zayıflattığı iddia(lar):** sezaryen → offspring-obezite nedensel-artış iddiası: (i) ayarlı elektif 1,02 (0,88–1,18) + acil 0,96 (0,83–1,10) null (Tablo 2), (ii) havuzlanmış-CS 0,98 (0,89–1,09) (S4), (iii) sürekli-BMI +0,05/+0,02 null (S6), (iv) kardeş-FE obezite null (S7/S8)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Yuan 2016 (bu seride P1, PMID 27599167 — ters-yönlü pozitif); Hawkins 2019 (bu seride P3, PMID 30883194); Rifas-Shiman 2018 JAMA Pediatr (within/between ayrışımı, PMID 30073274)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — yazılmaz) kadın-örneklem + güncel-doğum-kohortu + Robson-sınıflamalı elektif/acil + direkt-adiposite-ölçümlü tekrar gerekli

---

*Endikasyon işleme özeti (tahmin-başı): birincil-ayarlı RRR prepregnancy-maternal-BMI (sürekli) + maternal-diyabet/hipertansiyon + sigara + parite + ebeveyn-eğitimi + maternal-yaş + gestasyon + standardize-doğum-ağırlığı + preeklampsi ayarlı; elektif-vs-acil ayrımı endikasyon-vekilidir (prelabor vs eylem-sonrası); tam-kardeş-FE paylaşılan-ailesel (genetik + ev-çevresi) faktörleri sabitler. Vajinal-doğum referansı açıktır. Elektif/acil ayrımı KAYITLIDIR (MBR tanımı).*
