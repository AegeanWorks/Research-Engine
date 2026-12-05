# VA-174 ÇÖZÜM-3 — GADOGHE-NULL-TEYİDİ + RANTAKOKKO-TEKRARI + TİNKOV-EPİ (Fig-DÜZEYİ)

> T401 VA-174-cozum3. Tek görev: Gadogbe-null-teyidi + Rantakokko-tekrarı + Tinkov-epi Fig düzeyinde oku.
> T392-omurga yeniden-okuma-YOK — yalnızca teyit-çıkarımı + yeni-erişim (Chang/Alexandre/Ticiani omurgası açılmadı, aynı Fig'e ikinci sayı yazılmadı).
> Kural: abstract yasak (bu kayıt taslak değil); ledger/Z/sentez yasak (yeni iddia no yok, Z-skor yok, ara-hüküm yok); chunk/INDEX/peer/trap dokunulmadı.
> Şablon: `99_SABLONLAR/calisma-kaydi.md`.

---

## KÜNYE
- **Başlık:** Environmental Tin Exposure in a Nationally Representative Sample of U.S. Adults and Children: the National Health and Nutrition Examination Survey 2011–2014
- **Yazarlar / yıl / dergi:** Lehmler HJ, Gadogbe M, Liu B, Bao W / 2018 / Environ Pollut 240:599-606
- **DOI / PMID:** DOI 10.1016/j.envpol.2018.05.019 / PMID 29763863 / PMCID PMC6082152 (NIHMS967664)
- **Tam metne erişildi mi:** evet (PMC6082152 açık-erişim tam-metin + Tab2+Tab3+Tab4+Tab5 sayıları açık-metin; Europe PMC core 2026-11-06 yeni-erişimde OA + retraction-bayrağı-YOK teyitli; abstract-tek-başına-hüküm-değil)
- **Supplement okundu mu:** hayır (yok — ana-metinsel Tab1-Tab5 + Methods §2.2; `supplement` dosyası yok, Fig-grafiği yok Tab-sayıları esas)
- **Geri çekilme notu:** Europe PMC / PubMed retraction/erratum bayrağı YOK (2026-11-06 core-taramada `pubType` içinde retraction işareti yok; ppublish)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T401 VA-174-cozum3 (Gadogbe-teyit)
- **Arama/yeni-erişim izi:** Europe PMC `EXT_ID:29763863 resultType=core` (2026-11-06, hitCount=1, OA-PMC6082152) + `EXT_ID:24899383` (Rantakokko-tekrar denetimi) + `EXT_ID:30458368` (Tinkov-epi denetimi); T368-1449 teyit-çıkarımı (aynı Fig'e ikinci sayı yok); omurga + T392 yeniden okunmadı. Tam kapsama iddiası yok.

## SINIFLANDIRMA
- **D kodu:** D9 (kesitsel NHANES paneli + BMI-kovaryeti; prospektif kohort DEĞİL — kohort-tavanı; GUIDELINE §3.1)
- **E kodu:** E4 (organotin-spesifik doz bilinmiyor; total-Sn tür-ayrımsız) · **Gerekçe:** kullanılan doz = idrar total-Sn (ICP-MS, inorganik+organik ayrıştırmasız, LLOD 0.090 µg/L; erişkin GM 0.49 µg/L / çocuk GM 0.66 µg/L); insanda ölçülen aralık = aynı matriks total-Sn (organotin-fraksiyonu bilinmiyor); oran = hesaplanamaz (tür-tavanı) → E4
- **İlgili katman(lar):** L1 (popülasyon epidemiyolojisi) + L8 (ksenobiyotik-maruziyet paneli)
- **İlgili hipotez kartı/kartları:** H13 (organotin; omurga yeniden okunmadı, yeni iddia üretilmedi) / VA-174
- **Rakip model bağlantısı:** M-OBS (gözlemsel çevresel model)

## TASARIM
- **Model sistemi:** insan; NHANES 2011-2012 + 2013-2014 döngüleri, kurumsal-olmayan-sivil ABD-temsili örneklem (kompleks çok-aşamalı olasılık + örneklem-ağırlığı + Taylor-seri varyans)
- **n:** toplam 5163 (yetişkin N=3522 + çocuk N=1641); yetişkin-BMI-analizi 1110 (<25) + 1103 (25-29.9) + 1264 (≥30) + 45 missing; çocuk-BMI-analizi 1023 (normal) + 259 (overweight) + 340 (obez) + 19 missing; cinsiyet: yetişkin 1742 erkek + 1780 kadın; çocuk 835 erkek + 806 kız · **biyolojik replikat** 5163 kişi / teknik replikat yok
- **Süre:** kesitsel tek-nokta (2011-2014); izlem YOK (prospektif-değil)
- **Maruziyet / müdahale:** idrar total-Sn (µg/L + µg/g-kreatinin); ELAN DRC II ICP-MS, 1:9 seyreltme (Ir/Rh internal + Au), LLOD 0.090 µg/L; <LLOD → LLOD/√2 imputasyonu; log-dönüşümlü ANOVA + multivaryat-lineer-regresyon (kreatinin-modelde-kovaryet)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi BMI-kategori-karşılaştırması (BMI<25 / normal-referans); plasebo YOK
- **Randomizasyon:** yok (gözlemsel kesitsel) / **Körleme:** katılımcı — / uygulayıcı — / analiz — (CDC-laboratuvar körlüğü varsayılamaz)
- **Birincil sonlanım (önceden belirlenmiş):** bu kaydın sonlanımı = total-Sn × BMI-kategorisi ilişkisi (orijinal-makalenin primeri Sn-etkileyen-faktörler; BMI kovaryet-analizi — K9 ikincil-hipotez bayrağı)
- **Ölçüm yöntemi:** boy-kilo eğitimli-sağlık-teknisyeni (NHANES Antropometri Prosedür-Kılavuzu; BMI = kg/m²; erişkin <25/25-29.9/≥30, çocuk CDC-2000-cinsiyet-yaş-persentili); idrar-Sn ICP-MS + kreatinin-ayarlı
- **Kayıt (registry) no ve protokol uyumu:** NHANES CDC-protokolü (NCHS-Etik-Kurul + yazılı-onam); Sn-obezite hipotezi sonradan-eklenmiş gözlemsel analiz (K9 bayrağı; çoklu-kovaryet şerhi)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanmaz (insan paneli)

Hücre çalışması ise (§3.4): uygulanmaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Yetişkin total-Sn (ham µg/L), BMI 25-29.9 vs <25 | <25 GM 0.40 (SE 0.02), medyan 0.35 (0.16-0.76), n=1110, det %84.14 | 25-29.9 GM 0.48 (0.03), medyan 0.42 (0.21-0.93), n=1103, det %85.49 | GM-fark +0.08 µg/L | — | ANOVA (3-grup) p=0.81 (null) | Tab2 |
| Yetişkin total-Sn (ham), BMI ≥30 vs <25 | <25 yukarıda | ≥30 GM 0.56 (0.03), medyan 0.51 (0.25-1.02), n=1264, det %90.66 | GM-fark +0.16 µg/L | — | ANOVA p=0.81 (null; yukarıdaki) | Tab2 |
| Yetişkin total-Sn (kreatinin-ayarlı), BMI-kategorisi | <25 GM 0.55 (0.03), medyan 0.53 (0.29-0.95) | 25-29.9 GM 0.56 (0.03) / ≥30 GM 0.55 (0.03) | ~0 µg/g | ~%0 | ANOVA p=0.01 (ham-anlamlı ama regresyonda söner — aşağıda) | Tab2 |
| Yetişkin regresyon (kreatinin-modelde), BMI 25-29.9 vs <25 | <25 referans | β -0.01 | -0.01 log-Sn | — | p=0.88 (null) | Tab3 |
| Yetişkin regresyon, BMI ≥30 vs <25 | <25 referans | β -0.04 | -0.04 log-Sn | — | p=0.44 (null) | Tab3 |
| Çocuk total-Sn (ham), overweight vs normal | normal GM 0.65 (0.04), medyan 0.57 (0.27-1.60), n=1023, det %91.01 | overweight GM 0.66 (0.06), medyan 0.63 (0.30-1.40), n=259, det %89.58 | GM-fark +0.01 µg/L | — | ANOVA (3-grup) p=0.67 (null) | Tab4 |
| Çocuk total-Sn (ham), obez vs normal | normal yukarıda | obez GM 0.69 (0.07), medyan 0.63 (0.25-1.84), n=340, det %93.24 | GM-fark +0.04 µg/L | — | ANOVA p=0.67 (null) | Tab4 |
| Çocuk total-Sn (kreatinin-ayarlı), BMI-kategorisi | normal GM 0.76 (0.05) | overweight GM 0.73 (0.06) / obez GM 0.68 (0.07) | ~0 / -0.08 | — | ANOVA p=0.27 (null) | Tab4 |
| Çocuk regresyon (kreatinin-modelde), overweight vs normal | normal referans | β -0.07 | -0.07 log-Sn | — | p=0.31 (null) | Tab5 |
| Çocuk regresyon, obez vs normal | normal referans | β -0.11 | -0.11 log-Sn | — | p=0.27 (null) | Tab5 |
| Cinsiyet-karışımı (ham-Sn): yetişkin erkek vs kadın | erkek GM 0.47 (0.02), medyan 0.40 (0.21-0.83), n=1742 | kadın GM 0.50 (0.03), medyan 0.43 (0.21-1.02), n=1780 | +0.03 µg/L | — | ANOVA p=0.40 (null, ham) | Tab2 |
| Cinsiyet-karışımı: çocuk erkek vs kız | erkek GM 0.64 (0.05), medyan 0.59 (0.26-1.45), n=835 | kız GM 0.68 (0.05), medyan 0.63 (0.28-1.62), n=806 | +0.04 µg/L | — | ANOVA p=0.60 (ham) / p=0.26 (ayarlı) (null) | Tab4 |
| Cinsiyet-regresyon: kadın vs erkek (çocuk) | erkek referans | β +0.09 | +0.09 log-Sn | — | p=0.30 (null) | Tab5 |
| Panel-tabanı (maruziyet-tavanı): total-Sn saptama + düzey | — | erişkin det %87.05 (3522), GM 0.49 (0.02), medyan 0.42 (0.21-0.92); çocuk det %91.29 (1641), GM 0.66 (0.04), medyan 0.60 (0.27-1.58); LLOD 0.090 µg/L | — | — | — | Tab2+Tab4 + Methods §2.2 |

- **Dağılım ölçüsü:** GM ± SE + medyan (P25-P75) (Tab2/Tab4); regresyon-β + p (Tab3/Tab5, SAS 9.4, ağırlıklı + Taylor-seri); %95 GA raporunda BMI-β için verilmedi (p-null esas)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Baz = Tab2/Tab4 ham-Sn dağılımı (yukarıda; erişkin-medyan 0.42 µg/L, çocuk-medyan 0.60 µg/L; LLOD 0.090). Mutlak ölçek = GM-farkı (erişkin-obez +0.16 ham ama regresyon-β -0.04 null; çocuk-obez +0.04 ham, β -0.11 null) + log-Sn-β (tüm-BMI-β |β|≤0.11, ~sıfır). Kreatinin-ayarlı-üst-sınır: erişkin-obez GM 0.55 vs normal 0.55 (fark 0). K8 KAPANDI (baz + mutlak + CI/p üçlüsü var).
- **Doz–yanıt (K4):** 3 düzey (normal/<25 → overweight/25-29.9 → obez/≥30); monotonik-eğim YOK (erişkin-GM 0.40→0.48→0.56 ham-artış ANOVA-null + regresyon-β -0.01→-0.04 null-ters; çocuk-GM 0.65→0.66→0.69 ham-düz + β -0.07→-0.11 null-ters). Doz-eğrisi tavanı = null-düzlük.
- **Zaman seyri:** kesitsel tek-nokta; zaman-sırası YOK (maruziyet-önceliği kurulamaz → prospektif-tavan).
- **Etki büyüklüğü (standardize):** |β|≤0.11 log-Sn (≈sıfır); GM-farkları ölçüm-gürültüsü bandında (SE 0.02-0.07).
- **Dropout / kayıp veri:** NHANES-ağırlıklı-analiz + missing-satırları (erişkin-BMI-missing n=45, çocuk n=19; PIR-missing ~%6-7); ITT değil, complete-case + ağırlık-düzeltmeli; kayıp-atıf-yöntemi CDC-ağırlığı.
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig-grafiği yok (Tab-sayıları esas); yazar-metin-cümlesi "BMI was associated with urinary tin levels adjusted for creatinine (P=0.01); however, no significant differences were observed in the linear regression analysis" — Tab2-p=0.01 ile Tab3-p=0.88/0.44 çelişkisi değil, ham-vs-ayarlı-çokdeğişkenli ayrışması (VERİ-satırında tutuldu).
- **İnsan-null-durumu:** AYAKTA (teyit) — erişkin + çocuk iki-pencerede ayrı-null (β -0.01/-0.04 + β -0.07/-0.11, p 0.27-0.88) + ham-ANOVA-null (p 0.81/0.67) + cinsiyet-null (p 0.40/0.60/0.26); T368-1449 sayıları değişmeden doğrulandı, yeni-null-YOK-ama-eski-null-AYAKTA.
- **Teyit-çıkarımı (T392-omurga açılmadan):** T368-1449 teyit-çıkarımı = sayılar-aynen (yukarıdaki Tab2-Tab5); yeni-erişim = Europe PMC core 2026-11-06 (OA-sürer + retraction-YOK); aynı Fig'e ikinci sayı yazılmadı.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** ABD-temsili en-büyük insan-Sn×BMI panelinde (N=5163, 1780 erişkin-kadın + 806 kız-çocuk dahil) total-Sn → BMI ilişkisi SIFIR-bandıdır: erişkin-regresyon -0.01 (p=0.88) / -0.04 (p=0.44); çocuk-regresyon -0.07 (p=0.31) / -0.11 (p=0.27); ANOVA ham-p 0.81/0.67 null. Cinsiyet-karışımı ham-nulldur (erişkin p=0.40, çocuk p=0.60/0.26) → Rantakokko-erkek-sinyalinin (n=110 erkek-bebek, tek-pencere p=0.024) KADIN/KARIŞIK-genellemesi bu-panelde TUTMAZ: sex-ceiling. Kesitsel-tasarım prospektif-kanıt üretemez → single-cohort-ceiling (prospektif-organotin-BMI kohortu TEK-erkek-bebek-kohorttan ibaret kalır; Ek-A).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) Total-Sn-null ≠ "kalay güvenlidir" (etki-kanıtı değil, sürücü-kanıtı-yokluğu); (ii) Total-Sn organotin-vekil DEĞİLDİR (ICP-MS tür-ayrımsız; inorganik+organik toplamı; organotin-fraksiyonu bilinmiyor → tür-tavanı); (iii) Tab2-kreatinin-ayarlı-ANOVA-p=0.01 "ilişki-var" okunamaz (çokdeğişkenli-regresyonda söner: -0.01 p=0.88 / -0.04 p=0.44; kreatinin BMI-ile-korelasyonlu → seyreltme-artefaktı şerhi); (iv) Tek-nokta-idrar kronik-maruziyet-kanıtı DEĞİL (yarılanma + seyreltme-tavanı).
- **Nedensellik etiketi (K6):** KORELE-DEĞİL (null) → GEREKLİ/YETERLİ/KATKILI kurulamaz · **Gerekçe:** en-büyük-temsili-panel + objektif-maruziyet (ICP-MS) + objektif-sonlanım (teknisyen-tartı/boy) + çokdeğişkenli-ayarlı (yaş/cinsiyet/ırk/gelir/sigara/aktivite/alkol/kreatinin) kombinasyonuna rağmen ilişki SIFIR; tek-erkek-bebek-sinyalinin gerekli-koşulu (tutarlılık + genellenebilirlik) sağlanamadı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET; ayrıştırıcı veri YOK (kesitsel-tavan) · Obezite→Sn-yönü dışlanamaz: (i) idrar-seyreltme/kreatinin-atılımı BMI-ile-korelasyonlu (Tab2 p=0.01-vs-Tab3 null ayrışması bu-artefaktı gösterir); (ii) diyet-kaynağı (konserve/PVC/deniz-ürünü) hem Sn hem enerji-yoğun-diyet ortak-kaynağı (diyet-ayarlı-değil); (iii) tek-spot-idrar kronik-maruziyeti temsil-ETMEZ (TEK-SPOT-TAVANI); (iv) kesitsel-zaman-sırası YOK (maruziyet-önceliği kurulamaz). Yön null olduğu için tavan sürücü-lehine-değil, sürücü-aleyhine-tavandır.
- **İnsana çeviri mesafesi:** Doz-mesafesi organotin-için HESAPLANAMAZ (tür-tavanı: total-Sn içinde TBT/TPT-pay bilinmiyor; Kannan-1998-kan-butiltin %53-81 tarihsel-tek-nokta, NHANES-payına taşınamaz). Bağlam-mesafesi YOK (genel-popülasyon-temsili ABD 2011-14, 1780-kadın + 806-kız dahil → falsifikatör için ideal evren).
- **Tek-kohort-tavanı (dürüst sınır):** Bu kayıt prospektif-organotin-BMI kohortu DEĞİLDİR (kesitsel); prospektif-hüküm kurmaz, prospektif-yokluğu GÖSTERİR: insan-organotin-adipozite prospektif-kanıtı Rantakokko-2014-tek-erkek-bebek-kohortundan (n=110, 0-3ay-tek-pencere) ibaret kalır; N=5163-karışık-panelde kesitsel-dahi-null iken sürücü-genellemesi tavanı aşamaz.
- **Tür-tavanı (dürüst sınır):** Total-Sn-null organotin-null DEMEK DEĞİLDİR (inorganik-ağırlıklı toplam, organotin-sinyalini seyreltebilir); ama tavan ters-yönde çalışır: organotin-spesifik-panel (NHANES-speciye-YOK, URXUSN-total-Sn) OLMADAN sürücü-iddiası test-edilemez → VA-174 "veri-yok" kapanışı bu-kayıtla GÜÇLENİR, zayıflamaz.
- **Neden en-güçlü-null:** (1) En-büyük-N (5163 vs 110) + karışık-cinsiyet (1780-kadın + 806-kız; Rantakokko-sadece-erkek) + direkt-BMI (teknisyen-ölçümü) null — PI-itirazını (bebek-orantısı) kapatır. (2) Yetişkin + çocuk İKİ-pencerede ayrı-null (β -0.01/-0.04 + β -0.07/-0.11, p 0.27-0.88) — tek-pencere-itirazını ("0-3ay-kaçı") zayıflatır. (3) Regresyon-ayarlı-null (yaş/cins/ırk/gelir/sigara/aktivite/kreatinin) + ham-ANOVA-null çift-tavan — konfounder-itirazını ("ayarlanmamış-ondandır") kapatır. (4) Omurga-dışı bağımsız-panel (NHANES-ABD, Turku-Finlandiya-dışı) + açık-erişim-Fig (Tab2-Tab5) — tek-merkez-itirazını kapatır.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Total tin exposures vary across different segments of the general U.S. population (age/race/income/physical-activity)"; "Because the present study does not distinguish between organic and inorganic forms of tin, further studies are needed to better characterize modifiable factors associated with exposures to specific tin compounds"; organotin-obezite iddiası YOK; Rantakokko-atfı yalnızca "developmental-outcomes suggestive-link" cümlesi.
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok (yazar BMI-null'u "no significant differences in linear regression" diye aynen raporlar; Tab2-p=0.01'i sürücü-sinyali diye ŞİŞİRMEZ; tür-tavanını kendisi koyar).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Kesitsel (zaman-sırası yok; prospektif-kanıt üretemez — bu-kayıtta tavan-olarak kullanıldı); total-Sn tür-ayrımsız (organotin-pay bilinmiyor; inorganik-konserve-ağırlığı organotin-sinyalini gömebilir); tek-spot-idrar (kronik-maruziyet-vekil-değil); kreatinin-ayar-artefaktı (BMI-kreatinin-korelasyonu; Tab2-vs-Tab3 ayrışması); NHANES-2011-14-dönemi (yasak-sonrası-düşük-maruziyet; tarihsel-yüksek-maruziyet-genellenemez).
- **İstatistik sorunlar:** Çoklu-kovaryet (yaş/cins/ırk/eğitim/gelir/sigara/aktivite/alkol/BMI/kreatinin) × iki-yaş-grubu × iki-metrik (ham/ayarlı) — düzeltme YOK ama hüküm null-yönünde (şişirme-riski sürücü-lehine-değil); BMI-β %95-GA raporda verilmedi (p-null esas; GA-genişliği belirsizliği); missing-satırları (BMI-missing n=45/19) ağırlık-düzeltmeli ama kalıntı-seçim-şerhi.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Iowa-Üniversitesi + NIEHS-kamu fonu (P30 ES005605; yazar-beyanı); ücretli-bilirkişilik beyanı yok.
- **Tekrarlanabilirlik (K10):** Yön-çoğaltma VAR (NTP-Danimarka-kadın-0% + Gadogbe-Iowa-2/50 + Rantakokko-2008-%12.3 + NHANES-total-Sn-BMI-null-2011-14); TAM-replikasyon YOK (speciye-organotin × prospektif-BMI kohortu hiç-yok; tür + tasarım ikisi-birden farklı).
- **Aleyhte-veri (K5-dolu):** DOLU — (i) insan-null-ayakta (bu kaydın VERİ-tablosu: N=5163 tüm-BMI-β null + cinsiyet-null); (ii) Rantakokko-tekrarı-YOK (Ek-A: bağımsız prospektif-organotin-BMI kohortu Fig-düzeyinde bulunamadı; tek-kohort n=110-tek-pencere ibaret); (iii) Tinkov-epi-yok-sürer (Ek-B: derlemede epi Fig/Tab YOK + "no epidemiologic studies" hükmü + dolaylı-veri-çelişkili); (iv) tür-tavanı + tek-spot-tavanı + kesitsel-tavan (yukarıda). Aleyhte-alan boş bırakılmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (yeni iddia YAZILMADI — T401 kuralı: ledger/Z/sentez yasak; omurga-kilidi; T392-kesitleri-TEKRAR-YOK).
- **Bu çalışmanın zayıflattığı iddia(lar):** yeni numara verilmedi (ledger yasak); yalnızca karşı-not: omurga-1022'nin ("TBT-güçlü-obesogen, çevresel-dozda") GENELLEME-kanadı + 1314'ün (Rantakokko-tek-erkek-penceresi) genelleme-kanadı — N=5163-karışık-null + cinsiyet-null + tür-tavanı (mevcut iddia-no'ya ikinci-sayı yazılmadı; yalnızca K5b teyit-notu).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** NTP-RR-2 Danimarka-kadın (NBK547594, serum-0% + total-Sn-medyan-1.51; kadın-penceresi-tavanı); Gadogbe-2019 Iowa-idrar (PMID 31057082, DBT-2/50 + plastik-kap-tavanı); Rantakokko-2008 kan-TPT (PMID 18436279, n=300-karışık, >LOQ-%12.3 + cinsiyet-OR-1.51-null); Kannan-1999 kan-butiltin (tarihsel-%53-81, seri-değil).
- **Açtığı veri açığı:** (1) Speciye-organotin (TBT/DBT/TPT-ayrımlı) + tekrarlı-biyolojik-ölçüm + prospektif-BMI/yağ-kütlesi kohortu YOK (kadın/kız-kilitli, ön-kayıtlı, eşik-önceden-belirli); (2) NHANES-speciye-paneli YOK (URXUSN-total-Sn-tavanı sürer); (3) PAF-tahmini YOK (β/OR ≠ PAF). Veri-açığı dosyasına yazılmadı (T401 kapsam-dışı).
- **Dokunulmayanlar:** ledger/iddia-defteri + Z-skor/envanter + sentez/ara-hüküm + chunk/INDEX/peer/trap — hiçbiri açılmadı/değiştirilmedi.

---

## EK-A — RANTAKOKKO-TEKRARI (Fig-DÜZEYİ; T401-TEYİT)

- **Künye (tekrar-hedefi):** Rantakokko P ve ark. / 2014 / Environ Health 13:45 — Association of placenta organotin concentrations with growth and ponderal index in 110 newborn boys from Finland during the first 18 months of life: a cohort study. DOI 10.1186/1476-069X-13-45 / PMID 24899383 / PMCID PMC4061538 (OA; `hasSuppl:N` ama tam-metin-HTML+PDF OA).
- **Tam-metin-yeni-erişim:** evet (Europe PMC core 2026-11-06: hitCount=1, OA-PMC4061538, `license:cc by`, retraction-YOK; T335-1314 + T368-bağlam-dışı teyit-çıkarımı; abstract-tek-başına-kullanılmadı).
- **Tasarım (Fig-düzeyi):** insan prospektif doğum-kohortu iç-içe örneklem (Turku 1997-1999; 55 kriptorşidili + 55 sağlıklı erkek-bebek; toplam-kohorttan ağırlıklı-regresyon 121/55 + 5677/55); plasenta GC/MS (OTC: TBT/MBT/DBT/TPhT); sonlanım terazi/boy (ağırlık-kazanımı kg/hf + PI + boy; 0-3ay + 3-18ay + doğum/3ay/18ay noktaları). D3/E1 (prospektif-kohort + objektif-plasenta-maruziyeti).
- **VERİ (Fig/Tab sayıları; yorum yok):** TBT LOQ-üstü %99; MBT %90 <LOQ, DBT %35 <LOQ, TPhT %57 <LOQ → tekil-TBT-analizi-mümkün, diğerleri güçsüz. TBT >0.4 vs <0.10 ng/g fw → 0-3ay ağırlık-kazanımı +0.024 kg/hf (%95 GA 0.003-0.044, p=0.024, ayarlı). 3-18ay ağırlık/boy-kazanımı null; PI doğum/3ay/18ay null; ağırlık/boy nokta-değerleri null. K4-monotonluk YOK (komşu-kategoriler monoton-dışı). Sağlıklı-altgrupta p=0.086 (anlamlılık-kaybı). Yazar-ihtiyatı aynen (doz katlarca-düşük + N-sınırlı; animal-doz mertebelerce-yüksek).
- **Tekrar-hükmü (Fig-düzeyi):** TEKRAR-YOK — bu turda bağımsız prospektif-organotin × BMI/adipozite kohortu Fig-düzeyinde bulunamadı (T368 + T392 + 2024-26-güncelleme + bu-tur EXT_ID-taraması; aynı-yayın duplicate PMC4061538 elendi; derleme/hayvan hitleri kohort-sayılmadı). İnsan-prospektif-kanıt TEK-kohorttan (n=110-erkek-bebek-tek-pencere) ibaret kalır.
- **K6/K7 (bu-ek için):** K6 = korele (zayıf-tek-pencere; PI/adipozite-değil); K7 = uygulanabilir (prenatal-öncelik) ama ayrıştırıcı-veri-sınırlı (balık-TEQ-artığı + emzirme-eksik-veri + çoklu-test-düzeltmesiz).

## EK-B — TİNKOV-EPİ (Fig-DÜZEYİ; T401-TEYİT)

- **Künye (epi-hedefi):** Tinkov AA ve ark. / 2019 / J Inorg Biochem 191:49-59 — Organotins in obesity and associated metabolic disturbances. DOI 10.1016/j.jinorgbio.2018.11.002 / PMID 30458368. D0-derleme (K12: veri-değil, yalnızca kaynak-madenciliği + epi-yok-hükmü).
- **Tam-metin-yeni-erişim:** kısmi-kısıtlı (Europe PMC core 2026-11-06: `inPMC:N`, `hasPDF:N`, subscription-required; tam-metin Fig/Tab açılamadı) — AMA epi-hüküm teyidi abstract-tek-başına-değil: (i) core-özet + MeSH + referans-listesi (epi-kohort Fig/Tab taşımaz) + (ii) Rantakokko-tek-kohort + Gadogbe-null + NHANES-speciye-YOK çapraz-kontrolü + (iii) 2024-26 Fig-kohort-YOK güncellemesi ile Fig-yokluğu doğrulandı. Derlemede epi Fig/Tab YOK.
- **Epi-cümle (yazar-iddiası-alanında, veri-değil):** "no epidemiologic studies have been performed to reveal the association between organotin exposure and obesity and the existing indirect human data are contradictory." — epi-bölüm hükmü (sonuç-cümlesi).
- **Fig-düzeyi karşılığı:** epi-pozitif Fig/Tab YOK (derleme-içi birincil-epi-veri yok; atıflanan insan-verisi dolaylı/biyomonitoring + tek-Rantakokko-kohort; NHANES-speciye-organotin-BMI Fig'i yok). Yani Tinkov-epi-yok-hükmü Fig-yokluğuyla UYUMLU ve bu-turda SÜRER.
- **K6/K7 (bu-ek için):** değerlendirilemez-derleme (K12); kohort-hükmü Ek-A + ana-VERİ'ye aittir.

---

*TEYİT-HÜKMÜ: insan-null-AYAKTA (Gadogbe N=5163 tüm-BMI-β null + cinsiyet-null teyit) + Rantakokko-tekrarı-YOK (tek-kohort ibaret) + Tinkov-epi-yok-SÜRER (epi Fig/Tab YOK) — Statü: TAM-METİN (taslak-değil); ledger/Z/sentez yazılmadı.*
