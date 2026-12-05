# ÇALIŞMA KAYDI — Mao 2024, ppBMI → 0–2y BMI-trajektori + doğum-ağırlığı zincir-aracılığı → okul-öncesi BMI (Chengdu retrospektif kohort, n=833)

> Kural K1: VERİ bölümü Tablo 2–3 bootstrap aracılık sayıları + Tablo 1 bazlarıyla dolduruldu (HAM → ayarlı merdiven).
> Sorgu damgası: 2026-11-04 · Europe PMC REST: TITLE_ABS:(infant OR baby OR offspring) AND TITLE_ABS:(obesity OR overweight OR adiposity) AND TITLE_ABS:(maternal) AND TITLE_ABS:(positive OR higher OR increased OR "dose-response").

---

## KÜNYE
- **Başlık:** Long-term impact of maternal pre-pregnancy BMI on the risk of overweight/obesity in preschool children: mediation by infant birth weight and BMI trajectory group from 0 to 2 years.
- **Yazarlar / yıl / dergi:** Mao A, Yang SQ, Luo YJ, Ren Y, Yan X, Qiu YR, Yang X / 2024 / BMC Public Health 24:3404
- **DOI / PMID:** 10.1186/s12889-024-20914-x / PMID 39695512 (PMCID PMC11654201; Europe PMC ile doğrulandı 2026-11-04)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Figür 1–2 + Tablo 1–3 okundu)
- **Supplement okundu mu:** evet (GBTM 2–6 grup cubic seçim + 4-trajektori detayı; Europe PMC hasSuppl Y)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va192-k5a (counter-evidence alt-oturumu)

## SINIFLANDIRMA
- **D kodu:** D0 (retrospektif doğum-kohortu + zincir-aracılık modeli; doz/müdahale basamağı yok)
- **E kodu:** E2 · **Gerekçe:** kullanılan doz = yok (gözlemsel) ; maruziyet ppBMI ilk-prenatal öz-bildirimi ; sonlanımlar doğum-kayıt + hemşire ölçümü (0–2y 7 nokta, WHO z GBTM) + doktor ölçümü (6–7y BMI) ; oran = N/A kat
- **İlgili katman(lar):** L1 (fenotip: 0–2y BMI-TG + 6–7y BMI) + L9 (gelişimsel pencere: pre-pregnancy → 0–2y → okul-öncesi)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar)
- **Rakip model bağlantısı:** M-DEV (test edilen: maternal pre-pregnancy adiposite → IBW + 0–2y büyüme-trajektori → okul-öncesi adiposite gelişimsel zinciri)

## TASARIM
- **Model sistemi:** insan popülasyonu; Chengdu Kadın-Çocuk Merkez Hastanesi 2014 doğumları (urban ağırlıklı); çocukların %53.3'ü erkek
- **n:** toplam 833 anne-çocuk çifti (4.474 taranandan Figür 1 eleğiyle; inklüzyon: 18–35y, ≤14. hafta kayıt, 37–42 hafta, singleton, Apgar>7, 0–2y ≥4 ölçüm incl ≥1 kez >1y); exposed ppBMI overweight/obez 110 (%13.21); trajektori: stable-slow 125 (%15.01) / stable-average 356 (%42.74) / stable-high 261 (%31.33) / early-increase 91 (%10.92); **biyolojik replikat** yok / teknik replikat yok
- **Süre:** retrospektif kohort 7-yıllık yayılım (pre-pregnancy → 0–2y 1/3/6/8/12/18/24. ay ölçümleri → 6–7y izlem)
- **Maruziyet / müdahale:** ppBMI (sürekli, kg/m²) + WGR (2–3. trimester kilo-alım hızı) + IBW + BMI-TG (GBTM cubic 4-grup, equidistant atama); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** sürekli-regresyon (referans grup yok; trajektoride stable-average implicit); diyet kontrolü yok
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** okul-öncesi BMI (pcBMI, 6–7y sürekli) + BMI-TG + IBW (zincir-aracılık: 11 yol; Figür 2 model)
- **Ölçüm yöntemi:** IBW/boy doğum-kaydı (doktor); 0–2y hemşire ölçümü (0.1 kg / 0.1 cm) → WHO cinsiyet-yaş z → GBTM (proc traj, 2–6 grup cubic içinden 4-grup cubic seçimi); 6–7y doktor ölçümü → BMI
- **Kayıt (registry) no ve protokol uyumu:** yok, hastane-etik onayı No. 202229 (retrospektif, onam muafiyeti; K9: ön-kayıt yok, GBTM grup-sayısı model-seçimi araştırmacı-kararı — esneklik uyarısı)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan kohortu)
Hücre çalışması ise (§3.4): uygulanamaz (insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım (yol) | HAM (unadjusted, BCA %95 CI) | Ayarlı (BCA %95 CI) | Kaynak (Fig/Tab) |
|---|---|---|---|
| ppBMI → pcBMI toplam etki (Model 2) | 0.1828 [0.1051–0.2613] | **0.1965 [0.1154–0.2783]** (1 kg/m² ppBMI → +0.1965 kg/m² pcBMI) | Tab 3 |
| ppBMI → pcBMI direkt etki (IBW+BMI-TG ayarlı) | 0.1408 [0.0650–0.2182] | **0.1562 [0.0750–0.2362]** | Tab 3 |
| ppBMI → pcBMI dolaylı (IBW+BMI-TG üzerinden) | 0.0420 [0.0234–0.0658] | **0.0403 [0.0219–0.0651]** = %20.5 (0.0403/0.1965) | Tab 3 |
| ppBMI → BMI-TG toplam etki | 0.1812 [0.1082–0.2527] | **0.1827 [0.1081–0.2551]** (~5.47 kg/m² ppBMI → +1 birim TG) | Tab 3 |
| ppBMI → BMI-TG direkt etki | 0.1200 [0.0450–0.1948] | **0.1198 [0.0438–0.1960]** | Tab 3 |
| ppBMI → BMI-TG dolaylı (IBW üzerinden) | 0.0612 [0.0379–0.0870] | **0.0630 [0.0387–0.0902]** = %34.4 | Tab 3 |
| ppBMI → IBW direkt etki (WGR-aracılı model) | 0.2300 [0.1571–0.2945] | **0.2265 [0.1563–0.2921]** kg / (kg/m²) | Tab 2 |
| ppBMI → IBW dolaylı (WGR üzerinden) | −0.0110 [−0.0347–0.0002] | −0.0093 [−0.0310–0.0003] (null) | Tab 2 |
| ppBMI → IBW → BMI-TG → pcBMI (3-adım zincir) | 0.0142 [0.0081–0.0228] | **0.0139 [0.0076–0.0229]** | Tab 3 |
| ppBMI → BMI-TG → pcBMI (tek-adım) | 0.0278 [0.0109–0.0502] | **0.0264 [0.0099–0.0485]** | Tab 3 |
| ppBMI → WGR → pcBMI | −0.0096 [−0.0266–−0.0009] | −0.0083 [−0.0228–−0.0009] (marjinal/negatif, yazar-yorumsuz) | Tab 2 (Model 1) |

- **Dağılım ölçüsü:** bootstrap BCA %95 CI (anlamlılık = 0 içermeme); sürekli değişkenler ort±SD
- **Baz değer (K8):** ppBMI 20.78±2.92; WGR 0.62±0.27; IBW 3.36±0.40 kg; pcBMI 15.90±2.19 (Tablo 1); düşük-doğum-ağırlığı %1.68 (14/833)
- **Doz–yanıt (K4):** sürekli-lineer aracılık (doz basamağı yok); GBTM 4-grup equidistant atama (stable-slow/average/high + early-increase %10.9 — monoton değil, risk-kümesi)
- **Zaman seyri:** 0–2y 7 ölçüm-noktası trajektori → 6–7y outcome (hız değil, küme-yörünge)
- **Etki büyüklüğü (standardize):** toplam 0.1965'in %79.5'i direkt, %20.5'i IBW+BMI-TG-dolaylı; TG-etkisinin %34.4'ü IBW-dolaylı
- **Dropout / kayıp veri:** 4.474 → 833 (~%81 eleme; Figür 1); GBTM ≥4 ölçüm şartı seçim-filtresidir; kayıp-atfı yok
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** GBTM eğri-şekilleri supplement'te (bu kayıt etki-sayılarını Tablo 2–3'e dayandırır); Figür 2 model-şeması (sayı yok)

**AYAR MERDİVENİ (bu kayıt için):** HAM = Tablo 2–3 unadjusted sütunu → KADEME-1 = Eq1–2: maternal yaş + eğitim + GDM ; Eq3–4: + gestasyonel hafta + infant cinsiyeti + doğum şekli + ilk-6ay beslenme. Paternal BMI, detaylı SES, genetik, postnatal diyet/aktivite YOK.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** ppBMI → pcBMI toplam etkisi ayarlı-pozitif (0.1965); bunun %20.5'i IBW + 0–2y BMI-TG üzerinden taşınıyor. ppBMI → BMI-TG etkisinin %34.4'ü IBW-dolaylı. Yani 0–2y penceresi BOŞ DEĞİL — maternal etkinin taşıyıcısı. WGR-aracılığı null (bu kohortta hız-kanalı yok).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Aracılık ≠ nedensellik (GBTM grup-sayısı/ataması + 11-yol collinearity ile SE şişer — yazarlar uyarıyor). Direkt etki (%79.5) genetik/paylaşılan-çevreyle karışık; "programlama kanıtı" okunamaz. Tek-hastane 2014 kohortu; exposed yalnızca 110.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** retrospektif kohort + gözlemsellik + self-report ppBMI + GBTM model-seçimi esnekliği; tek-kademe kovaryat ayarı
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (maruziyet pre-pregnancy; ancak urban-seçim + düşük-bildirim yanlılığı mümkün)
- **İnsana çeviri mesafesi:** doğrudan insan; evren tek-hastane Chengdu 2014 (kırsal/genelleme yok; Çin BMI kesimleri not edilmemiş)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Maternal pre-pregnancy overweight/obesity significantly impacts preschool OWOB, mediated by IBW + BMI-TG (20.5%). Clarifying early-life links guides early intervention for chronic disease."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** intrauterin-programlama + "early intervention" müdahale-dili veriyi aşıyor (müdahale test edilmedi; Morgen-et-al. çelişkisi tartışmada anılıyor ama çözülmüyor)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-hastane urban seçim (%81 eleme); ppBMI öz-bildirim (obezlerde düşük-bildirim); yalnızca BMI (yağ-kütlesi/deri-kıvrımı yok); GBTM equidistant atama keyfi; WGR tanımı rate (IOM kategorisi değil)
- **İstatistik sorunları:** 11-yol collinearity (SE şişer, yazar-uyarılı); exposed n=110 (güç sınırlı); BCA/NA çift-raporlama; çoklu-yol düzeltmesi yok; complete-case
- **Finansman / çıkar çatışması (K11):** Çin CDC Maternal-İnfant Beslenme-Sağlık Projesi 2022FYH005 (veriyi geçersiz kılmaz); COI yok beyanı
- **Tekrarlanabilirlik (K10):** Zhang (0–2y seri-aracılık) + Stevens (IBW-aracılığı) + Voerman meta yön-uyumlu; Morgen (IBW-aracılığı yok) ZIT — bu kayıt Morgen'e karşı IBW-pozitif tarafta

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Zhang 2021 seri-aracılık (2y) ; Josey 2019 GWG-aracılığı %8.1 ; Stevens IBW-aracılığı ; Morgen DNBC-yol-analizi (karşı-kutup)
- **Açtığı veri açığı:** paternal + sigara + detaylı-SES ayarlı + çok-merkezli + yağ-kütlesi-sonlanımlı + sibling sabit-etkili tekrar gereksinimi
