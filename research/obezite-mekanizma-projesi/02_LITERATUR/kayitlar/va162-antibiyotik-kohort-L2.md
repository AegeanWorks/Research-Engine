# ÇALIŞMA KAYDI — Bailey 2014, 0–23ay antibiyotik → 24–59ay obezite: ≥4 kurs doz-yanıt + geniş-spektrum sinyali (ABD CHOP pediatri-ağı)

> Kural K1: VERİ bölümü abstract+E-utilities sayılarıyla dolduruldu; tam-metin Tablo/Fig detayına erişilemedi → kayıt **taslak**, tek başına iddia üretmez.
> Sorgu damgası: 2026-11-06 · TEK arama dizesi: `early-life antibiotics obesity dose-response meta-analysis cohort (4 courses OR twins)` (2015–2026) · PubMed E-utilities esearch+esummary+efetch + Europe PMC REST + OpenAlex doğrulaması. Websearch 429'a takıldı; PubMed E-utilities ile aynı dize yürütüldü.

---

## KÜNYE
- **Başlık:** Association of antibiotics in infancy with early childhood obesity.
- **Yazarlar / yıl / dergi:** Bailey LC, Forrest CB, Zhang P, Richards TM, Livshits A, DeRusso PA / 2014 / JAMA Pediatrics 168(11):1063–1069
- **DOI / PMID:** 10.1001/jamapediatrics.2014.1539 / PMID 25265089 (E-utilities + Europe PMC + OpenAlex ile doğrulandı 2026-11-06; citedBy ~344–488)
- **Tam metne erişildi mi:** hayır (hayırsa: yalnızca abstract → kayıt **taslak**, iddia üretmez) — JAMA Network 403 + OpenAlex is_oa=false/any_repository_has_fulltext=false + Europe PMC inPMC=N/inEPMC=N/fullText=subscription-required; efetch-abstract + esummary + Europe PMC core kaydı okundu
- **Supplement okundu mu:** hayır — Europe PMC hasSuppl=N; ayrı supplement dosyası yok
- **Kayıt tarihi / kaydeden:** 2026-11-06 / va162 (T453)

## SINIFLANDIRMA
- **D kodu:** (öneri) D3 — retrospektif EHR kohortu (2001–2013) · Nihai kod ana oturum kararı
- **E kodu:** (öneri) E1 · **Gerekçe:** kullanılan doz = terapötik reçete kursu (0–23ay, mean 2.3 kurs/çocuk) ; insanda ölçülen aralık = aynı (pediatri-pratiği) ; oran = ~1 kat
- **İlgili katman(lar):** L1 (fenotip: 24–59ay obezite, NHANES-2000 BMI normu) + L9 (gelişimsel pencere: 0–23ay maruziyet, alt-pencere 0–5/6–11/12–23ay) + L8 (ksenobiyotik: dar/geniş-spektrum ayrımı)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar)
- **Rakip model bağlantısı:** M-DEV (test edilen: erken-pencere antibiyotik → erken-çocukluk obezitesi) + M-MB (geniş-spektrum farkı iddiası)

## TASARIM
- **Model sistemi:** insan popülasyonu; Children's Hospital of Philadelphia birinci-basamak ağı (öğretici klinikler + özel pratikler, kentsel Philadelphia + çevre); 0–23ayda yıllık vizit + 24–59ayda ≥1 vizit koşulu
- **n:** toplam 64.580 ; grup başına abstractta yok (maruz %69; maruz-olmayan %31) ; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** maruziyet 0–23ay; sonlanım 24–59ay obezitesi
- **Maruziyet / müdahale:** 23ay dahil reçetelenmiş antibiyotik tedavi-epizotları (kurs-adedi: sürekli + ≥4 eşiği; tip: geniş-spektrum / dar-spektrum; zamanlama: 0–5ay / 6–11ay / 12–23ay); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** hiç-maruz referans (Cox modelde demografik + pratik + klinik kovaryat ayarlı); diyet kontrolü yok
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** 24–59ay obezitesi (antropometriden doğrudan, NHANES-2000 BMI normu)
- **Ölçüm yöntemi:** EHR antropometri → BMI normu → Cox proportional-hazard (rate ratio)
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel; K9: ön-kayıt yok; sonlanım kayması değerlendirilemedi)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan kohortu)
Hücre çalışması ise (§3.4): uygulanamaz (insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Maruziyet yaygınlığı (0–24ay öncesi) | %31 hiç-maruz (n≈20.020) | %69 maruz; mean 2.3 ± SD 1.5 kurs/çocuk | — | — | — | Abstract |
| Kümülatif ≥4 kurs → obezite (tüm-spektrum) | hiç-maruz ref | RR 1.11 | mutlak risk abstractta yok | +%11 relatif | %95 CI 1.02–1.21 | Abstract (=Tablo 2, tam-metin erişilemedi) |
| Kümülatif ≥4 kurs → obezite (geniş-spektrum) | hiç-maruz ref | RR 1.16 | mutlak risk yok | +%16 relatif | %95 CI 1.06–1.29 | Abstract (=Tablo 2) |
| Erken geniş-spektrum 0–5ay → obezite | maruz-değil ref | RR 1.11 | — | +%11 relatif | %95 CI 1.03–1.19 | Abstract |
| Erken geniş-spektrum 6–11ay → obezite | maruz-değil ref | RR 1.09 | — | +%9 relatif | %95 CI 1.04–1.14 | Abstract |
| Dar-spektrum (her yaş/sıklık) → obezite | maruz-değil ref | null (RR abstractta sayısal yok) | — | — | null | Abstract ifadesi |
| 12–23ay geniş-spektrum → obezite | maruz-değil ref | null ima (yalnızca 0–5 ve 6–11 anlamlı raporlandı) | — | — | NS | Abstract ifadesi |

- **Dağılım ölçüsü:** RR + %95 CI (Cox); SD yalnızca maruziyet-kurs sayısında (2.3 ± 1.5); obezite-insidansı/dağılımı abstractta yok
- **Baz değer (K8):** obezite baz-insidansı + hiç-maruz grup hızı abstractta yok; mutlak ölçek kurulamadı → relatif RR'ler mutlak-kg/BMI'ye çevrilemez
- **Doz–yanıt (K4):** kaç doz seviyesi tam-metin bilinmiyor (abstract yalnızca ≥4 eşiğini sayısal veriyor; "kümülatif maruziyet" ifadesi gradyan ima eder ancak 1/2/3-kurs RR'leri abstractta yok) ; monotonluk değerlendirilemedi ; eğrinin şekli bilinmiyor
- **Zaman seyri:** etki 24–59ayda ölçüldü; etkinin kaçıncı ayda ortaya çıktığı abstractta yok
- **Etki büyüklüğü (standardize):** hesaplanamadı (baz risk + SD yok); relatif +%11 (tüm) / +%16 (geniş ≥4) / +%11 ve +%9 (erken geniş pencereler)
- **Dropout / kayıp veri:** abstractta yok; vizit-koşullu kohort (kayıp/ITT bilgisi tam-metinde)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** tam-metne erişilemediğinden Fig/Tablo sayıları çıkarılamadı; steroid-kullanımı, erkek-cinsiyet, kentsel-pratik, kamu-sigortası, Hispanik-etnisite, astım/hışıltı prediktör olarak sayısal RR'siz listelendi; yaygın-enfeksiyon ve antireflü-ilaçların prediktör olmadığı ifadesi sayısal yok

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 0–23ayda tekrarlı (≥4 kurs) antibiyotik, özellikle geniş-spektrum, 24–59ay obezite hızıyla zayıf-pozitif ilişkili (RR'ler 1.09–1.16 bandında, alt-sınırlar 1.02–1.06'ya yakın); dar-spektrumda sinyal yok ifadesi spektrum-farkını düşündürür ancak tam-metin olmadan güçlendirilemez.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** ≥4 eşiği doz-yanıt eğrisi kanıtı değildir (1/2/3-kurs basamakları + monotonluk abstractta yok); mutlak risk yokken klinik-anlam atfedilemez; 0–5/6–11ay geniş-spektrum RR'leri kritik-pencere kanıtı sayılamaz (endikasyon-karıştırması ayarlanmamış olabilir).
- **Nedensellik etiketi (K6):** KORELE (taslak) · **Gerekçe:** retrospektif EHR, ön-kayıtsız, endikasyon-kovaryatı formal değil, ikiz/kardes kontrolü yok, mutlak-risk ve doz-basamakları eksik
- **Ters nedensellik kontrolü (K7):** uygulanabilir (maruziyet sonlanımdan önce) ; ayrıştırıcı veri yok (enfeksiyon-yatkınlığı/obezite-yatkınlığı ortak-nedeni dışlanmadı)
- **İnsana çeviri mesafesi:** doğrudan insan; evren CHOP pediatri-ağı (ABD-kuzeydoğu, kentsel-ağırlıklı) → genel-popülasyona genelleme temkinli; doz birebir terapötik

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "0–23ayda tekrarlı geniş-spektrum maruziyeti erken-çocukluk obezitesiyle ilişkili; yaygın-çocukluk-enfeksiyonları geniş-spektrum reçetesiyle en-sık çakıştığı için antibiyotik-seçimini daraltmak potansiyel değiştirilebilir risk faktörüdür."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** abstract RR'leri yön-uyumlu ancak mutlak-risk/doz-basamağı/endikasyon-ayar detayı olmadan "daraltma obeziteyi azaltır" müdahale-çıkarımı veriyi aşar; dar-spektrum null'u tam-metin sayısı olmadan spektrum-mekanizması kanıtı sayılmaz

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** endikasyon-karıştırması (enfeksiyonun kendisi vs antibiyotik ayrışmadı; yazar da en-sık tanının yaygın-enfeksiyon olduğunu notluyor); ağ-dışı reçete/içim-uyumu yanlış-sınıflaması; adiposite (DXA) yok, BMI-normu ikili obezite; tam-metin kovaryat listesi görülmedi
- **İstatistik sorunları:** doz-basamakları + 1/2/3-kurs sayıları + çoklu-karşılaştırma + alt-grup (pencere×spektrum) düzeltmesi abstractta yok; %69 maruz yaygınlığında ≥4 eşiği post-hoc olabilir (tam-metin gerekir)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** abstract/Europe PMC kaydında beyan yok; tam-metinde bakılamadı
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayıtta yok; aynı-ağ Gerber-2016 (0–6ay primer + 46 discordant-ikiz null, bu arşivde va162-k5a-2016-gerber-ikiz-null) ve Rasmussen-2018 meta (pooled OR 1.11, >1 tedavi OR 1.24) ile birlikte okunmalı — yön-uyumlu ancak Gerber-ikiz null'u nedensel okumayı zayıflatır

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** "dar-spektrum da obezjenik" okumasını zayıflatır (abstract null ifadesi, tam-metin gerekir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Rasmussen 2018 Diabetes Obes Metab (PMID 29359849, Bailey dahil 8-çalışma meta, pooled OR 1.11); Gerber 2016 JAMA (PMID 27002447, discordant-ikiz null karşı-kanıt); Bailey tam-metni (Tablo 2 doz-basamakları + Fig doz-eğrisi + e-kovaryatlar için)
- **Açtığı veri açığı:** Bailey tam-metni Tablo 2 (1/2/3/≥4 RR'leri + geniş/dar×pencere matrisi) + mutlak-risk + endikasyon-ayarlı duyarlılık + Fig doz-eğrisi çıkarımı
