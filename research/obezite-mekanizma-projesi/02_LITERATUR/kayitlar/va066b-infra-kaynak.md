# T403 VA-66b-infra — AC / ortam-sıcaklığı / termonötralite / enerji-harcaması kaynak taraması (2026-11-06 damgalı)

**Görev:** T403 VA-66b-infra. Tek görev: VA-66b kaynak taraması — Europe PMC + web, 2026-11-06 damgalı, en güçlü 2 kaynağı Figür düzeyinde kayıtla.
**Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu (2026-11-06). VERİ ilkesi uygulandı: sayı yalnızca Fig/Tab/tam-metten alınır; abstracttan alınan sayı VERİ tablosuna girmez, ayrıca etiketlenir. Abstract-only kayıt TASLAK sayılır, iddia üretmez (D4/E3 tavanı).
**Kural uyumu:** ledger / Z / sentez YOK (bu dosya tarama + 2 tam-metin kayıttır, sentez değildir). chunk / INDEX / peer / trap dosyasına DOKUNULMADI. İddia-defterine satır YAZILMADI. VA-66b'nin kendi RECS/BRFSS hesabı bu dosyada YAPILMADI (erişim-bacağı T294/T362'de bloke; recompute-koşulu yok).

---

## 1. ARAMA KAYDI (dosyada)

- **Birincil sorgu (tek dize, aynen):**
```
TITLE_ABS:("air conditioning" OR "ambient temperature" OR thermoneutral) AND TITLE_ABS:(obesity OR "body mass index" OR "energy expenditure")
```
- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%22air%20conditioning%22%20OR%20%22ambient%20temperature%22%20OR%20thermoneutral%29%20AND%20TITLE_ABS%3A%28obesity%20OR%20%22body%20mass%20index%22%20OR%20%22energy%20expenditure%22%29&format=json&pageSize=20&resultType=core`
- **Tarih:** 2026-11-06 (damga). Çağrı bu oturumda koşuldu; sonuç bu dosyaya 2026-11-06 damgasıyla yazıldı.
- **resultType:** core · **pageSize:** 20 · **hitCount:** **775** (birincil sorgu; ilk 20 triyajlandı, tamamı açılmadı — kapsam sınırı olarak kayda geçti).
- **İkincil sorgu (vahşi-tam-metin, kapsam-dışı notu):** `"air conditioning" AND obesity` → **hitCount: 1570**, ilk 20'si konu-dışı gürültü (demans-riski, astım, biliary-imaging, Trichosporon-salgını, miyokard-enfarktüsü-vaka, GFR-nem, okul-renovasyonu vb.). Tam-metin-vahşi aramanın VA-66b'ye özgüllüğü YOKTUR; bu kol tarama-dışı bırakıldı, sayı/hüküm YAZILMADI.
- **Web tamamlayıcı:** denendi (`air conditioning prevalence obesity ecological study RECS ambient temperature BMI energy expenditure 2024 2025` + Keith-2006-provenance sorgusu), sağlayıcı 2 denemede de 429 döndürdü → web koldan Fig-kanıtı ÇEKİLEMEDİ. Web borcu açık bırakıldı, webden sayı/hüküm YAZILMADI.
- **Tam-metin erişimi:** seçilen 2 kaydın İKİSİ de açık-erişim PMC tam-metni olarak açıldı (webfetch): PMCID PMC11934286 (K1) + PMCID PMC12932966-karşıtı dahil PMC12218024 (K2). VERİ tablolarındaki TÜM sayılar Fig/Tab/tam-metin gövdesindendir.

## 2. İLK 20 HİT — Fig/Tab DÜZEYİNDE ELEME (birincil sorgu, 775 hit)

| # | PMID / DOI | Yıl — Dergi | Başlık (kısaltılmış) | Eleme kararı |
|---|---|---|---|---|
| 0 | 42728207 / 10.1152/ajpregu.00061.2026 | 2026 — Am J Physiol Regul | Termal-çevre + ışık, uyku metabolik/termoregülatuvar ritimleri | KONU-DIŞI (uyku; obezite-sonlanımı yok). Açılmadı. |
| 1 | — / 10.64898/2026.07.13.738308 | 2026 — preprint | Farede CGM + kalorimetri ile stresör-yanıtları | Hayvan-mekanik; VA-66b-insan-ekolojisine uzak. Açılmadı. |
| 2 | 42049223 / 10.1098/rspb.2026.0121 | 2026 — Proc R Soc B | Misk-sığırında mevsimsel metabolik-hız | TÜR-DIŞI. Elendi. |
| 3 | 39814140 / 10.1016/j.tjnut.2025.01.013 | 2025 — J Nutr | Ortam-sıcaklığının REE'ye etkisi (randomize crossover, 4 sıcaklık) | SEÇİLDİ — K1 (§3). Tam-metin Fig-düzeyi. |
| 4 | 40630103 / 10.3389/fendo.2025.1617262 | 2025 — Front Endocrinol | Barınma-sıcaklığı değişiminin dişi-fare metabolizması/adipozuna etkisi | Hayvan; K1/K2'nin insan-doğrudanlığının gerisinde. Açılmadı. |
| 5 | 41545693 / 10.1038/s42003-026-09534-w | 2026 — Commun Biol | Sıçan/farede geniş termonötral-bölge YOK | Yöntemsel-arka-plan; birincil-veri VA-66b'ye doğrudan değil. Açılmadı. |
| 6 | — / 10.1101/2025.10.25.684321 | 2025 — preprint | Ndufs4-faresinde ılıman-sıcaklık patoloji-hafifletmesi | Hastalık-modeli; konu-kıyı. Açılmadı. |
| 7 | 41147644 / 10.1530/joe-25-0233 | 2025 — J Endocrinol | Ortam-sıcaklığı, periferik Y1R-antagonizmasının DIO/glukoz-etkisini modüle eder | Hayvan-ilaç-etkileşimi; açılmadı. |
| 8 | 40604553 / 10.1186/s12889-025-23390-z | 2025 — BMC Public Health | Yeşil-alan, ortam-sıcaklığı, hava-kirliliği, BKİ (G. Kore, 2008–2021, n=674.962) | SEÇİLDİ — K2 (§4). Tam-metin Fig-düzeyi. |
| 9 | 39204203 / 10.3390/ph17081098 | 2024 — Pharmaceuticals | TRPV1-aktivasyonu termonötralitede HFD-obeziteyi antagonize eder | Hayvan; açılmadı. |
| 10 | 42328893 / 10.1096/fj.202601382r | 2026 — FASEB J | Kızılcık-proantosiyanidini yerleşik-obezitede glisemi | KONU-DIŞI. Elendi. |
| 11 | 41820644 / 10.1038/s41684-026-01696-8 | 2026 — Lab Anim | Barınma-sıcaklığının fare-fizyolojisi/hastalık-modellemesi (derleme-ağırlık) | D0-yakın; açılmadı. |
| 12 | 41756357 / 10.1155/ije/6443831 | 2026 — Int J Endocrinol | WBGT–santral-obezite TERS-yönlü bölgesel ilişki (Tayvan, n=120.424) | ALEYHTE-KAYIT (§5). Tam-metin Fig-düzeyi açıldı. |
| 13 | 42632030 / 10.1159/cto/acbag002 | 2026 — Cells Tissues Organs | Subkutan WAT bejleşme-potansiyeli (fare) | Hayvan-doku; açılmadı. |
| 14 | — / 10.21203/rs.3.rs-8912977/v1 | 2026 — preprint | Ortam-sıcaklığı + erişkin-obezite: ABD-ilçe-paneli | BORÇ (preprint, açılmadı; VA-66b'ye en yakın tasarım-adayı, sayı YAZILMADI). |
| 15 | 41731119 / 10.1038/s42255-026-01467-2 | 2026 — Nat Metab | Beyaz-adipositte ATP/ADP-taşıyıcılı uncoupling | Hücre-mekanik; açılmadı. |
| 16 | 41334747 / 10.1161/jaha.125.045101 | 2025 — JAHA | Aşırı-sıcak, prepregnancy-kilo ile HDP/endotel-ilişkisini güçlendirir | Gebelik-ekseni; konu-kıyı. Açılmadı. |
| 17 | 42906829 / 10.1016/j.rmed.2026.109241 | 2026 — Respir Med | Soğuk/sıcak-KOAH-alevlenme mevsimsel-lag | KONU-DIŞI. Elendi. |
| 18 | 42123351 / 10.3390/ijms27093765 | 2026 — Int J Mol Sci | Sıcaklık = metabolik-sinyal (nöral/endokrin-review) | D0 (derleme; §5-madencilik). Açılmadı-hükümsüz. |
| 19 | 40527924 / 10.1038/s42255-025-01311-z | 2025 — Nat Metab | SANA-nitroalken, kreatin-bağımlı termojenez + kilo-kaybı | İlaç-mekanik; açılmadı. |

**Sıralama ilkesi:** insan-doğrudanlığı + Fig-açılabilirliği (açık-erişim PMC) üstte; hayvan/hücre/preprint/derleme/konu-dışı alta. İlk-20 dışı 755 hit AÇILMADI (kapsam sınırı).

---

## 3. KAYIT K1 — Henkel vd. 2025 (ortam-sıcaklığı → REE; randomize crossover; TAM-METİN)

### KÜNYE
- **Başlık:** Influence of Ambient Temperature on Resting Energy Expenditure in Metabolically Healthy Males and Females.
- **Yazarlar / yıl / dergi:** Henkel S, Frings-Meuthen P, Diekmann C, Coenen M, Stoffel-Wagner B, Németh R, Pesta D, Egert S / 2025 / J Nutr 155(3):862–870.
- **DOI / PMID:** 10.1016/j.tjnut.2025.01.013 / PMID 39814140 / PMCID PMC11934286.
- **Tam metne erişildi mi:** EVET (PMC açık-erişim tam-metni + Fig 1–6 + Tablo 1–2 okundu).
- **Supplement okundu mu:** hayır (mmc1/mmc2 çekilmedi — borç).
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T403 VA-66b-infra taraması.

### SINIFLANDIRMA
- **D kodu:** D1 (insan, randomize crossover, objektif kalorimetri, kontrollü-lab; koğuş-değil-klima-odası + DXA-yok caveatıyla — bkz. zayıflıklar).
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = 18–38 °C oda maruziyeti (30 dk aklimatizasyon + 20 dk canopy); insanda ölçülen aralık = tipik iç-ortam ~18–26 °C + sıcak-dalga maruziyeti; oran = ~1 kat (38 °C uç-değer notuyla).
- **İlgili katman(lar):** belirlenmedi (tarama kaydı; katman-ataması sentez-turuna bırakıldı).
- **İlgili hipotez kartı/kartları:** yok (bu dosya hipotez kartına bağlanmaz; sentez yasak).
- **Rakip model bağlantısı:** yok (sentez yasak; rakip-model hükmü YOK).

### TASARIM
- **Model sistemi:** insan; metabolik-sağlıklı erişkinler (16 erkek + 16 kadın; yaş 25 ± 3; BKİ 22,4 ± 1,6 kg/m²).
- **n:** toplam 32 ; grup başına — (crossover: her katılımcı 4 sıcaklığın TAMAMINA girdi) ; **biyolojik replikat** 32 / teknik replikat — (10 sn-aralıklı gaz-ölçümü, ilk-5-dk + >%10-sapma ayıklamalı).
- **Süre:** 4 ardışık gün, aynı-saat sabah; günde 1 sıcaklık (30 dk aklimatizasyon + 20 dk ölçüm).
- **Maruziyet / müdahale:** 18 °C (serin-oda) / 22 °C (oda) / 28 °C (termonötral-bölge) / 38 °C (sıcak); 4×4 Williams-tasarımında randomize sıra; klima-odası (ALMEMO-kayıtlı), kısa-kollu-spor-giysisi, uyanık-yatar.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** iç-kontrol (crossover; her katılımcı kendi-kontrolü); 28 °C termonötral-referans. Diyet/aktivite/uyku 4-günlük-kayıtla sabitlendi (gruplar-arası fark YOK, Supp Tablo 1).
- **Randomizasyon:** var (randomize sıra, Williams 4×4) · **Körleme:** katılımcı hayır (sıcaklık hissedilir) / uygulayıcı belirtilmemiş / analiz belirtilmemiş.
- **Birincil sonlanım (önceden belirlenmiş):** REE (kısa-maruziyette sıcaklık-etkisi) + VO2/VCO2/RQ; klinik-kayıt NCT05505240.
- **Ölçüm yöntemi:** ventilated-canopy indirekt kalorimetri (Quark-RMR; Weir-kısaltılmış), HR-göğüs-bandıyla eşzamanlı; vücut-ısıları ISO-9886.
- **Kayıt (registry) no ve protokol uyumu:** NCT05505240 (clinicaltrials.gov); K9 — sonlanım-kayması bulgusu yok (bu turda protokol-metni açılmadı — borç).

### Tasarım kontrol listesi
- İnsan çalışması — hayvan/hücre listesi uygulanmaz. İnsan-özgü notlar: dahil etme 18–35 yaş, normal-kilo (±3 kg/6 ay stabil), sigara-içmeyen, metabolik-sağlık (karaciğer/böbrek/lipid/glukoz/tiroid taramalı); kadınlar luteal-fazda veya ovülasyon-baskılayıcıda (n=4); 10-saat-açlık, 48-saat-egzersiz/alkol-yasağı; dropout %0.

### VERİ ⟵ *sayılar tam-metin Fig/Tab/gövde; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| REE tarama-bazı (oda ~22 °C) | — (tek-ölçüm) | 1698 ± 189 kcal/24 sa (SD; E 1824±157 / K 1573±125) | — | — | — | Tablo 1 |
| REE 18 °C vs 28 °C | 28 °C referans | 18 °C yüksek | +96 ± 23 (SEM) | ~+%5–6 (Fig 3) | %95 CI 49–143; p<0,001 | Tablo 2 + Fig 2/3 |
| REE 22 °C vs 28 °C | 28 °C referans | 22 °C yüksek | +73 ± 23 | ~+%4 (Fig 3) | %95 CI 26–119; p=0,003 | Tablo 2 + Fig 2/3 |
| REE 18 °C vs 38 °C | 38 °C referans | 18 °C yüksek | +57 ± 23 | — | %95 CI 11–104; p=0,016 | Tablo 2 |
| REE 18 °C vs 22 °C | — | — | +23 ± 23 | — | %95 CI −23–70; p=0,319 (ns) | Tablo 2 |
| REE 22 °C vs 38 °C | — | — | +34 ± 23 | — | %95 CI −13–81; p=0,152 (ns) | Tablo 2 |
| REE 28 °C vs 38 °C | — | — | −39 ± 23 (28-düşük-yön) | — | %95 CI −85–8; p=0,101 (ns) | Tablo 2 |
| VO2 22 vs 28 °C | — | 22 °C yüksek | +21 ± 7 mL/dk | — | p=0,005 | gövde (Supp Fig 2) |
| VCO2 18 vs 38 °C | — | 18 °C yüksek | +13 ± 6 mL/dk | — | p=0,024 | gövde (Supp Fig 3) |
| RQ 38 °C vs diğerleri | — | 38 °C düşük | 18'e-karşı −0,4 ± 0,009 [yazar-metni-aynen; ölçek-yazım-borcu] | — | p<0,001 (18'e); p=0,003 (22'ye); p=0,002 (28'e) | gövde |
| HR 38 vs 28 °C | — | 38 °C yüksek | +8,0 ± 1,0 bpm | — | p<0,001 | Fig 5 + gövde |
| HR 28 vs 18 °C | — | 28 °C yüksek | +2,0 ± 1,0 bpm | — | p=0,04 | gövde |
| Cinsiyet-etkileşimi | — | — | benzer (Fig 4) | — | FFM-düzeltmesinde cinsiyet anlamsız | Fig 4 + gövde |

- **Dağılım ölçüsü:** Tablo 1 SD; Tablo 2 SEM + %95 CI (SEM→SD çevrimi gerekmedi; CI aynen alındı).
- **Baz değer (bazal) ve mutlak ölçek:** VAR (K8-dolu): tarama REE 1698 ± 189; farklar mutlak kcal/24 sa + CI'lı.
- **Doz–yanıt (K4):** 4 doz-seviyesi (18/22/28/38); monoton DEĞİL (U-biçimi-yok; soğuk-kol yüksek, sıcak-kol termonötralden farksız) — eğri §VERİDEN'de değil burada: soğukta artış, sıcakta plato.
- **Zaman seyri:** 30-dk-maruziyet SONRASI 20-dk-ölçümde etki GÖRÜLDÜ (akut; kronik-borç).
- **Etki büyüklüğü (standardize):** hesaplanmadı (n/SD mevcut ama sentez-turuna bırakıldı; sayı-borcu değil kapsam-borcu).
- **Dropout / kayıp veri:** %0 (32/32 analizde); gaz-ölçüm ayıklaması: ilk-5-dk + >%10-sapma (çift-kontrol).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2/4 boxplot-medyanları piksel-okunmadı (yöntem-sınırı; Tablo 2 sayıları esas alındı).

### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Kısa-soğuk-maruziyet (18/22 °C) termonötral-28 °C'ye göre REE'yi +96/+73 kcal/24 sa artırır (randomize-crossover nedenselliği, AKUT-REE-düzeyinde). Bu, VA-66b'nin "iklimlendirilmiş-iç-ortam EE'yi düşürür" mekanik-öncülüne akut-fizyoloji desteği yönündedir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Kilo/obezite-sonlanımı GÖSTERMİYOR (REE ≠ kilo; kronik-deneyim yok); 38 °C-sıcak kolu REE'yi termonötralden AYIRMIYOR (ısı-AC-tasarrufu simetrisi yok); BAT-aktivasyonu GÖSTERİLMEDİ (ölçülmedi; Discussion-spekülasyonu); obez/metabolik-hasta/yaşlı nüfusa GENELLENEMEZ (BKİ 22,4 ± 1,6 sağlıklı-genç).
- **Nedensellik etiketi (K6):** KATKILI (akut-REE'ye; randomize-manipülasyon) · **Gerekçe:** crossover-nedensellik REE-düzeyinde geçerli; kilo-düzeyine taşınmadı (kilo-sonlanımı yok → obezite-hükmü KORELE-tavanında kalır).
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (deneysel-maruziyet; ters-yön anlamsız) · ayrıştırıcı-veri yok-gerekmez.
- **İnsana çeviri mesafesi:** KISA (insan-deneysel) ama DAR (sağlıklı-zayıf-genç, akut-30-dk, canopy-altı; serbest-yaşam-AC-maruziyeti ≠ lab-30-dk).

### YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Hafif-soğuk (18/22 °C) kısa-sürede REE'yi termonötrale-göre anlamlı artırdı; 38 °C-sıcak artırmadı/azaltmadı; canopy-kalorimetri kontrollü-ortamda yapılmalı." Discussion'da kas-tonusu/titreme + sempatik-aktivasyon + BAT-spekülasyonları (BAT ölçülmedi).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** REE-farkları Tablo 2 ile uyumlu; BAT/sempatik-açıklamaları ölçülmedi (biyobelirteç yok — yazarlar da sınırlamada yazıyor).

### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** koğuş-değil (20-dk-canopy; 38 °C'de solunum-düzensizliği → ayıklanan-outlier); BAT/sempatik ölçülmedi; yalnızca-akut (kronik-adaptasyon bilinmiyor); örneklem dar (sağlıklı, BKİ 18,5–24,9, 18–35 yaş); supplement açılmadı.
- **İstatistik sorunları:** çoklu-karşılaştırma-düzeltmesi bilgisi gövdede yok (6 ikili-kıyas; Tablo 2 ham-p); RQ "-0,4 ± 0,009" ölçek-yazım-borcu (yazar-metni aynen alındı, fizyolojik-ölçekte −0,04 olasılığı teyitsiz).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** "özel-kamu-fonu yok" beyanı (çıkar-çatışması yok beyanı).
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar bu turda aranmadı (borç); alıntılanma 4 (Europe PMC core).

### BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (tarama kaydı; iddia-defterine yazılmaz).
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Celi 2010 (hafif-soğuk TEE/artmış-hormonal-homeostaz); Langeveld 2016 (18 vs 24 °C canopy-REE); Valencia 1992 (24-sa TEE, 4-sıcaklık); Henderson 2021/2025 (sıcak-üst-sınır); supplement mmc1/mmc2 (Tablo S2/S3).
- **Açtığı veri açığı:** (deftere yazılmadı) kronik-iç-ortam-maruziyetinde REE + kilo-sonlanımlı insan-deneyi borcu.

---

## 4. KAYIT K2 — Song vd. 2025 (ortam-sıcaklığı ↔ BKİ; G. Kore-ulusal ekoloji; TAM-METİN)

### KÜNYE
- **Başlık:** Associations among green spaces, ambient temperature, air pollution, and body mass index: a nationwide study in South Korea from 2008 to 2021.
- **Yazarlar / yıl / dergi:** Song Y, Cha H, Baik J, Jun C, Kim S, Kim M, Jung SY / 2025 / BMC Public Health 25:2237.
- **DOI / PMID:** 10.1186/s12889-025-23390-z / PMID 40604553 / PMCID PMC12218024.
- **Tam metne erişildi mi:** EVET (PMC açık-erişim tam-metni + Tablo 1–9 + Fig 1–4 okundu).
- **Supplement okundu mu:** yok (ek-dosya yok beyanı dışında çekilmedi — borç değil, kapsam).
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T403 VA-66b-infra taraması.

### SINIFLANDIRMA
- **D kodu:** D9 (ekolojik / zaman-serisi korelasyonu; şehir-yıllık-agregalar, Pearson + Theil-Sen).
- **E kodu:** E1 · **Gerekçe:** kullanılan = ASOS-ölçümlü gerçek günlük-maksimum ortam-sıcaklığı (şehir-yıllık); insanda ölçülen aralık = aynı-coğrafya gerçek-maruziyet; oran = ~1 kat (bireysel-iç-ortam/AC-maruziyeti ölçülmedi — zayıflıklara bak).
- **İlgili katman(lar):** belirlenmedi (tarama kaydı; katman-ataması sentez-turuna bırakıldı).
- **İlgili hipotez kartı/kartları:** yok (karta bağlanmaz).
- **Rakip model bağlantısı:** yok (sentez yasak).

### TASARIM
- **Model sistemi:** insan-popülasyonu; G. Kore 8 şehri (Seul, İncheon, Gwangju, Jeju-do, Busan, Ulsan, Daegu, Daejeon); KCHS 2008–2021; ≥19 yaş.
- **n:** toplam 674.962 (normal 323.126 + aşırı-kilo 168.654 + obezite-S1 163.322 + S2 17.760 + S3 2.100) ; **korelasyon-birimi:** YIL (şehir-başına 14 yıllık-nokta; r'ler n=14 agregayla hesaplanır — 674.962 korelasyon-n'si DEĞİLDİR) ; **biyolojik replikat** — / teknik replikat —.
- **Süre:** 14 yıl (2008–2021; trend + şehir-içi-yıllararası-korelasyon).
- **Maruziyet / müdahale:** gözlemsel (müdahale yok): yıllık-ortalama günlük-maksimum-sıcaklık (13 ASOS-istasyonu) + yeşil-alan (park-m²) + hava-kirliliği (PM10/PM2.5/SO2/NO2/O3/CO).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (ekolojik; kovaryat-ayarlaması YOK — Pearson + robust-regresyon; bireysel-kovaryatlar Tablo 1'de betimsel).
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz —.
- **Birincil sonlanım (önceden belirlenmiş):** belirtilmemiş (ön-kayıt yok; K9 — sonlanım-kayması değerlendirilemedi).
- **Ölçüm yöntemi:** BKİ = KCHS (2008–2017 ÖZ-BİLDİRİM boy/kilo [<10/>50 dışlamalı]; 2018+ yüz-yüze-ÖLÇÜM; Fig 1); Asya-Pasifik kesimleri (normal 18,5–22,9; aşırı 23–24,9; S1 25–29,9; S2 30–34,9; S3 ≥35).
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel; IRB-muafiyet NMC 2023-06-069).

### Tasarım kontrol listesi
- İnsan-ekolojisi — hayvan/hücre listesi uygulanmaz. İnsan-özgü notlar: öz-bildirim-dönemi (2008–2017) ölçüm-yanlılığı; şehir-seçimi (yoğun + dağınık 8 şehir); bireysel-karıştırıcı-ayarlaması YOK (ekolojik-tasarım).

### VERİ ⟵ *sayılar tam-metin Tablo/Fig; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BKİ-trendi, toplam-normal (2008→2021) | — | Theil-Sen-eğim +0,013/yıl | — | — | p<0,001 | Tablo 2 |
| BKİ-trendi, toplam-S1 | — | +0,013/yıl | — | — | p<0,001 | Tablo 2 |
| BKİ-trendi, toplam-S2 | — | +0,014/yıl | — | — | p=0,003 | Tablo 2 |
| BKİ-trendi, toplam-S3 | — | +0,056/yıl | — | — | p=0,009 | Tablo 2 |
| Sıcaklık-trendi, toplam | — | +0,072 °C/yıl | — | — | p=0,006 | Tablo 4 |
| Sıcaklık–BKİ korelasyonu, toplam-normal | — | r=0,89 | — | — | p<0,001 (tabloda "<0,000" kırpık; üst-sınır alındı) | Tablo 8 |
| Sıcaklık–BKİ, toplam-aşırı-kilo | — | r=0,681 | — | — | p=0,007 | Tablo 8 |
| Sıcaklık–BKİ, toplam-S1 | — | r=0,72 | — | — | p=0,004 | Tablo 8 |
| Sıcaklık–BKİ, toplam-S2 | — | r=0,41 | — | — | p=0,143 (ns) | Tablo 8 |
| Sıcaklık–BKİ, toplam-S3 | — | r=0,49 | — | — | p=0,078 (ns) | Tablo 8 |
| Şehir-örneği: Busan-normal / aşırı / S1 | — | r=0,77 / 0,72 / 0,68 | — | — | p=0,001 / 0,003 / 0,007 | Tablo 8 |
| Şehir-örneği: Seul-normal | — | r=0,62 | — | — | p=0,019 | Tablo 8 |
| Şehir-örneği: Daejeon-S3 | — | r=0,60 | — | — | p=0,022 | Tablo 8 |

- **Dağılım ölçüsü:** Tablo 1'de ort ± SD (örn. toplam-BKİ 23,35 ± 3,20; yaş 52,67 ± 16,22); korelasyonlarda CI YOK (r + p yalnızca).
- **Baz değer (bazal) ve mutlak ölçek:** VAR (K8-dolu): Tablo 1 sınıf-ortalamaları + Tablo 3 yeşil-alan-% + Tablo 5 kirletici-trendleri.
- **Doz–yanıt (K4):** monoton DEĞİL: normal/aşırı/S1'de pozitif-anlamlı, S2/S3'te null (gradyan-kırılması — aleyhte §5).
- **Zaman seyri:** 14-yıllık-eşzamanlı-trend (gecikme/lag-analizi YOK).
- **Etki büyüklüğü (standardize):** r-değerleri yukarıda (CI'sız; sentez-turuna bırakıldı).
- **Dropout / kayıp veri:** "yanıt-vermedi/bilmiyorum" + aykırı-BKİ dışlamaları (1.014.606 → 674.962; akış Fig 1).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 3/4 yeşil-alan-% eğrileri piksel-okunmadı (Tablo 3 sayıları esas).

### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Şehir-yıllık-agrega düzeyinde 2008–2021'de sıcaklık-artışı ile normal/aşırı/S1-BKİ-artışı AYNI-YÖNDE seyretti (toplam r=0,68–0,89). Bu YÖN, VA-66b'nin eyalet-düzeyi RECS×BRFSS sorusuna dış-coğrafyadan (G. Kore) ekolojik-paralellik yönündedir — nedensellik taşımaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bireysel-maruziyet-etkisi GÖSTERMİYOR (birim=yıl-şehir; n=14-noktalı-korelasyon); AC-maruziyeti GÖSTERMİYOR (iç-ortam ölçülmedi); S2/S3'te ilişki YOK (şiddetli-obeziteye genellenemez); 2008–2017 öz-bildirim-kırılması (ölçüm-yöntemi-değişimi trendle-karışık olabilir).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** ekolojik-tasarım, kovaryat-ayarsız, ön-kayıtsız, ters-nedensellik-açık (şehir-zenginleşmesi → hem-AC/ısı-adı-hem-BKİ).
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET; ayrıştırıcı-veri YOK (lag-analizi, bireysel-panel, negatif-kontrol yok).
- **İnsana çeviri mesafesi:** ORTA-UZAK (insan-popülasyonu ama Kore-8-şehri; ABD-eyalet/RECS-bağlamına coğrafya-mesafesi + ekolojik-yanılgı-mesafesi).

### YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Normal/aşırı/S1'de sıcaklık–BKİ pozitif-korelasyonu; S2/S3'te güçlü-ilişki-yok; mekanizmaları-aydınlatmak ve mahalle-düzeyi-politikalar için daha-fazla-araştırma-gerekir."
- **Veriyle uyumlu mu:** evet (temkinli-dil; Tablo 8 ile uyumlu) · **Fark nerede:** yazarlar nedensel-dil KULLANMIYOR; mekanizma-önermiyor.

### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ekolojik-yanılgı (birim-agrega); kovaryat-ayarı-yok (Tablo 1 betimsel-kalır); öz-bildirim-dönemi (2008–2017) + 2018-yöntem-kırılması; iç-ortam/AC-maruziyeti YOK (ASOS-dış-ortam); korelasyon-CI'ları YOK; ön-kayıt YOK.
- **İstatistik sorunları:** n=14-yıllık-nokta (r=0,89'un hassasiyeti düşük; CI'sız); çoklu-korelasyon-düzeltmesi YOK (8-şehir × 5-sınıf × 3-maruziyet ≈ 120 test); p<0,05-ham.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bu turda çekilmedi (borç).
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar aranmadı (borç); alıntılanma 0 (yeni-yayın).

### BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (tarama kaydı; iddia-defterine yazılmaz).
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Yang-124K-Kore (yazarların-andığı MAT–BKİ/WC-çalışması, OR 1,045/1,082); Kim-yürüme-sıcaklık; Moellering-Smith-sıcaklık-obezite; rs.3.rs-8912977/v1 ABD-ilçe-paneli-preprinti.
- **Açtığı veri açığı:** (deftere yazılmadı) iç-ortam/AC-ölçümlü bireysel-panel borcu.

---

## 5. ALEYHTE-VERİ (dolu — Fig-düzeyi sayılarla)

### 5a. Ters-yön kaydı: Chang vd. 2026 (Tayvan-WBGT; TAM-METİN, Fig-düzeyi)
- **Künye:** Chang SH vd. / 2026 / Int J Endocrinol 2026:6443831 · DOI 10.1155/ije/6443831 / PMID 41756357 / PMCID PMC12932966 · tam-metin okundu.
- **Tasarım:** Taiwan-Biobank n=120.424 (santral-obez 55.927, %46,4; bel-çevresi K≥80/E≥90 cm); WBGT (yaş-öncesi-yıl, konut-township, 50×50 m-model R²=0,99); çok-değişkenli-lojistik (yaş/cinsiyet/sigara/alkol/DM/HT/eğitim/lipidler/eGFR/ürik-asit-ayarlı); D9 (kesitsel-ekoloji) / E1.
- **Sayılar (Tablo 3, ayarlı OR [%95 CI], 1 °C-başına):** santral-Tayvan öğle OR **1,048 (1,012–1,087), p=0,009** (pozitif) ↔ güney-Tayvan öğle OR **0,929 (0,901–0,958), p<0,001** + iş-günü OR **0,954 (0,928–0,980), p=0,001** (NEGATİF — işaret-ters) ↔ kuzey öğle 0,995 (0,967–1,023) p=0,713 + iş-günü 1,015 (0,994–1,036) p=0,164 (null) ↔ doğu öğle 1,018 (0,977–1,060) p=0,393 + iş-günü 0,991 (0,955–1,027) p=0,609 (null).
- **VA-66b'ye karşı-yön:** aynı-ülkede sıcaklık–obezite-ilişkisinin İŞARETİ bölgeye-göre TERSİNE-dönüyor; monoton "sıcak → obezite" okuması bu Fig-düzeyi-veriyle UYUMSUZ. (Yazar-açıklaması: termonötral-üstü adaptif-termojenez + iştah-baskısı + meslek-konfounderı — hipotez-düzeyi, VERİ-değil.)
- **En-ağır-iç-aleyh (yazarın-kendi-sınırlaması #3):** "yalnızca DIŞ-ortam WBGT tahmin edilebildi; iç-ortam (nem-alıcı/KLİMA) ölçülemedi" → VA-66b'nin AC (iç-ortam) mekanizması bu tasarımda ÖLÇÜLEMEZ. AC-hipotezini ne destekler ne çürütür — ölçüm-körü.

### 5b. Gradyan-kırılması (K2-içi aleyh)
- Toplam-S2 r=0,41 p=0,143 (ns) + toplam-S3 r=0,49 p=0,078 (ns) → sıcaklık–BKİ ilişkisi ŞİDDETLİ-obezitede KAYBOLUYOR (Tablo 8). Tek-istisna Daejeon-S3 r=0,60 p=0,022 (şehir-içi-oynaklık; çoklu-test-ham). Monoton-doz-yanıt YOK.

### 5c. Asimetri-kaydı (K1-içi aleyh)
- 28 vs 38 °C: −39 ± 23 kcal/24 sa, p=0,101 (ns) → SICAK-kol termonötralden ayrışmıyor. "Soğuktan-korunma = ısıdan-korunma" simetrisi YOK; AC'nin soğutma-tasarrufu (ısı-maruziyetini-kesme) EE-maliyeti bu deneyde ÖLÇÜLEMEDİ (akut, sağlıklı-zayıf, 30-dk).

### 5d. Ölçüm-kırılması (K2)
- BKİ 2008–2017 ÖZ-BİLDİRİM, 2018+ ÖLÇÜM (Fig 1) → 14-yıllık-trendin ilk-yarısı bildirim-yanlılıklı; VA-66b'nin BRFSS-öz-bildirim-bacağına AYNI-yanlılık-emsali.

### 5e. Açılmamış-provenance borcu (sayı YOK, hüküm YOK)
- Keith SW vd. 2006 ("secular-obeziteye 10-olası-katkı" derlemesi; AC bu-listede) — D0 (derleme): hipotez-kaynağı, VERİ-değil. PMID/DOI bu turda doğrulanmadı (web-429) → künye-borcu; sayı/hüküm YAZILMADI.
- ABD-ilçe-paneli preprinti (10.21203/rs.3.rs-8912977/v1) — VA-66b'ye en-yakın-tasarım-adayı ama preprint + açılmadı → sayı/hüküm YAZILMADI.

---

## 6. KAPANIŞ VE BORÇLAR

- **Kaynak-sayısı:** taranan 775 (birincil; ilk-20 triyaj) + 1570 (vahşi-kol, kapsam-dışı) · kayda alınan **2** (K1 Henkel-2025 + K2 Song-2025; ikisi de TAM-METİN Fig-düzeyi, iddia üretmez).
- **Borçlar (bu dosyada, deftere yazılmadı):** K1-supplement (mmc1/mmc2) + RQ-ölçek-yazım-teyidi + çoklu-kıyas-bilgisi; K2-kovaryat-ayarlı-tekrar + CI'lı-korelasyon + web-429-borcu (tamamlayıcı-tarama-tekrarı); preprint-ilçe-paneli (rs.3.rs-8912977/v1) tam-metin borcu; ilk-20-dışı 755 hit açılmadı.
- **Yasaklara uyum beyanı:** abstracttan hüküm YOK; VERİ tabloları tam-metin-Fig/Tab-sayılı; ledger/Z/sentez YOK; chunk/INDEX/peer/trap dosyasına dokunulmadı; iddia-defterine satır yazılmadı; yazar cümleleri YAZAR İDDİASI bölümünde izole edildi; VA-66b RECS/BRFSS recompute'u yapılmadı (T294/T362-bloke aynen geçerli).
