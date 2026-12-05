# S01.16 K5b ARAMA KAYDI — NWCR / uzun-dönem koruyucu (TUR-282, Dalga-B)

`#s0116` `#dongu` `#R1` `#R3` `#G08` `#G11` `#K5b`

## ARAMA KÜNYESİ
- **Tam sorgu dizesi (tek, değiştirilmeden):**
  `TITLE_ABS:(NWCR OR "weight loss maintainer") AND TITLE_ABS:(regain OR relapse OR "long-term")`
- **Tarih damgası:** 2026-11-04
- **Filtre:** `FIRST_PDATE:[2015-01-01 TO 2026-12-31]` (2015–2026)
- **Veritabanı + uç:** Europe PMC REST `search?query=...&format=json&pageSize=25&resultType=core`
- **hitCount:** **6** (resultType=core; filtreli sorgunun gerçek sayısı; ilk 25 istendi, 6 döndü — tamamı tarandı)
- **Dondurulan:** 6/6 tarandı; aşağıda S01.16-relevansa göre 6 aday listelendi (lapse/yapışma vs fizyoloji ayrımı öncelikli)
- **Kaydeden:** K5b arama ajanı · Plan: `01_SORULAR/tur-282-dongu-bitisi-r1-r3-PLAN.md` (K5b satırı; Dalga-B ayrı geçiş, adversarial brifingli)
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md` ilkeleri uygulandı (VERİ sayıları ayrı, YAZAR İDDİASI ayrı, K1)
- **Kural (bağlayıcı):** figürler + supplementler kanıt sayılır, abstract asla kanıt sayılmaz. TOP-1 tam-metin Fig/Tab doğrulamalıdır (PMC5066638 fullTextXML). TOP-2 abstract-seviyesi ON-NOTtur; figür doğrulaması yapılmadan iddia üretmez. **Lapse/yapışma (ID, öz-izlem, delay-discounting)** ile **fizyoloji (uyku/kronotip, RMR/adaptasyon)** ayrı cümlelerde tutuldu, tek cümlede eşitlenmedi. **Grup ortalaması bireysel bitiş-nedeni kanıtı değildir.**

## ADAY LİSTESİ (6; S01.16-relevans sırasıyla)

| # | Yıl · İlk yazar · Dergi | Başlık (kısaltılmış) | PMID / DOI | Neden alındı / not |
|---|---|---|---|---|
| 1 | 2016 · Lillis · Obes Sci Pract | Internal disinhibition predicts 5-year weight regain in the NWCR | PMID 27812382 / DOI 10.1002/osp4.22 / PMCID PMC5066638 (OA) | K5b çekirdeği. n=5320 NWCR, 5-yıl izlem. Lapse/yapışma kutbu: internal disinhibition (ID) bazal + prospektif regain yordayıcısı; ED yalnızca ID-yüksekken etkileşim. Fizyoloji (RMR/hormon) ölçümü YOK → R1-lehine aday. Aşağıda mini-çıkarım (TOP-1, Fig/Tab doğrulamalı). |
| 2 | 2025 · Goldstein · J Technol Behav Sci | Differences in Self-Monitoring Technology Use … Maintaining vs Regaining | PMID 40950752 / DOI 10.1007/s41347-024-00448-0 / PMCID PMC12425467 | Sürdüren vs geri-alan AYNI NWCR kohortunda (n=794; regain ≥2.3 kg %40.8). Yapışma-kutbu: teknoloji-kullanımı + izlem-bırakma-duyguları (suçluluk/vazgeçme). Stage-3 Fig/Tab borcu var. Aşağıda mini-çıkarım (TOP-2, ON-NOT). |
| 3 | 2018 · Bickel · J Behav Med | Self-control as measured by delay discounting is greater among successful weight losers than controls | PMID 29766471 / DOI 10.1007/s10865-018-9936-5 / PMCID PMC6237669 | Öz-kontrol trait: NWCR (N=757; non-obez 605 + obez 152) vs MTurk kontrol (N=443). Delay-discounting düşük → lapse-eşiği hipotezi. Kesitsel (nedensellik yok); R1/R2-lehine arka-plan. |
| 4 | 2026 · Hidén · Obes Sci Pract | Behavioral Factors Associated With ≥15% Versus <5% Weight Loss in Severe Obesity | PMID 42750977 / DOI 10.1002/osp4.70196 | NWCR-stratejilerinin klinik izdüşümü (BMI≥35, retrospektif, 6+12 ay). ≥%15 kayıpta azalmış alım + az yağ/şeker + düzenli aktivite daha sık (p<0.03). Koruyucu-izlem değil kayıp-başarısı; fizyoloji ayrımı YOK. |
| 5 | 2016 · Ross · J Behav Med | Successful weight loss maintenance associated with morning chronotype and better sleep quality | PMID 26660638 / DOI 10.1007/s10865-015-9704-8 / PMCID PMC4854772 | Fizyoloji/davranış-arası: NWCR (n=690) vs müdahale-kohortu (n=75). Sabahçıl-tip + iyi uyku sürdürende fazla. Uyku fizyolojisi R3'e aday ama kesitsel + küçük-kontrol; lapse-ayrımı YOK. |
| 6 | 2024 · Panza · Ann Behav Med | Sexual Minority Women Report Higher Weight Stigma … in the NWCR | PMID 38990532 / DOI 10.1093/abm/kaae042 / PMCID PMC11305126 | Damga-içselleştirme (n=64+64 eşleşmiş). Regain-yordama YOK, lapse/fizyoloji ayrımına malzeme değil; S01.16 dışı, yalnızca NWCR-örneklem heterojenlik notu. Hariç-tutulmadı ama en alt rank. |

> Not: Bu sorgu başlık+özet taradığı için NWCR-geçen klinik retrospektifi (Hidén) de yakaladı; başlık-ızgara dışı Look-AHEAD/Biggest-Loser bu dosyada ÇALIŞTIRILMADI (L1'de kayıtlı). Preprint/derleme yok; 6 kaydın tamamı hakemli makale. Abstract-only kayıt hariç tutma kuralı burada işlemedi (6/6 tam-künyeli).

---

## FİGÜR-SEVİYESİ MİNİ-EKSTRAKSİYON (yalnız top 2; abstract kanıt değildir)

### M1. R1 — Lillis vd. 2016 (PMID 27812382, DOI 10.1002/osp4.22, PMC5066638) — Tablo 1 + metin-katsayılar + Fig 1 [TAM-METİN DOĞRULAMALI]

- **Lapse/fizyoloji verisini tutan yer:** **Tablo 1** (5-yılda %kilo-koruma + ID/ED ort±SD, n/yıl) + **metin** (linear mixed-model katsayılar) + **Fig 1** (ID×ED etkileşim: yüksek-ID'de yüksek-ED ile daha fazla regain).
- **n:** NWCR cerrahisiz 5320 (girişte ≥13.6 kg kayıp, ≥1 yıl koruma); yıl-1 %84, yıl-2 %77, yıl-3 %68, yıl-4 %50, yıl-5 %48 (yıl-5 n=2577); prospektif analiz n=4853 (%91.2). Kayıp-veri ML ile (en az 1 izlemi olan dahil). Örneklem %75 kadın, %95 beyaz, yaş 47.0±12.2, giriş BMI 25.07±4.5.
- **Sayılar (Tablo 1, ort±SD — tam-metin XML'den):**
  - %kilo-koruma (lifetime-maks'a göre): bazal 30.2±9.2 (32.7±16.8 kg, 5.2±6.9 yıl korumuş) → 1-yıl 28.2±10.0 → 2-yıl 26.5±10.5 → 3-yıl 25.4±10.9 → 4-yıl 24.3±11.4 → 5-yıl 23.6±11.5. Ortalama regain ≈1.6 kg/yıl (p<0.001).
  - ID: 2.7±2.2 → 1-yıl 2.8±2.4 → 3-yıl 2.9±2.5 → 5-yıl 3.1±2.4 (artış p<0.001). ED: 2.4±1.7 → 1-yıl 2.4±1.7 → 3-yıl 2.5±1.7 → 5-yıl 2.6±1.7 (artış p<0.001).
  - Bazal-yordayıcı: ID katsayı −0.36 (SE 0.05, t=7.132, p<0.001); ED −0.26 (SE 0.06, t=4.105, p<0.001); eğimde (hız) yalnızca ID anlamlı −0.10 (SE 0.02, t=4.781, p<0.001), ED eğim 0.02 (SE 0.03, t=0.676, p=0.499); ID×ED p=0.060 (ns).
  - Prospektif (ID/ED t → kilo t+1): ID −0.27 (SE 0.06, t=2.963, p=0.003); ED −0.03 (SE 0.05, t=0.741, p=0.459); ID×ED −0.05 (SE 0.01, t=3.842, p<0.001) — Fig 1.
- **Dağılım ölçüsü:** ort±SD (SEM değil); bireysel waterfall yok → bireysel bitiş-nedeni dağılımı çıkarılamaz (grup-ortalama tuzağı, plan §6).
- **S01.16 hükmü (ön, kayıtsız):** Lapse/yapışma-lehine en güçlü K5b çekirdeği: ID hem düzey hem hız yordar, ED tek-başına hız yordamaz. **Fizyoloji tarafı bu makalede YOK** (RMR/hormon/organ ölçülmedi, alım-kaydı EI-alt-ölçeğiyle dolaylı) → R3-aleyhine değil, R3-sessiz. Ö4 (≥1 bırakma-bitimli döngü) lehine grup-ortalama malzeme verir ama alım-sabit plato belgesi vermez.
- **Borc:** supplement yok (brief-report); Fig 1 eğim-değerleri hücre-okuma + 5-yıl-tamamlayıcı (n=2574) vs bırakıcı farkı Stage-3'te; iddia-defterine bu dosyadan iddia YAZILMADI.

### M2. R2 — Goldstein vd. 2025 (PMID 40950752, DOI 10.1007/s41347-024-00448-0) [ABSTRACT-SEVİYESİ ON-NOT; FİGÜR DOĞRULAMASI YOK]

- **Tasarım (abstracttan, kanıt değil):** NWCR'e çevrimiçi anket; davet 1000 → yanıt 794. Son 1-yılda ≥2.3 kg (5 lb) alan "regain" (%40.8) vs almayan "maintain" (%59.2). Çoğunluk kadın/beyaz/orta-yaş.
- **İntake/yapışma tarafı (ON-NOT sayılar, Fig borcu):** regain grubu kilo (p<.01) ve diyet (p<.01) için teknolojiyi kâğıda tercih; egzersizde fark yok (p=.23). Giyilebilir-ilgi/en-değerli-özellik/engel farkı yok.
- **Duygu tarafı (ON-NOT):** regain grubunda izlemde suçluluk/vazgeçme/beden-algısı/kaygı daha yüksek (p<.001); bu duygularla bırakma veya sağlıksız-kontrol oranları grup-arası farksız.
- **Grup-ortalama uyarısı:** %40.8-regain kesiti anlık-sınıf; bireysel bitiş-nedeni (alım-sabit plato vs izlem-bırakma) dağılımı anket-kesitinden çıkarılamaz; supplement anket + Fig akış-şeması gerekir.
- **Borc:** tam-metin Fig (akış) + Tab (grup-n, izlem-sıklığı/teknoloji-türü, dağılımlar ±SD) + supplement (anket-maddeleri, kayıp-veri). Europe PMC fullTextXML bu PMCID'de 500 döndü (erişim borcu). Bu satır iddia üretmez.

## SONUÇ (S01.16'ya geçiş, arama-seviyesi, iddia değil)
- **Lapse/yapışma yordayıcı var mı:** EVET (arama-seviyesi) — ID 5-yıl hız yordar (M1 Fig/Tab'lı), öz-izlem-duyguları regain ile birlikte (M2 ON-NOT), delay-discounting trait farkı (R3 kaydı) aynı yöne bakar.
- **Fizyoloji yordayıcı ayrıştı mı:** HAYIR — bu sorguda RMR/adaptif-termogenez/hormon/organ ölçen NWCR-koruyucu kaydı YOK; tek fizyoloji-adayı uyku/kronotip (kesitsel, R5). Lapse-vs-fizyoloji ayrışması bu demette KURULAMADI; fizyoloji tarafı L1-R1/R6/R7/R10 + Hall-modeline borç.
- **Bitiş-nedeni fenotipi:** YOK — alım-sabit ≥2-hafta plato + tartı belgesi hiçbir kayıtta başlık-özette yok; M1'de alım EI-alt-ölçeğiyle vekil, M2'de kesitsel. Ö1 falsifikatörü tetiklenmedi; Ö4-lehine grup-ortalama sinyal var ama bireysel-dağılım VA.
- **Sonraki:** M1 Tab-katsayıları Stage-3 kayıt-açmaya uygun (şablonla tek-kayıt); M2 tam-metin Fig/Tab borcu kapatılmadan kayda dönüşmez; K5-aleyhte + L2/L3 ile birleştirme ana-oturumda; G11-kronoloji eşleşmesi bu dosyada YOK.
- **VA notu:** VA-197 (bitiş-nedeni-fenotipli döngü kohortu) sürer; ID-eşik-kesimi + izlem-bırakma-tarihi + alım-sabit plato üçlüsünü aynı kohortta ölçen kayıt bu sorguda bulunamadı.

## TEKRAR-ÜRETİM
```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(NWCR OR "weight loss maintainer")
         AND TITLE_ABS:(regain OR relapse OR "long-term")
         AND FIRST_PDATE:[2015-01-01 TO 2026-12-31]
  &format=json&pageSize=25&resultType=core
# hitCount=6 (2026-11-04)
# TOP-1 fullText: GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5066638/fullTextXML (Tab 1 + katsayılar + Fig 1 doğrulandı)
```
