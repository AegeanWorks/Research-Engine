# S01.22-K5b ARAMA KAYDI — Nefes-testi geçerlik zarfı (H2-üretmeyen, tekrarlanabilirlik, metan katma-değeri, eşik heterojenliği)

> TUR-286 plan §2 K5b. Tek sorgu, tekrarlanabilir, tarih-damgalı 2026-11-04. **Kural (bağlayıcı): figürler + supplementler, asla abstract.** Yazar cümleleri (abstract/discussion) VERİ sayılmaz; bu dosyada 3–6. aday satırları ön-elemedir, iddia üretmez. Hükme girecek her sayı için ayrı `2026-s01-22-*.md` Fig-kaydı (`99_SABLONLAR/calisma-kaydi.md`) gerekir.
> Şablon okundu (`99_SABLONLAR/calisma-kaydi.md`); VERİ ilkesi (Fig/Tab/supplementten sayı, abstracttan değil) bu taramaya uygulandı. Plan: `01_SORULAR/tur-286-fruktoz-malabsorpsiyon-s01-22-PLAN.md` §2-K5b (§1 Ö1–Ö5'i test eder; Ö2 en-zayıf).

## TAM SORGU (tek dize, aynen)

```
TITLE_ABS:("breath test") AND TITLE_ABS:(validity OR reproducibility OR methane OR "non-producer")
```

## ÇAĞRI

- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22breath%20test%22)%20AND%20TITLE_ABS:(validity%20OR%20reproducibility%20OR%20methane%20OR%20%22non-producer%22)%20AND%20FIRST_PDATE:[2010-01-01%20TO%202026-12-31]&format=json&pageSize=100&resultType=core`
- **Tarih:** 2026-11-04
- **Filtre:** `FIRST_PDATE:[2010-01-01 TO 2026-12-31]` (= 2010–2026; plan K5b filtresi)
- **Parametre:** `format=json&pageSize=100&resultType=core`
- **hitCount:** **286** (2026-11-04 çekimi, ilk dilim 100/286 tarandı; sıralama Europe PMC varsayılan relevance)
- **Kayıt:** `02_LITERATUR/kayitlar/2026-s01-22-K5b-test-gecerligi.md`
- **Plan:** `01_SORULAR/tur-286-fruktoz-malabsorpsiyon-s01-22-PLAN.md` §2-K5b

## SIRALAMA İLKESİ (S01.22-K5b)

Test-geçerliği zarfının 4 ayağı ayrı sütunda tutuldu, birleştirilmedi: (a) H2-üretmeyen / H2-negatif kurtarma (CH4 veya 13C katma-değeri, Fig/Tab); (b) tekrarlanabilirlik (test-retest kappa/ICC veya örnek-stabilitesi Fig/Tab); (c) metan katma-değeri (mikrobiyoloji-korelasyonu veya tanı-kurtarma fraksiyonu Fig/Tab); (d) eşik heterojenliği (kesim-değeri varyantları / konsensüs Fig/Tab). Derleme/konsensüs alta değil — eşik-tavanlaması için üste alındı; SIBO-terapi/pediatrik-Helicobacter/13C-gastrik-boşalma gibi S01.22-dışı nefes-testleri elendi. Preprint (PPR) kayıtları dışlandı (hakem-dışı). Abstract-only kayıtlar hariç (kural).

## TOP ADAYLAR (6, S01.22-K5b relevans sırasıyla; 2'si Fig-doğrulandı, 4'ü ön-eleme taslak)

| # | Çalışma (kısa) | n / tasarım (taslak; hükme girmez) | Zarf-ayağı (Fig-kaynağı doğrulanacak) | PMID / DOI / PMCID | Durum |
|---|---|---|---|---|---|
| 1 | Villanueva-Millan 2025 — H2S + CH4 vs duodenal shotgun (REIMAGINE) | n=110 duodenal aspirat + açlık tek-örnek CH4/H2S (detay §M1) | (c) metan-geçerliği + H2S-geçerliği: Methanobacteriaceae log2FC 2.94; Thermodesulfobacteriota log2FC 2.08 (Fig/Tab) | PMID 40569514 / DOI 10.1007/s10620-025-09156-y / PMCID PMC12627187 | **Fig-doğrulandı (mini-ekstraksiyon §M1)** |
| 2 | De Geyter 2021 — Laktoz H2+CH4, pediatrik (n=209) | n=209 (1–17y), 2g/kg max 50g laktoz, 15-dk 3-sa (detay §M2) | (a)+(c): H2-neg/CH4-poz kurtarma 12/209 (%5.7); H2+CH4+ 31/96 (%32.3) (Tablo1/Tablo2) | PMID 34579138 / DOI 10.3390/nu13093261 / PMCID PMC8472045 | **Fig-doğrulandı (mini-ekstraksiyon §M2)** |
| 3 | Jiménez-Castillo 2025 — Glukoz + laktuloz test-retest, sağlıklı erişkin | n=40 sağlıklı erişkin, GBT 75g + LBT 10g, 15-dk aralık, 2 hafta arayla tekrar (taslak) | (b) tekrarlanabilirlik: kappa/ICC Fig/Tab'dan doğrulanacak (taslak; bu satır hükme girmez) | PMID 40420410 / DOI 10.1111/nmo.70089 | Taslak — ayrı Fig-kaydı gerekir |
| 4 | Tang 2024 — Jejunal aspirat-kültür vs H2/CH4 nefes-testi | n=40 (<60y), 2 gün içinde LBT+GBT + jejunal aspirat-kültür (taslak) | (d)+(c): altın-standarta karşı GBT/LBT uyumu Fig/Tab'dan doğrulanacak (taslak) | PMID 37725319 / DOI 10.1007/s11845-023-03527-y | Taslak — ayrı Fig-kaydı gerekir |
| 5 | Balsiger 2024 — H2-negatiflerde 13C katma-değeri (proof-of-concept) | n=151 (laktaz-non-persistan genotip 50), 13C-laktoz + genotip altın-standart (taslak) | (a) non-producer çözümü: kümülatif 13C ROC + pik-CH4 ROC Fig/Tab'dan doğrulanacak (taslak) | PMID 38499733 / DOI 10.1007/s10620-024-08304-0 / PMCID PMC7616739 (manuscript) | Taslak — ayrı Fig-kaydı gerekir |
| 6 | Perets 2026 — İsrail ulusal konsensüs kılavuzu (H2+CH4 performans/yorum) | Multidisipliner panel, 8 toplantı, erişkin+pediatrik standart (taslak) | (d) eşik-heterojenliği tavanı: eşzamanlı H2+CH4 + standart hazırlık + CH4-yanlış-negatif tanımı Fig/Tab'dan doğrulanacak (taslak) | PMID 42434160 / DOI 10.20524/aog.2026.1082 / PMCID PMC13352189 | Taslak — ayrı Fig-kaydı gerekir (kılavuz; birincil VERİ değil, tavan) |

> 3–6. satırlar YALNIZCA önceliklendirmedir; `VERİ` sayılmaz. Yazar cümleleri (abstract) "YAZAR İDDİASI"na bile bu dosyada girilmez — ilgili Fig-kaydının bölümüdür.

### Hariç (kural gereği, kayıt açılmadı)

- Helicobacter hızlı-üreaz/13C-üre validasyonu (PMID 38968933-dışı; mide-nefesi, S01.22-dışı substrat).
- 13C-oktanoyik asit gastrik-boşalma sleeve/RYGB (PMID 41475462) + 13C-Spirulina gastrik-boşalma diyabet (PMID 39873950): gastrik-transit, H2/CH4-malabsorpsiyon değil.
- Akciğer-TB nefes-testi sistematik derleme (PMID 39841224): solunum-nefesi, GI-H2/CH4 değil.
- Preprint dilimi (DOI 10.21203/rs.3.rs-10163040/v1 glukoz-alt-tipleri; rs-8397380/v1 SIBO/IMO meta-analiz; rs-7119242/v1 laktoz-semptom): hakem-dışı → hakemli sürüm dururken alıntılanmaz.
- SIBO-antibiyotik pediyatrik-boşluk derlemesi (PMID 42787509) + JoW-palmitat hattı dışı: terapi-etkinliği, test-geçerliği değil.

---

## FİGÜR-SEVİYESİ MİNİ-EKSTRAKSİYON (yalnız top 2; abstract değil, tam-metin)

### M1 — Villanueva-Millan vd. 2025 Dig Dis Sci (PMID 40569514, PMCID PMC12627187) — Table 1 + Fig 1/2/3 + Table 2 + Fig 4 + Methods

- **Hangi Fig geçerliği tutar:** **Table 1** (duodenal H2S-üretici prevalans + breath-H2S korelasyon R/p) + **Fig 1** (0–3+ üretici birlikteliğinde H2S, N=109) + **Fig 2** (P. mirabilis N=85/24, D. widdelii 60/49, D. oligotrophicus 56/53) + **Fig 3** (üçlü-birliktelik N=39 vs yok N=16) + **Table 2** (duodenal arke prevalans + breath-CH4 R/p + M. smithii R) + **Fig 4A/B** (0–4 metanojen birlikteliğinde CH4 + IMO-yüzdesi) + **Methods** (açlık tek-örnek + çift-lümen steril aspirat + NovaSeq6000 shotgun + PlusPFP/Dragen/kraken2).
- **n:** duodenal aspirat **N=110** (kadın %64.4, yaş 56.4±15.8, BMI 26.3±6.5); H2S **N=109** (1 kayıp); IMO (CH4≥10 ppm) **22/110 (%20.0)**; H2S aralığı 0.31–3.54 ppm. Endoskopi-endikasyonu ilk-10 Suppl Table 1'de.
- **Protokol (Fig/Tab/metinden):** açlık tek-örnek foil-torba (CO2/CH4/H2S, GC Gemelli Biotech); H2 yok (tek-örnekte fermentasyon yokluğu gerekçesi Methods'ta); IMO eşiği **≥10 ppm CH4**; H2S eşiği konsensüs-YOK (analizde ≥1.5 ppm kesiti); duodenum 2. kısım ≤2 mL, DTT 1:1, −80 °C; MagAttract/KingFisher + Illumina-DNA Prep + NovaSeq 6000 S2; CLC Genomics + PlusPFP (10/9/2023 ve 9/4/2024) + kraken2; negatif-binomial GLM + Wald + FDR (bakteri FDR<0.05 güçlü, arke FDR<0.10 anlamlı).
- **Sayılar (Fig/Tab/Suppl'dan, dağılım-ölçüsü aynen):**
  - H2S-ayağı: Thermodesulfobacteriota RA **log2FC 2.08, FDR 6.61E-4** (≥1.5 vs <1.5 ppm); alfa-diversite yüksek (p=0.003); PLS-DA ayrışması D. desulfuricans/D. fairfieldii-sürümlü (Suppl Fig 3). Bireysel R: P. mirabilis **R=0.32 p=0.001** (%77.98 prevalans), D. widdelii **R=0.24 p=0.011** (%55.05), D. oligotrophicus **R=0.22 p=0.025** (%51.38), D. desulfuricans R=0.23 p=0.018, D. oralis R=0.20 p=0.033, D. indicum R=0.24 p=0.011 (Table 1 + Suppl Fig 4). Fig 2: üç türde tek-tek yüksek-H2S (p=0.002 / 0.027 / 0.041). Fig 1: ≥3 üreticide H2S yüksek (p=0.0239). Fig 3: üçlü-birliktelikte **~%50 yüksek H2S, p=0.0001** (39 vs 16).
  - CH4-ayağı: Methanobacteriaceae RA **2.94-log2 kat, p=1.29E-3, FDR 0.07** (IMO vs non-IMO); beta-diversite trend (p=0.08). M. smithii prevalans **%63.64**, **R=0.221 p=0.02**; Halarchaeum sp. CBA1220 R=0.277 p=0.003, D. mucosus R=0.19 p=0.046, H. rubrum R=0.188 p=0.049 (Table 2). Fig 4A: 2/3/4-birliktelikte CH4 yüksek (p=0.018/0.027/0.008); Fig 4B: 4-birliktelikte IMO-sıklığı yüksek (p=0.04). IMO-pozitifte CH4–konstipasyon **R=0.577 p=0.019**; IMO-negatifte P. mirabilis R=0.281 p=0.021 + D. oligotrophicus R=0.353 p=0.003 gevşek-dışkıyla korele.
  - Yolak: P. mirabilis asimilatuar-sülfat I/II/III (R=0.280/0.226/0.324) + dissimilatuar-I (R=0.286); M. smithii 'methanogenesis from H2+CO2' (R=0.197 p=0.044) + koenzim-F420 (R=0.256 p=0.008).
- **Bizim yorum (kısa, hüküm değil):** Metan katma-değeri için doğrudan Fig-malzemesi: duodenal metanojen yükü breath-CH4'ü sürüklüyor (M. smithii + 3 ortak). H2S-ayağı fruktoz-L1/L2'ye taşınmaz (farklı gaz), ama yöntem-dersi aynı: tek-eşik + tek-gaz tavanlar. Limit: açlık tek-örnek (karbonhidrat-challenge yok), H2 ölçülmedi, sağlıklı-kontrol yok, diyet-kontrolsüz — Stage-3 tam-kayıtta D3/KORELE etiketi buradan kurulur.

### M2 — De Geyter vd. 2021 Nutrients (PMID 34579138, PMCID PMC8472045) — Table 1 + Table 2 + metin-doz

- **Hangi Fig geçerliği tutar:** **Table 1** (H2×CH4 2×2: 31/12/65/101 + M/I alt-satırları) + **Table 2** (bazal/max/delta H2-CH4 ort±SD, 4 grup) + **metin** (doz + eşik + kör-semptom + korelasyon + diyet-yanıtı). **Fig yok** (tablo-ağırlıklı makale); supplement yok.
- **n:** pediatrik **N=209** (1–17y, ort 8.3±3.78, medyan 8.4; kız %56); >%90 GI-semptomlu refere kohort; SIBO/çölyak/gıda-alerji/enfeksiyon dışlanmış (transglutaminaz-IgA + spesifik-IgE + gaitada parazit).
- **Doz/protokol (Fig/Tab/metinden):** laktoz **2 g/kg max 50g / max 250 mL su**; açlık ≥6 sa (bazal-H2 <10 ppm kontrol); Rome-2009 hazırlık; 15-dk aralık 3-sa; Microlyzer DP (günlük-kalibre); eşik **H2 >20 ppm bazal-üstü**, **CH4 >10 ppm bazal-üstü**; semptom hemşire-kör (15-dk anket: karın-ağrısı/şişkinlik/diyare + baş-ağrısı/yorgunluk); ilk-1-sa yükselme yok (SIBO-paterni yok — Results).
- **Sayılar (Fig/Tab/Suppl'dan, dağılım-ölçüsü aynen):**
  - Table 1 (2×2): H2+ **96/209 (%46.0)**; CH4+ **43/209 (%20.6)**; ikisi-pozitif **31/209 (%14.8)** (H2+ içi **31/96 %32.3**); **H2-neg/CH4-poz 12/209 (%5.7)** (CH4+ içi 12/43 %27.9); yalnız-H2+ 65/209 (%31.1); ikisi-neg 101/209 (%48.3). CH4-üretici H2+ içinde zengin (ki-kare p<0.001). Alt-satır: CH4+43 içinde M/I = 3/28 (H2+CH4+) + 6/6 (H2-CH4+); H2+CH4- içinde M/I = 13/52. Yüksek-CH4 (>20 ppm) 10 çocukta 6'sı H2+; 10 çocuktan 8'i ≥8y.
  - Table 2 (ort±SD): bazal-H2 21.3±22.1 (H2+) vs 18.5±19.9 (H2−) vs 15.1±12.5 (CH4+) vs 21.2±22.8 (CH4−); max-H2 142.4±101 vs 21.2±21.4 vs 120.0±106.6 vs 59.3±80.8; delta-H2 121±95.9 vs 2.7±14.7 vs 104.6±106.5 vs 38.1±72.9; bazal-CH4 17.5±8.9 vs 18.8±12.7 vs 21.4±15.1 vs 17.2±9.3; max-CH4 26.4±13.6 vs 22.0±15.9 vs 36.4±20.8 vs 19.8±9.5; delta-CH4 8.9±8.9 vs 3.2±6.3 vs 15.0±10.7 vs 2.6±3.2.
  - Korelasyon/zaman/diyet (metin): delta-H2–delta-CH4 rho 0.358 p<0.001; delta-H2–max-CH4 rho 0.191 p=0.005; delta-CH4–max-H2 rho 0.312 p<0.001. Pik-zaman medyan H2 105 vs CH4 120 dk p=0.058 (NS); cinsiyet p=0.20, yaş p=1 (pik-zaman). Bazal-CH4–yaş rho 0.149 p=0.031; max-CH4–yaş rho 0.142 p=0.040; H2–yaş NS. Diyet: 82 laktozsuz-diyet, 56/82 4–6 hf kontrolde **53/56 semptom-azalması** (3 yanıtsızda başlangıç-CH4 16–34 ppm, 1'inde bazal-H2 >20).
- **Bizim yorum (kısa, hüküm değil):** Non-producer zarfının Fig-çapası: H2-ölçümsüz tasarımda **%5.7 yanlış-negatif tavanı** (12/209) + CH4-pozitiflerin %72'si H2-pozitifle çakışıyor (metan tek-başına değil, ek-gaz). Eşik-heterojenliği notu Discussion'da açık (CH4 1/3/5/10 ppm varyantları; H2+CH4 <18 formülü) — Perets-2026 + Balsiger-2024 ile çaprazlanmadan kesim-kararı yazılmaz. Semptom-ayrışması (H2+ %80–90 vs H2−CH4+ ~%50) S01.22-Ö3 köprüsüne taşınır ama bu dosya hüküm vermez.

## H2-ÜRETMEYENLER NOTU (ayrı; prevalansa gömülmez)

- De Geyter: H2-neg/CH4-poz **12/209 (%5.7)** — CH4-ölçümsüz tasarımda bu dilim yanlış-negatif tavanıdır (literatür-aralığı %2.5–15 ile uyumlu, Discussion).
- Villanueva: H2 ölçülmedi (tek-örnek tasarım) — H2-negatiflik bu kohortta tanımlanamaz; CH4-yükü duodenal metanojenle açıklanıyor, kolon-katkısı dışlanmadı (Discussion limit).
- Balsiger-taslak (R5): H2-negatiflerde genotip-altın-standarta karşı 13C-ROC vs CH4-ROC ayrımı Stage-3 Fig-kaydına borç; bu dosyaya sayı taşınmadı (kural).
- Kural: H2-negatiflik ayrı sütunda tutulur; prevalans-paydasından düşülmez, tavan-düzeltmesi yapılmaz (yorum Fig-kaydına aittir).

## ARAMA-SAĞLIK NOTU

- 286 hitin ilk-100'ü tarandı; S01.22-dışı substratlar (Helicobacter-üre, gastrik-boşalma-13C, TB-solunum) + terapi-etkinliği + preprint dilimi elendi (yukarıda).
- Klasik eşik-literatürü (Rome-2009 Gasbarrini; North-American-2017 Rezaie; Houben-2015 13C/CH4 retrospektif; Vernia-2003 metanojen-flora) bu sorgunun hit-listesinde sitasyon-madenciliğiyle açılır (M1/M2 kaynakçaları) — bu K5b dosyasına eklenmez, Stage-3 Fig-kayıtlarında açılır.
- Supplement kontrolü: M1 Suppl Fig 1–6 + Suppl Table 1–5 tarandı (beta-diversite, PLS-DA, tek-tür H2S panelleri, yolak-tabloları); eşik-kararını değiştiren ek-bulgu yok (detay Stage-3 tam-kayda). M2'de supplement yok (tablo-ağırlıklı).
- K5b-test-geçerliği L1-doz ve L2-semptom/alım dosyalarına KARŞITIRILMAZ (Dalga-B ayrı geçiş).

## SONUÇ (S01.22'ye geçiş; bu dosyada iddia-defterine iddia YAZILMADI)

- **Zarf var mı:** EVET-kısmi (M1 metan-geçerliği duodenal-sekansla destekli + M2 %5.7 CH4-kurtarma; tekrarlanabilirlik + altın-standart + 13C + konsensüs Stage-3'e borç).
- **Köprüye etkisi:** H2-tek-gaz tasarım S01.22'de tavanlanır (D3); fruktoz-challenge kayıtlarında CH4-ölçümsüz prevalans "malabsorpsiyon-yok" yazılamaz (plan §8 riski).
- **Sonraki:** R3/R4/R5/R6 Fig-kayıtları (`2026-s01-22-K5b-*.md`, şablondan makale-başına bir); en son ana-oturum S01.22-hükmü + VA-188 notu.
