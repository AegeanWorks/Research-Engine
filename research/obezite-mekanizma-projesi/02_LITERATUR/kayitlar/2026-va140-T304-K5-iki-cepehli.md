# ÇALIŞMA KAYDI — VA-140 T304 K5 İKİ-CEPHELİ ADVERSARİAL AV (Europe PMC, 2026-11-04)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz ilkesi bu taramaya uygulandı: sayı Fig/Tab/metinden, abstract'tan değil. Aday çıkmadığı için Fig-sayısı YOKTUR; sayı UYDURULMADI, Fig-borcu listesi aşağıdadır.
> Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.
> **Adversarial kural:** Lehte-bulgular aleyhte-başlığa, aleyhte-bulgular lehte-başlığa YAZILMADI. Her cephe ayrı başlıkta raporlandı; her şeyle hemfikir dönen av geçersizdir — bu av iki cephede de eli boş dönmüştür ve yokluk açıkça yazılmıştır.

---

## KÜNYE
- **Başlık:** VA-140 turu T304 K5 — İKİ-CEPHELİ adversarial karşı-kanıt avı: (1) siyanür-bandı LEHİNE bağımsız kanıt (replikasyon ya da destekleyici Raman-bulgusu) + (2) banda KARŞI kritik / başarısız-tekrar
- **Yazarlar / yıl / dergi:** Tarama kaydı (birincil çalışma değil); tohum: Severi I vd. / 2021 / Int J Mol Sci 2021;22(15):8049
- **DOI / PMID:** Tohum DOI: 10.3390/ijms22158049 / PMID: 34360816 / PMCID: PMC8347199
- **Tam metne erişildi mi:** hayır (bu tarama dosyası için: Europe PMC core sayımı kullanıldı; aday çıkmadığı için açılacak tam-metin YOK → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır (aday YOK; bakılacak supplement YOK)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-140 T304-K5

## SINIFLANDIRMA
- **D kodu:** D0 (tarama kaydı; birincil D kodu yok — GUIDELINE §3.1'e göre adaylar tek tek kodlanacaktı; aday çıkmadı)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama kaydı) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L2 (merkezi regülasyon — Arc-ME / hipotalamus) + L6 (hücresel enerjetik — siyanür/COX-toksisite spekülasyonu; tohum bağlamı, bu dosyada ölçülmedi)
- **İlgili hipotez kartı/kartları:** VA-140 (siyanür-Raman-hipotalamus hattı; T304-P1'de Ö1/Ö3 açıldı)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı; aday YOK)

## TASARIM
- **Model sistemi:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`); insan/hayvan/hücre yok (literatür taraması)
- **n:** toplam aday havuzu 0 (CEPHE-1 hitCount=0 + CEPHE-2 hitCount=0; aşağıda aynen) ; grup başına yok ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası); maruziyet süresi yok
- **Maruziyet / müdahale:** İKİ ayrı arama-dizesi (Europe PMC REST, aynen):
  - (1) LEHİNE cephe: `TITLE_ABS:(Raman) AND TITLE_ABS:(cyanide) AND TITLE_ABS:(brain OR hypothalamus OR adipose)`
  - (2) ALEYHTE cephe: `TITLE_ABS:(Raman) AND TITLE_ABS:(cyanide) AND TITLE_ABS:(critique OR artefact OR artifact OR "failed to replicate")`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) siyanür-bandı LEHİNE en güçlü bağımsız kanıtı bul (replikasyon ya da destekleyici Raman-bulgusu); (2) banda KARŞI en güçlü kritik / başarısız-tekrarı bul; aday çıkmazsa yokluğu her cephede ayrı başlıkta açık yaz, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize=25`, `format=json`; sıralama Europe PMC varsayılan relevance (manuel rank yok); yıl filtresi `PUB_YEAR:[2021 TO 2026]`
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (tarama)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş (___ °C) — uygulanamaz
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — uygulanamaz

Hücre çalışması ise (§3.4):
- [ ] Besiyeni glukozu ___ mM · insülin ___ nM — uygulanamaz
- [ ] Serum tipi/konsantrasyonu ___ — uygulanamaz
- [ ] O₂ gerilimi ___ % — uygulanamaz
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — uygulanamaz
- [ ] Hücre hattı + pasaj no ___ — uygulanamaz
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrılar (aynen)
| Cephe | Tam sorgu / endpoint | Tarih | Filtre | hitCount |
|---|---|---|---|---|
| (1) LEHİNE | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(Raman)%20AND%20TITLE_ABS:(cyanide)%20AND%20TITLE_ABS:(brain%20OR%20hypothalamus%20OR%20adipose)%20AND%20PUB_YEAR:[2021%20TO%202026]&format=json&pageSize=25&resultType=core` <br> Sorgu: `TITLE_ABS:(Raman) AND TITLE_ABS:(cyanide) AND TITLE_ABS:(brain OR hypothalamus OR adipose)` | 2026-11-04 | `PUB_YEAR:[2021 TO 2026]` | **0** |
| (2) ALEYHTE | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(Raman)%20AND%20TITLE_ABS:(cyanide)%20AND%20TITLE_ABS:(critique%20OR%20artefact%20OR%20artifact%20OR%20"failed%20to%20replicate")%20AND%20PUB_YEAR:[2021%20TO%202026]&format=json&pageSize=25&resultType=core` <br> Sorgu: `TITLE_ABS:(Raman) AND TITLE_ABS:(cyanide) AND TITLE_ABS:(critique OR artefact OR artifact OR "failed to replicate")` | 2026-11-04 | `PUB_YEAR:[2021 TO 2026]` | **0** |

### V2. CEPHE-1 — LEHİNE (replikasyon ya da destekleyici Raman-bulgusu)
| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bağımsız lehte-kanıt adayı | — | **0 kayıt** (hitCount=0; listelenecek PMID YOK) | — | — | — | Europe PMC core (Fig-sayısı YOK — aday YOK) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı; aday YOK)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz; aday YOK)
- **Doz–yanıt (K4):** kaç doz seviyesi yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü yok (aday YOK)
- **Etki büyüklüğü (standardize):** yok (aday YOK)
- **Dropout / kayıp veri:** yok ; nasıl ele alınmış — uygulanamaz (aday YOK)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (bu cephede Fig/Tab açılmadı çünkü aday çıkmadı; abstract'tan hüküm ÇIKARILMADI)

### V3. CEPHE-2 — ALEYHTE (kritik / başarısız-tekrar)
| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Banda karşı kritik / başarısız-tekrar adayı | — | **0 kayıt** (hitCount=0; listelenecek PMID YOK) | — | — | — | Europe PMC core (Fig-sayısı YOK — aday YOK) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı; aday YOK)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz; aday YOK)
- **Doz–yanıt (K4):** kaç doz seviyesi yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü yok (aday YOK)
- **Etki büyüklüğü (standardize):** yok (aday YOK)
- **Dropout / kayıp veri:** yok ; nasıl ele alınmış — uygulanamaz (aday YOK)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (bu cephede Fig/Tab açılmadı çünkü aday çıkmadı; abstract'tan hüküm ÇIKARILMADI)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - CEPHE-1 (LEHİNE): 2021–2026 penceresinde Europe PMC TITLE_ABS düzeyinde `Raman + cyanide + (brain OR hypothalamus OR adipose)` kesişimi **0 kayıttır**. Siyanür-bandını bağımsız doğrulayan / destekleyen ikinci Raman-bulgusu bu TEK dizeyle bulunamadı.
  - CEPHE-2 (ALEYHTE): 2021–2026 penceresinde Europe PMC TITLE_ABS düzeyinde `Raman + cyanide + (critique OR artefact OR artifact OR "failed to replicate")` kesişimi **0 kayıttır**. Bandı doğrudan çürüten / başarısız-tekrarı başlık/özete yazan kayıt bu TEK dizeyle bulunamadı.
  - İki cephe birbirine KARŞITIRILMADI: V2'deki yokluk V3'e, V3'teki yokluk V2'ye taşınmadı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - hitCount=0 "literatürde lehte/aleyhte kanıt YOK" kanıtı DEĞİLDİR; yalnızca bu İKİ dizenin bu veritabanındaki bu tarihteki TITLE_ABS-düzeyi sonucudur. Tam-metinde `cyanide / cyano / CN band / Raman shift` geçen ama başlık/özete yazılmayan kayıtlar bu dizelere takılmaz (T304-L1 taramasında tohumun kendisi bile (1) dizisine takılmadı — tohum başlığında `cyanide`/`Raman` geçmediği halde özette geçtiği için L1 konu-dizesine takılmıştı; bu dosyanın (1) dizesi üçlü TITLE_ABS kesişimi istediği için daha dardır).
  - Sıfır-sonuç, tohum P1'deki 2248 cm⁻¹ Fig-bulgusunu güçlendirmez ya da zayıflatmaz (Fig-borcu P1'de duruyor).
  - Atıf-sayısı replikasyon-sayısı DEĞİLDİR; bu dosyada atıf-listesi ÇEKİLMEDİ (L1'de çekildi, buraya taşınmadı).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya tarama kaydıdır; nedensellik adayı üretmez. Tohumdaki HFD→2248-şiddeti ilişkisi için K6 bu dosyada VERİLMEDİ (Fig-borcu P1'dedir).
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil ; ayrıştırıcı veri var mı yok (aday YOK)
- **İnsana çeviri mesafesi:** bu dosyada açılmadı (aday YOK; tohum fare CD1 erkek, 6/7-hf HFD — çeviri YOK)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - CEPHE-1 adayları: YOK (çıkarılacak yazar-cümlesi YOK; abstract'tan iddia taşınmadı).
  - CEPHE-2 adayları: YOK (çıkarılacak yazar-cümlesi YOK; abstract'tan iddia taşınmadı).
  - Tohum (PMID 34360816) iddiası bu dosyaya TAŞINMADI (P1'de kayıtlıdır; lehte/aleyhte başlığa devşirme YOK).
- **Veriyle uyumlu mu:** değerlendirilemedi (Fig-sayısı yok; aday YOK) · **Fark nerede:** Fig-borcu kapatılmadan uyum hükmü VERİLEMEZ.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Bu av TITLE_ABS-düzeyindedir; tam-metinde geçen varyantlar (`cyano`, `CN band`, `thiocyanate`, `nitrile`, dalgasayısı `2248 cm⁻¹`) başlık/özete yazılmadıkça yakalanamaz (duyarlılık tavanı — iki cephede de sıfırın başlıca açıklaması budur).
  - (1) dizesi üçlü kesişim istediği için L1 konu-dizesinden daha dardır; tohumun kendisi bile bu dizeye takılmaz (başlığında `Raman`/`cyanide` YOK). Sıfır, tohumun yokluğu anlamına GELMEZ.
  - (2) dizesindeki `critique / artefact / artifact / "failed to replicate"` terimleri başlık/özette nadirdir; kritikler tam-metinde `limitations / assignment / overlap / fixation artefact` diliyle yazılır ve bu dizeye takılmaz (özgüllük tuzağı).
  - Aday çıkmadığı için Fig-seviyesi doğrulama YOK → lehte/aleyhte hükmü TASLAKTIR (hüküm YOKTUR).
- **İstatistik sorunları:** uygulanamaz (aday YOK; Fig/Tab sayısı YOK; çoklu karşılaştırma / n<5 analizi bu dosyada açılmadı)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** aday YOK; çıkarılmadı
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı **bilinmiyor** (bu iki dizeyle bulunan tekrar YOK; L1'deki 12 atıf bu dosyaya taşınmadı, devşirme YOK) ; etki büyüklüğü tekrarda — (sayı YOK)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (YAZILMADI; tarama dosyası iddia yazmaz; lehte cephede bulgu YOK)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (YAZILMADI; aleyhte cephede bulgu YOK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Bu iki dizeden çıkan okuma-listesi YOK (hitCount=0+0).
  - Fig-borcu devri (bu dosyada AÇILMADI, P1/L1'de duruyor): tohum Fig-detayı için `2026-va140-T304-P1-severi-2021.md` (2248 Fig 5E + VIP Fig 5F + Supp S1A,B + süre-borcu) ve atıf-bağlamı için `2026-va140-T304-L1-atif-tarama.md` (C1–C12 Fig-borcu) — bu dosyaya sayı TAŞINMADI.
- **Açtığı veri açığı:** (`veri-aciklari.md` satır no bu dosyada VERİLMEDİ) Siyanür-Raman bandının bağımsız tekrarı da, doğrudan kritiği de bu TITLE_ABS diliminde bulunamadı; tam-metin Fig-borcu (P1) ve atıf-bağlamı (L1) kapatılmadan VA-140 replikasyon/kritik ayrışması TASLAK kalır. Sonraki tur tam-metinde `2248 / CN / thiocyanate / nitrile / fixation` varyantlarını taramalıdır.

### Ek: sınıflandırma özeti (replikasyon / atıf / kritik — Fig-borcu şerhiyle)
- **Replikasyon (CEPHE-1):** 0 (bu dizeyle bulunan bağımsız siyanür-Raman tekrarı YOK; Fig-doğrulaması borç — borç kapatılacak aday YOK)
- **Atıf (passing / bağlamsal):** 0 (bu dosyada atıf-listesi ÇEKİLMEDİ; L1'deki 12 atıf buraya devşirilmedi)
- **Kritik (CEPHE-2: doğrudan çürütme / sınır-koyma / başarısız-tekrar):** 0 (bu dizeyle bulunan kritik YOK; Fig-doğrulaması borç — borç kapatılacak aday YOK)
- **Tam-metinsizler (Fig-borcu):** YOK (aday çıkmadığı için Fig-borcu listesi boştur; tohum Fig-borcu P1'dedir, buraya sayı YAZILMADI). Sayı UYDURULMADI.

(End of file — T304-K5 İKİ-CEPHELİ adversarial av; Europe PMC REST 2026-11-04; (1) hitCount=0 + (2) hitCount=0; tam-metinsiz Fig-borcu; sayı uydurulmadı; lehte/aleyhte başlıklar karıştırılmadı.)
