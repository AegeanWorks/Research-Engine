# ÇALIŞMA KAYDI — VA-182 K5a EN-GÜÇLÜ PRO (HARLEY-BAĞIMSIZ TEKRAR + DOZ-PENCERESİ)

> K5a steelman FOR ftalat-sürücüsü tezi. T266 omurgası (1062-1066) YENİDEN OKUNMADI; omurga-iddia-no'ya ikinci-sayı yazılmadı. Harley-CHAMACOS (1355) yeniden okunmadı, bu kayıt Harley-bağımsız tekrardır.
> Kural: Figür/supplement, asla abstract (K1). K8 mutlak + baz zorunlu. Gözlemselse K7 zorunlu. Tam metin kapalı → bu kayıt TASLAK, iddia üretmez.

---

## KÜNYE
- **Başlık:** Prenatal single and combined exposure to phthalates associated with girls' BMI trajectory in the first six years
- **Yazarlar / yıl / dergi:** Gao H, Geng ML, Gan H, Huang K, Zhang C, Zhu BB, Sun L, Wu X, Zhu P, Tao FB (Ma'anshan Birth Cohort) / 2022 / Ecotoxicol Environ Saf 241:113837
- **DOI / PMID:** 10.1016/j.ecoenv.2022.113837 / PMID 36068761
- **Tam metne erişildi mi:** hayır (DOI Europe PMC kapalı; yalnızca abstract + Europe PMC REST meta doğrulandı → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T366 VA-182 K5a (swarm worker)

## SINIFLANDIRMA
- **D kodu:** D3 (prospektif doğum-kohortu, prenatal idrar + 0-6y izlem)
- **E kodu:** E1 (çevresel doz varsayımı) · **Gerekçe:** kullanılan doz = abstract'ta raporlanmadı (her-trimester idrar µg/L dağılımı tam metinde; erişilemedi) ; insanda ölçülen aralık = aynı kohortun gözlenen aralığı (bilinmiyor, TASLAK) ; oran = hesaplanamaz → E1 şerhli-TASLAK
- **İlgili katman(lar):** L1 (popülasyon epidemiyoloji) + L3 (kohort izlem)
- **İlgili hipotez kartı/kartları:** H10 (ftalat)
- **Rakip model bağlantısı:** M-OBS (gözlemsel çevresel model)

## TASARIM
- **Model sistemi:** insan; Ma'anshan doğum-kohortu (Çin), gebe-kadın + kız-çocuk; yalnızca-kız örneklem
- **n:** toplam 990 anne-kız çifti ; grup başına ___ (lowest/moderate/highest trajektori sınıf-n abstract'ta yok → TASLAK) ; **biyolojik replikat** 990 / teknik replikat yok
- **Süre:** gebelik her-trimester 1× idrar → doğum → 0-6y 12-fizik-muayene (latent-sınıf-büyüme-modeli 3-BMI-trajektori: lowest/moderate/highest)
- **Maruziyet / müdahale:** 7 metabolit (MMP/MEP/MBP/MBzP/MEHP/MEOHP/MEHHP + ΣDEHP + HMW türevi); her-trimester 1× spot idrar + gebelik-ortalaması; log-sürekli (iki-kat/birim-artış OR)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırması (lowest-trajektori referans); plasebo YOK (gözlemsel)
- **Randomizasyon:** yok / **Körleme:** katılımcı — / uygulayıcı — / analiz — (belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** kız-BMI-trajektori sınıf-üyeliği (highest vs lowest; moderate vs lowest); lojistik + quantile-g + BKMR karışım
- **Ölçüm yöntemi:** idrar ftalat (LC-MS/MS varsayımı, tam metin kapalı) + eğitimli-personel boy-kilo/BMI + latent-class-growth + lojistik/quantile-g/BKMR
- **Kayıt (registry no ve protokol uyumu):** Ma'anshan kohort protokolü; ftalat-trajektori hipotezi gözlemsel-ikincil (K9 ikincil-hipotez bayrağı)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş
- [ ] Sükroz/nişasta eşlenmiş
- [ ] Termonötralite belirtilmiş (___ °C)
- [ ] Işık döngüsü / besleme zamanı belirtilmiş
- [ ] Barındırma (tekli/çoklu) belirtilmiş
- [ ] Her iki cinsiyet

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM
- [ ] Serum tipi/konsantrasyonu ___
- [ ] O₂ gerilimi ___ %
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı
- [ ] Hücre hattı + pasaj no ___
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil)

## VERİ  ⟵ *sayılar buraya; yorum yok*

> TASLAK-şerhi: tam metin + Fig/Tab kapalı; aşağıdaki sayılar yalnızca abstract-özetinden (Fig-düzeyi doğrulanmadı). K1/K8 tamamlanmadı → iddia üretmez.

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| kız-highest-trajektori, gebelik-ort MEHHP | lowest-trajektori referans (sınıf prevalansı yok — TASLAK) | ORcrude 2.095 | — (mutlak baz yok) | ~+%110 odds | %95 GA 1.014-4.328 | Abstract (Tab2-çapraz, Fig YOK → TASLAK) |
| kız-highest-trajektori, gebelik-ort ΣDEHP | aynı referans | ORcrude 2.336 | — | ~+%134 | %95 GA 1.022-5.338 | Abstract (Tab2-çapraz → TASLAK) |
| kız-moderate-trajektori, gebelik-ort ΣDEHP | lowest referans | ORcrude 1.879 | — | ~+%88 | %95 GA 1.002-3.522 | Abstract (→ TASLAK) |
| kız-highest, 3.trimester MEP adj | lowest referans | ORadj 1.584 | — | ~+%58 | %95 GA 1.094-2.292 | Abstract (Tab3-çapraz → TASLAK) |
| kız-highest, 3.trimester MEOHP adj | lowest referans | ORadj 2.885 | — | ~+%189 | %95 GA 1.367-6.088 | Abstract (→ TASLAK) |
| kız-highest, 3.trimester MEHHP adj | lowest referans | ORadj 2.425 | — | ~+%143 | %95 GA 1.335-4.407 | Abstract (→ TASLAK) |
| kız-highest, 3.trimester ΣDEHP adj | lowest referans | ORadj 2.632 | — | ~+%163 | %95 GA 1.334-5.193 | Abstract (→ TASLAK) |
| kız-highest, 3.trimester HMW adj | lowest referans | ORadj 2.437 | — | ~+%144 | %95 GA 1.239-4.792 | Abstract (→ TASLAK) |
| karışım (quantile-g / BKMR) | — | null (anlamlı değil) | — | — | NS | Abstract (→ TASLAK) |

- **Dağılım ölçüsü:** OR ± %95 GA (abstract); ham SD/SEM yok → TASLAK
- **Baz değer (baseline) ve mutlak ölçek (K8):** YOK — trajektori sınıf-n/prevalans + sınıf-içi mutlak BMI-ort/SD + idrar-konsantrasyon GM/aralık tam metinde; abstract'ta yok → **K8 karşılanmadı, TASLAK**
- **Doz–yanıt (K4):** kaç doz seviyesi ___ (sürekli-OR; kvartil/tertil kesimi tam metinde) ; monotonik mi bilinmiyor (TASLAK) ; eğrinin şekli bilinmiyor — ancak trimester-penceresi var: 1./2.trimester zayıf/null → 3.trimester tepe (pencere-özgüllüğü, abstract)
- **Zaman seyri:** prenatal (3×-idrar) → 0-6y 12-ölçüm trajektori (erken-yüksek-sınıf); yaşla-güçlenme detayı tam metinde → TASLAK
- **Etki büyüklüğü (standardize):** OR 1.58-2.89 (küçük-orta; GA-alt 1.01-1.37 kırılganlık şerhi)
- **Dropout / kayıp veri:** kohort-kayıp abstract'ta yok → TASLAK (tam metinde bakılacak)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig/Tab okunmadı → YOK (TASLAK)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Abstract-düzeyinde Harley-bağımsız aynı-yön sinyali: Ma'anshan-Çin kız-kohortunda (n=990, 3-trimester-ayrımlı, 12-ölçümlü trajektori) MEP/DEHP-metabolitleri (MEHHP/MEOHP) → highest-trajektori OR 1.6-2.9 (3.trimester-vurgulu, 5 analitte adj-anlamlı) + gebelik-ort ΣDEHP/MEHHP crude-pozitif + karışım-null dürüstlüğü. Kohort (Salinas-Latina vs Ma'anshan-Çin), coğrafya, yaş-penceresi (5-12y vs 0-6y) bağımsız → prospektif zaman-sırası korunur.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Fig-doğrulanmadı → doz-eğrisi, mutlak-risk, sınıf-prevalansı, PAF, eklemli-seri YOK; yalnızca-kız (erkek-genellenemez); tek-şehir; karışım-null doz-atfını zayıflatır; popülasyon-sürücüsü genellemesi YOK.
- **Nedensellik etiketi (K6):** KATKILI (zayıf-orta, prenatal-pencere-amplifikatörü — TASLAK-şerhli) · **Gerekçe:** prospektif zaman-sırası (abstract) + trimester-pencere-özgüllüğü + çoklu-analit-aynı-yön var; ama müdahale YOK, Fig-doğrulanmadı, etki alt-grup/pencere-bağımlı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET ; ayrıştırıcı veri KISMEN (TASLAK) · Olumlu: prenatal-maternal-idrar tasarımı çocuk-adipozitesi→idrar-seyreltme zincirini KIRAR (maruziyet doğumdan-önce); trimester-ayrımlı (yarılanma-tavanını AZALTIR). Olumsuz: (i) yarılanma-saatler → 1×/trimester spot kronik-maruziyeti temsil-ETMEZ (TEK-SPOT-TAVANI); (ii) PVC-ambalaj/işlenmiş-gıda ortak-kaynağı ayrıştırılamadı; (iii) idrar-seyreltme/gestasyonel-kilo/emzirme-transferi satırı kapalı; (iv) yalnızca-kız + tek-şehir → SES/coğrafya ortak-varyansı. K7 **kapatılamadı**.
- **İnsana çeviri mesafesi:** Doz-mesafesi BİLİNMİYOR (TASLAK — idrar-GM kapalı); bağlam-mesafesi BÜYÜK (Ma'anshan-tek-şehir-kız → genel-popülasyona genellenemez).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "In utero MEP/DEHP (MEHHP/MEOHP) significantly associated with high-BMI-trajectory in girls; third-trimester window of vulnerability; no evidence for mixture." Nedensellik iddia edilmez ("associated", "seemed to be").
- **Veriyle uyumlu mu:** kısmen (abstract-özetiyle) · **Fark nerede:** yazar "may/associated/no-evidence-for-mixture" ihtiyat-dili; Fig-doğrulanmadan popülasyon-sürücü genellemesi YOK; eklemli-seri/PAF iddiası YOK.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** non-randomize; 1×/trimester spot-idrar (yarılanma-saatler); yalnızca-kız (erkek YOK); tek-şehir-Çin; diyet/SES ayar detayı kapalı (PVC-konfounder); 12-ölçüm latent-sınıf kesim-bağımlı (sınıf-etiketi keyfi olabilir)
- **İstatistik sorunları:** 7-analit × 3-trajektori × 3-trimester × crude/adj — düzeltme durumu kapalı (çoklu-test şerhi); GA-alt-sınırları 1.01-1.37'de kırılgan (MEHHP-crude 1.014, ΣDEHP-crude 1.022, ΣDEHP-moderate 1.002); karışım-null (quantile-g/BKMR NS) + Buckley-kız-TERS + Sol-erken-negatif ile metabolit/cinsiyet-tutarsızlığı
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NSFC/U22A20361 + Çin-kamu (K5a-ön-taramadan; tam-metin beyanı okunmadı → TASLAK)
- **Tekrarlanabilirlik (K10):** Yön-çoğaltma VAR (Harley-CHAMACOS Q4 OR 2.0-2.2 + Gao-2023-FMI/ABSI + Wen-18y + Sol-13y-LMW aynı-yön; Europe PMC `EXT_ID:36068761 hitCount:1`, retraction `hitCount:0` 2026-11-04); TAM-replikasyon YOK (doz-birimi/kesim farklı, cinsiyet-yönü kohort-arası karışık, karışım-null)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yeni iddia üretilmedi (T366 çözüm-avı TASLAK kaydı; defter/ledger/Z/sentez/INDEX'e dokunulmadı; aynı Fig'e ikinci-sayı yazılmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Gao 2023 Chemosphere PMID 37391081 (n=2950 MEP→FMI/ABSI, tam-metin Fig-gerekli); Wen 2024 Taiwan PMID 38898267 (n=208 18y-trajektori, kapalı-erişim); Kupsco 2022 PROGRESS PMID 34563522 (n=514 ΣDEHP OR 1.53, trimester-ort)
- **Açtığı veri açığı:** tam-metin Fig/Tab + supplement (trajektori-n/prevalans + idrar-GM + adj-kovaryat-listesi + dropout) + tekrarlı-idrar + DXA-yağ-kütlesi + PVC-diyet-ayarlı pre-kayıtlı bağımsız-replikasyon (TASLAK-borcu)
