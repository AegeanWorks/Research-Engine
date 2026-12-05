# T428 VA-186 — TRİKLOSAN-KOHORT-ÜÇLÜSÜ (prospektif + kesitsel + kız-çocuk) + DOZ-YANIT (Figür Düzeyinde)

> T428 tek-görev kaydı. Şablon: `99_SABLONLAR/calisma-kaydi.md`. Kural: Figür+supplement, asla abstract (abstracttan sayı alınmadı, abstract cümlesi VERİ'ye girmedi). Ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'a dokunulmadı. Omurga yeniden okunmadı; aynı Fig'e ikinci iddia yazılmadı.
> Kapsam: triklosan-kohort-üçlüsü (A-prospektif + B-kesitsel + C-kız-çocuk) + paraben-metabolit-heterojenitesi + doz-yanıt Fig düzeyi + aleyhte-veri.
> Analit: triklosan (TCS) + parabenler (MP/PP/EP/BP, toplam-paraben).

---

## KÜNYE
- **Başlık:** Triklosan-kohort-üçlüsü: (A) Kalloo-HOME prenatal/erken-çocukluk→8y adipozite + (B) Yu-NHANES 2007-2012 kesitsel fenol-obezite + (C) Deierlein-BCERP kız-çocuk 6-8y→7-15y fenol-adipozite — doz-yanıt Fig düzeyi
- **Yazarlar / yıl / dergi:**
  - (A-prospektif) Kalloo G ve ark. / 2018 / Environ Health 17:24 — HOME Cincinnati doğum kohortu
  - (B-kesitsel) Yu T ve ark. / 2024 / Lipids Health Dis 23:126 — NHANES 2007-2012 yetişkin
  - (C-kız-çocuk) Deierlein AL ve ark. / 2017 / Am J Epidemiol 186(5):581-592 — BCERP kız puberte kohortu (Mount Sinai + Cincinnati + Kaiser)
- **DOI / PMID:**
  - (A) 10.1186/s12940-018-0366-1 / PMID 29506550 / PMCID PMC5838861
  - (B) 10.1186/s12944-024-02113-0 / PMID 38685082 / PMCID PMC11057097
  - (C) 10.1093/aje/kwx136 / PMID 28525533 / PMCID PMC5600702
- **Tam metne erişildi mi:** evet / evet / evet (A: PMC tam-metin Tab1-Tab3+Fig1+S1-S4; B: PMC tam-metin Tab1-Tab3+Fig1-Fig4+S1; C: PMC tam-metin Tab1-Tab4+Fig1+Web Tab1-7; üçünde de abstract cümlesi VERİ'ye alınmadı)
- **Supplement okundu mu:** evet (A: Tab S1 örnek-kayıp + S2-S4 duyarlılık/DAG/kreatinin; B: Tab S1 PIP/ağırlık + S4 abdominal-mediation + Fig S1 korelasyon; C: Web Tab1 paraben/BP-3-null + Web Tab2-4 BPA/daidzein/genistein + Web Tab6 normal-kilo-null + Web Tab7 kombine)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T428 VA-186 worker
- **Geri çekilme notu:** Europe PMC 2026-11-06 izi: (A) `ppublish`, retraction bayrağı YOK; (B) YOK; (C) YOK
- **Arama izi:** Europe PMC REST `TITLE_ABS:triclosan AND TITLE_ABS:obesity` (Hit 46) + `TITLE_ABS:triclosan AND TITLE_ABS:(BMI OR adiposity)` (Hit 58) + `TITLE_ABS:triclosan AND TITLE_ABS:(NHANES OR cross-sectional)` (Hit 100); Fig/Tab düzeyi yalnızca tam-metinden alındı

## SINIFLANDIRMA
- **D kodu:** D3 (prospektif doğum-kohortu + kesitsel-ulusal + kız-çocuk-boyuna üçlüsü; prenatal-pencere + eşzamanlı-pencere + 6-8y-bazal→ergen-penceresi)
- **E kodu:** E1 (çevresel doz; maternal/çocuk/yetişkin spot-idrar µg/L-ng/mL, kreatinin-ayarlı) · **Gerekçe:** kullanılan doz = kohort-içi gözlenen idrar dağılımı (arka-plan çevresel; A-prenatal medyan 15 ng/mL, B-yetişkin kuartil, C-kız tertil medyan 3.7/15/86 µg/g-kreatinin) ; insanda ölçülen aralık = aynı matriks (gebe/çocuk/yetişkin spot-idrar, NHANES genel-popülasyon) ; oran = ~1 kat (matriks-içi; mesleki-yüksek-doz YOK)
- **İlgili katman(lar):** L1 (popülasyon epidemiyolojisi) + L3 (kohort izlem) + L9 (gelişimsel programlama, prenatal/çocuk-penceresi)
- **İlgili hipotez kartı/kartları:** H12 (triklosan/paraben)
- **Rakip model bağlantısı:** M-OBS (gözlemsel çevresel model)

## TASARIM
- **Model sistemi:** (insan; üç kohort)
  - (A) HOME: Cincinnati gebe (2003-2006 kayıt, 16+26 hf idrar) + çocuk 1-5y yıllık + 8y; kız %55 / erkek %45
  - (B) NHANES 2007-2012: ABD temsilî ≥20y yetişkin; erkek %51.4 / kadın %48.6 (non-obez %53.5 erkek)
  - (C) BCERP: 6-8y kız (Mount Sinai siyah/Hispanik + Cincinnati + Kaiser); bazal ≥85p fazla-kilo %31.8 (322/1017)
- **n:** toplam 220+1894+1017 = 3131 analiz (A: prenatal 220 / 1-5y 212 / 8y 218; kız 121/118/119, erkek 99/94/99; birlikte-ayarlı 210, kız 116/erkek 94; B: 1894 [non-obez 1188 / genel-obez 706; abdominal 1083/811]; C: 1017 [trik 1005 / DCP 1017 / enterolakton 995; fazla-kilo 322]) ; **grup başına** A-sürekli (log10), B-kuartil ~473/grup, C-tertil ~335/grup ; **biyolojik replikat** 220 / 1894 / 1017 ; teknik replikat yok
- **Süre:**
  - (A) gebelik 16+26 hf → 8y (2003-2014; ~8y izlem)
  - (B) kesitsel (tek-zamanlı idrar + antropometri; 2007-2012 havuzu; izlem YOK)
  - (C) bazal 6-8y (2004-2007) → 7-15y tekrarlı (2015 kapanış; medyan 9 ölçüm/kız, aralık 3-15; ~8y izlem)
- **Maruziyet / müdahale:** (A) total-trik (serbest+konjuge) 16+26 hf ort + 1-5y ort + 8y spot; online-SPE-HPLC-izotop-MS/MS; LOD 2.3 ng/mL (prenatal+1-5y) / 1.0 (8y); kreatinin-standart (µg/g) + log10; (B) tek-spot TCS + BP-3 + MP + PP (EP/BP düşük-saptanma dışı); NHANES-MS; LOD/√2; kreatinin-kovaryet; (C) bazal spot 10 fenol (trik + metil/etil/propil-paraben-toplamı + BP-3 + BPA + 2,5-DCP + enterolakton + genistein + daidzein); CDC-MS; LOD/√2; kreatinin-ayarlı (µg/g); tertil
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırma (A-sürekli-10kat + birlikte-ayarlı; B-Q1-ref + WQS/BKMR; C-düşük-tertil-ref + yaş-trend); plasebo YOK (gözlemsel)
- **Randomizasyon:** yok / **Körleme:** katılımcı — / uygulayıcı — (antropometri kör: A-evet kör, B-NHANES kör, C-eğitimli kör protokol) / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** (A) 8y BMIZ + bel-çevresi + %yağ (çoklu-sonlanım şerhli); (B) genel-obezite (BMI≥30) + abdominal-obezite (E≥88/K≥102 cm); (C) BMI + bel + %yağ 7→15y trajektori (karma-model öngörü-farkı)
- **Ölçüm yöntemi:** eğitimli-personel tartı/stadiyometre/bel (triplike-ort) + BIA (A: Tanita-çocuk; C: Tanita) + CDC-z-skoru (A) / NHANES-protokolü (B); idrar SPE-HPLC-MS/MS (CDC); lineer-miks / lojistik / WQS / BKMR / paralel-mediation
- **Kayıt (registry) no ve protokol uyumu:** HOME kohort-protokolü + NHANES temsilî-örneklem protokolü + BCERP puberte-kohort protokolü; triklosan-obezite hipotezi sonradan-eklenmiş gözlemsel analiz (K9 ikincil-hipotez bayrağı; sonlanım-kayması değerlendirilemedi-açık)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanmaz (insan kohort üçlüsü)
Hücre çalışması ise (§3.4): uygulanmaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

Yalnızca tam-metin Tablo/Figür+supplementten (abstract kullanılmadı):

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (maruz) | Mutlak fark | % fark / OR | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (A) 8y BMIZ, 10-kat prenatal | referans (sürekli) | β -0.03 | -0.03 z | — | %95 GA -0.24,0.19, NS | A-Tab2 |
| (A) 8y BMIZ, 10-kat 1-5y-ort | referans | β +0.05 | +0.05 z | — | -0.27,0.37, NS | A-Tab2 |
| (A) 8y BMIZ, 10-kat 8y-eşzamanlı | referans | β -0.05 | -0.05 z | — | -0.23,0.13, NS | A-Tab2 |
| (A) BMIZ kız-prenatal / erkek-prenatal | ref (cinsiyet-tabakalı) | kız -0.12 / erkek +0.07 | -0.12/+0.07 | — | kız -0.40,0.16 / erkek -0.24,0.38; int p=0.37 | A-Tab2 |
| (A) BMIZ kız-birlikte-ayarlı prenatal | ref | β -0.13 | -0.13 z | — | -0.42,0.15, NS | A-Tab3 |
| (A) WC, 10-kat prenatal | referans | β -1.3 cm | -1.3 cm | — | -3.3,0.6, NS | A-Tab2 |
| (A) WC, 10-kat 1-5y / 8y | referans | +0.4 / -0.5 cm | +0.4/-0.5 | — | -2.4,3.3 / -2.1,1.2, NS | A-Tab2 |
| (A) WC kız-prenatal-birlikte-ayarlı | ref | β -1.7 cm | -1.7 cm | — | -4.2,0.7, NS | A-Tab3 |
| (A) %BF, 10-kat prenatal / 1-5y / 8y | referans | -0.8 / +0.4 / 0.0 pp | -0.8/+0.4/0.0 | — | -2.2,0.6 / -1.7,2.4 / -1.2,1.2, NS | A-Tab2 |
| (A) %BF kız-prenatal-birlikte-ayarlı | ref | β -0.6 (-0.7 Tab3) | -0.6 pp | — | -2.6,1.3 (-2.7,1.3 Tab3), NS | A-Tab2/Tab3 |
| (B) genel-obez TCS Q2/Q3/Q4 vs Q1 | Q1 ref | OR 1.011 / 1.000 / 1.041 | — | +%1/%0/+%4 odds | 0.76-1.35 / 0.74-1.34 / 0.78-1.40, p=0.798 NS | B-Tab2 |
| (B) abdominal-obez TCS Q2/Q3/Q4 | Q1 ref | OR 0.976 / 0.937 / 0.937 | — | -%2/-%6/-%6 | 0.73-1.31 / 0.70-1.26 / 0.70-1.26, p=0.642 NS | B-Tab2 |
| (B) genel-obez MP Q2/Q3/Q4 | Q1 ref | OR 0.611 / 0.627 / 0.618 | — | -%39/-%37/-%38 | 0.46-0.82 / 0.46-0.85 / 0.45-0.85, p=0.004 | B-Tab2 |
| (B) genel-obez PP Q2/Q3/Q4 | Q1 ref | OR 0.693 / 0.627 / 0.544 | — | -%31/-%37/-%46 | 0.52-0.93 / 0.46-0.86 / 0.39-0.75, p<0.001 | B-Tab2 |
| (B) genel-obez BP-3 Q2/Q3/Q4 | Q1 ref | OR 1.173 / 0.911 / 0.658 | — | +%17/-%9/-%34 | 0.88-1.56 / 0.68-1.22 / 0.48-0.90, p<0.001 | B-Tab2 |
| (B) WQS-karışım genel / abdominal | ref (indeks) | OR 0.770 / 0.781 | — | -%23/-%22 | 0.644-0.919 p=0.004 / 0.658-0.928 p=0.004 | B-Metin+S1+Fig2 |
| (B) WQS-ağırlık BP-3/MP/PP/TCS | — | %41.62 / %39.24 / %11.53 / %7.61 | — | — | sıralı-k atkı (TCS-en-küçük) | B-Fig2 |
| (B) BKMR-karışım ≥30.p | medyan ref | negatif-ortak-etki (eşik-üstü anlamlı) | — | — | %95 CI medyandan-ayrık (Fig3A-B) | B-Fig3 |
| (B) BKMR-tekil MP/PP negatif, BP-3 ters-U, TCS düz | medyan ref | MP/PP-negatif / BP-3-ters-U / TCS-~0 | — | — | eğri (Fig3C-D) | B-Fig3 |
| (B) mediation HDL: BP-3/TCS/MP/PP | — | %34 / %44 / %29 / %27 | — | — | hepsi p<0.05 | B-Metin+S1 |
| (C) fazla-kilo-kız trik BMI Y-H vs D (7y→15y) | düşük ref (tertil) | +0.46 → +1.97 | +0.46→+1.97 z-farkı | — | 7y -0.29,1.21 / 15y 0.50,3.45 (ara-yıllar monoton-artan) | C-Tab4 |
| (C) fazla-kilo-kız WC Y-H vs D | düşük ref | +0.85 → +4.43 cm | +0.85→+4.43 | — | 7y -1.19,2.88 / 15y 0.81,8.04 | C-Tab4 |
| (C) fazla-kilo-kız %BF Y-H vs D | düşük ref | +1.16 → +3.12 pp | +1.16→+3.12 | — | 7y -0.46,2.78 / 15y 1.17,5.07 | C-Tab4 |
| (C) normal-kilo-kız trik BMI/WC/%BF | düşük ref | ~0 (null) | ~0 | — | NS (Web Tab6 + Fig1-gri) | C-WebTab6+Fig1 |
| (C) toplam-paraben BMI/WC/%BF | düşük ref | null | ~0 | — | NS (Web Tab1) | C-WebTab1 |
| (C) 2,5-DCP Y-H vs D BMI (pozitif-kontrol) | düşük ref | +0.82 (9y) → +1.57 (13y) | +0.82→+1.57 | — | 9y 0.20,1.44 / 13y 0.74,2.40 | C-Tab3 |
| (C) enterolakton Y-H vs D BMI (ters-kontrol) | düşük ref | -0.76 (7y) → -1.85 (13y) | -0.76→-1.85 | — | 7y -1.28,-0.25 / 13y -2.58,-1.12 | C-Tab2 |
| (Destek-maruziyet) A-GM prenatal/1-5y/8y | — | 17 / 11 / 12 ng/mL (medyan 15/9.0/10) | — | — | aralık <2.3-853 / <2.3-515 / <1.0-1610; ICC 0.51 / 0.29 | A-Tab1+Fig1+Metin |
| (Destek-maruziyet) B-saptanma MP/BP-3/PP/TCS | — | %99.3 / %97.3 / %93.9 / %76.4 (EP %46.5/BP %36.7 dışlandı) | — | — | korelasyon MP-PP r=0.83, BP-3-PP r=0.29, TCS-BP-3/PP r=0.18 | B-Metin+FigS1 |
| (Destek-maruziyet) C-tertil-medyan trik D/O/Y | — | 3.7 / 15 / 86 µg/g-kreatinin | — | — | GM site: Sinai 15.8 / Cinci 29.1 / Kaiser 13.1; ICC trik 0.27 | C-Tab1+Tab4-notu |
| (Aleyhte) Han-2021 Çin-okul trik+TCC obezite (yön-notu) | — | pozitif-yön | — | — | Fig açılmadı (kapalı tam-metin; sayı VERİ sayılmadı) | Han-Metin (yön-notu) |
| (Aleyhte) Lankester-NHANES saptanabilir-trik→yüksek-BMI vs Li-NHANES-ters (aynı-veri-ters-yön) | — | + / - (çelişkili) | — | — | Fig açılmadı (Kalloo-Tartışma alıntısı; sayı VERİ sayılmadı) | Kalloo-Disc (yön-notu) |

- **Dağılım ölçüsü:** adj-β ±%95 GA + adj-OR ±%95 GA (üçünde de SEM değil). Ham SD: (A) 8y-BMIZ 0.36±1.01, %26 ≥85p; (B) Tab1 yaş/BMI-ort±SD + %37.3 genel-obez; (C) Tab1 GM±GSD + trajektori-öngörü ±GA.
- **Baz değer (baseline) ve mutlak ölçek (K8):** (A) baz Tab1: prenatal-GM 17 ng/mL, 8y-BMIZ 0.36±1.01, ≥85p %26; mutlak β'lar küçük-sıfır (-0.13 z ~1/8 SD; -1.7 cm; -0.6 pp). (B) baz Tab1: obez %37.3 (706/1894), abdominal %57.2 (1083/1894); mutlak Q4-farkı TCS ~0 (OR 1.04), MP/PP -%38/-%46 odds (OR 0.62/0.54). (C) baz Tab1: 6-8y kız, ≥85p %31.8; mutlak fazla-kilo-trik +1.97 BMI-farkı (15y) / +4.43 cm / +3.12 pp (küçük-orta, alt-sınır 0.50/0.81/1.17'de kırılgan). OR'lar baz üstüne görece-odds; Q1/düşük-ref mutlakları Tab1'de.
- **Doz–yanıt (K4):** kaç doz seviyesi (A) sürekli-log10 + birlikte-üçlü (eğri-spline); (B) sürekli-log + Q1-Q4 + WQS-kuartil + BKMR-persentil; (C) D/O/Y-tertil + yaş-trend · monotonik mi (A) lineer-null (spline non-lineerlik p≥0.12, eğim ~0); (B) TCS-DÜZ-NULL (1.01→1.00→1.04, p=0.798) vs MP/PP-EŞİK-PLATO (Q2'de -%39/-%31 düşüş sonra plato Q2=Q3=Q4) vs BP-3-TERS-U (1.17→0.91→0.66); (C) TÜM-ÖRNEK-NONMONOTONİK (O>D=Y, fazla-kilo-etkileşimi) + FAZLA-KİLO-İÇİ-MONOTONİK-POZİTİF (Y>O>D, 8y→15y büyüyen-merdiven) + NORMAL-KİLO-DÜZ-NULL · eğrinin şekli lineer-değil (A-spline-düz + B-BKMR-ters-U/düz + C-Fig1-siyah-merdiven/gr i-düz)
- **Zaman seyri:** (A) prenatal→8y + 1-5y→8y + eşzamanlı hepsi-null (zaman-sırası YOK); (B) zaman-sırası YOK (tek-zamanlı). (C) bazal-6-8y→7-15y sürer (fark 7y'de ~0.5/0.9/1.2 → 15y'de ~2.0/4.4/3.1 büyür; 12-13y plato genel-örnekte, fazla-kilo-trikte plato YOK-artar).
- **Etki büyüklüğü (standardize):** (A) sıfır-küçük (10-kat -0.13 z ~1/8 SD; -1.7 cm ~1/5 SD; GA-sıfırı-kapsar). (B) TCS-sıfır (OR 1.04); MP/PP-orta-ters (OR 0.62/0.54, baz %37 üstüne -%15-20 mutlak-karşılık); WQS -%23. (C) fazla-kilo-trik küçük-orta (15y +1.97 BMI ~1/2 SD-bandı; GA-geniş 0.50-3.45); normal-kilo-sıfır; toplam-paraben-sıfır.
- **Dropout / kayıp veri:** (A) 389 canlı-doğum→220 prenatal-analiz (%43 kayıp; 8y-dönüş %57; IPW/duyarlılık-benzer) + 1-5y-eksik-örnek (Tab S1 1-5-örnek-sayısı); (B) NHANES-ağırlıklı complete-case 1894 (eksik-kovaryet/kreatinin/kolesterol-dışı; duyarlılık-benzer) · (C) 1239 kayıt→1017 analiz (%18 kayıp; ≥3-ölçüm-şartı; medyan 9 ölçüm) · ITT/per-protocol N/A (gözlemsel).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A-Fig1 trik-dağılım boxplot (medyan-kırılımlar Tab1 ile aynı, ek-sayı yok); B-Fig2 WQS-ağırlık-barları (sayılar Metin+S1 ile aynı: TCS %7.61-en-küçük); B-Fig3 BKMR-ortak-etki-eğrisi (≥30p-anlamlılık-eşiği Tab-dışı-eşik, sayı Tab S1'de); B-Fig4 mediation-ok-şeması (yüzdeler Tab3 ile aynı); C-Fig1 trik-trajektori-merdiveni (siyah-fazla-kilo-artan / gri-normal-düz; sayılar Tab4+WebTab6 ile aynı).
- **Taranan ama dosyaya girmeyen (arama-izi):** Yu-tartışma-kolesterol-alt-tipleri (TG/LDL-null-detay Tab S1-yön-notu); Colombini-SEPAGES 2025 3y-yağ (fenol/paraben/fitalat, kapalı-tam-metin-yön-notu); Chen-2022 tekrarlı-çocukluk-trik-7y-büyüme (yön-notu); Hu-2022 7y-kuzey-Çin-trik (yön-notu); Buckley-prenatal-null + Philippat-erkek-null + MIREC-benzeri (yön-notu, Fig-açılmadı).
- **Metabolit-heterojenite özeti (Fig-sayılarıyla):** tutarlı-T flat-NULL: TCS (A'da prenatal/1-5y/8y hepsi-null: -0.03/+0.05/-0.05 + kız -0.12/-0.13; B'de Q4 OR 1.041 [0.78-1.40] p=0.798 + WC 0.937 NS + WQS-ağırlık %7.61-en-küçük + BKMR-düz; C'de tüm-örnek-nonmonotonik + normal-kilo-null). Ters-negatif: MP (B'de Q4 0.618 [0.45-0.85]) + PP (B'de Q4 0.544 [0.39-0.75]) + BP-3 (B'de Q4 0.658 [0.48-0.90] + ters-U) vs C'de toplam-paraben (metil+etil+propil) NULL + BP-3 NULL (Web Tab1) — aynı-analit (paraben) kohort-arası ters (B-ters-negatif / C-null). Pozitif-kontrol-ayrışması: 2,5-DCP (C'de +1.57 z-farkı-pozitif) + enterolakton (C'de -1.85-ters) vs trik/paraben — fenol-sınıfı-içi yön-ayrışması. Yön-karşıtlığı: C-fazla-kilo-trik-pozitif (+1.97) vs A-kız-prenatal-trik-ters (-0.13) vs B-yetişkin-trik-null (1.04) — aynı-analitte pencere/alt-grup-arası ters; SEPAGES-karışım-yön-notu tavan-dışı.
- **Harley-tavanı (TEKRAR-TAVANI, Fig-düzeyi):** aynı-HOME-uzantı-analizler bağımsız sayılmaz: HOME-BPA/DEHP-kovaryet-ayarlı-modeller (A-Tab S3) + HOME-tiroid-aracılık-tartışması — aynı-kohort + örtüşük-örneklem → tavan-dışı. Bağımsız-adaylar (RHEA/INMA/MIREC-trik, SEPAGES-tekrarlı, Han/Hu-Çin-okul) bu-kayıtta Fig-doğrulanmadı → sayılmaz (yalnızca tavan-notu).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Üç bağımsız-pencerede (HOME-prenatal/çocuk n=220→210, 8y; NHANES-yetişkin N=1894, 2007-12; BCERP-kız n=1017, 7→15y) Fig/Tab-düzeyinde metabolit-spesifik ayrışma vardır: triklosan SÜREKLİ-NULL'dur (A'da 10-kat -0.03/+0.05/-0.05 hepsi-NS + kız-birlikte-ayarlı -0.13 [-0.42,0.15]; B'de Q4-OR 1.041 [0.78-1.40] p=0.798 + WQS-en-küçük-ağırlık %7.61 + BKMR-düz) ve tek-pozitif-cebi C-fazla-kilo-kızla sınırlıdır (Y-D +1.97 [0.50-3.45] / +4.43 cm / +3.12 pp, 8y→15y-büyüyen, normal-kiloda ~0); parabenler B'de EŞİK-TAVANLI-TERS (MP-Q4 0.618 / PP-Q4 0.544, Q2'de düşer-sonra-plato) ama C'de TOPLAM-PARABEN-NULL üstüne sınıf-içi-tutarsızdır. Doz-eğrileri lineer-değildir (A-spline-düz + B-ters-U/plato/düz + C-nonmonotonik→tabakalı-monotonik).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Hiçbir satır eklemli ülke-düzeyi triklosan-serum + obezite-prevalans JOINT-SERİSİ göstermez (kohort-içi + kesitsel-havuzdur). Q4-OR 1.04 "risksiz" kanıtı DEĞİLDİR (tek-spot + GA-geniş 0.78-1.40 + %43-kayıp + NHANES-statik). C'deki +1.97/+4.43/+3.12 "trik-obez-yapar" kanıtı DEĞİLDİR (post-hoc ≥85p-tabaka + bazal-obezite-etkileşimi + tek-bazal-idrar + ters-nedensellik-açık + normal-kilo-null üstüne). B'deki MP/PP-ters-OR "paraben-korur" kanıtı DEĞİLDİR (kesitsel + lipofilik-sekestrasyon + kreatinin-ilişkisi + WQS-tek-yön-kısıtı). Abstract OR/β cümleleri Fig-verisi değildir; bu kayıt hiçbir abstract-sayıyı VERİ'ye almadı.
- **Nedensellik etiketi (K6):** KATKILI-DEĞİL / KURULAMAZ (trik-için-null-ağırlıklı; en-iyi-ihtimalle ALT-GRUP-SINIRLI) — sürücü DEĞİL · **Gerekçe:** prospektif zaman-sırası (A+C) var ama etki trikte sıfır ve alt-grup/pencere-bağımlı (fazla-kilo-pozitif / normal-null / prenatal-ters-eğimli); paraben-ters-yönü kesitsel-tavanlı; rezidüel konfounder yazarca itiraflı; Han/Hu-pozitif vs Li-ters vs Lankester-pozitif aynı-veri-ters-yönü sürücü-eşiğini kapatır
- **Ters nedensellik kontrolü (K7 — KISA-YARILANMA + DİYET/KOZMETİK-KONFOUNDER, uygulanabilir EVET; ayrıştırıcı veri KISMEN):** Olumlu: (A) prenatal-maternal-idrar tasarımı (çocuk-adipozitesi→idrar-seyreltme zincirini KIRAR) + 2×-gebe-ort + BPA/DEHP/PFOA/BDE-duyarlılık + maternal-BMI/emzirme/diyet-aktivite-duyarlılık + 3-dönem-birlikte-ayar + farklı-seyreltme-metotları-benzer; (B) kalori/TV/kotinin/kreatinin-ayarlı + karışım-WQS/BKMR + HDL-mediation-ayrışması; (C) bazal-maruziyet→ileriye-trajektori (8y-izlem) + ırk/yaş-etkileşim-ayarlı + kreatinin-dışı-duyarlılık-benzer. Olumsuz: (i) yarılanma ~21sa → 1× (B/C) / 2×-gebe + 1-5y-eksik-örnek (A, ICC 0.29-kötü) kronik-maruziyeti temsil-ETMEZ (TEK-SPOT-TAVANI; ICC trik 0.27-0.51 bandı, yazar-itiraflı); (ii) diş-macunu/sabun/kozmetik + diyet-ambalaj ortak-kaynağı = hem trik/paraben hem SES/diyet (KOZMETİK/SES-KONFOUNDER ayrıştırılamadı; A'da SES-trik-pozitif-gradient Tab1'de, B'de eğitim/PIR-ayarlı ama ürün-detayı YOK, C'de site-SES-gradienti Tab1'de); (iii) kreatinin-düzeltmesi BMI ile sahte-ilişki (Haines/Christensen-uyarısı; üçünde de kreatinin-ayarlı + duyarlılık-kırılgan %5-50-atenuasyon C-tartışmada itiraflı); (iv) %43 (A) + %18 (C) kayıp + tek-şehir (A/C) kümelenmesi + %26-37 obez-bazı kohort-bağımlı. K7 **kapatılamadı** — ama null/ters-yönünde tavan, sürücü-lehine-tavan değil
- **KESİTSEL≠PROSPEKTİF:** (B) + Li/Lankester-NHANES sayıları bu-hükme GİREMEZ (kural gereği yalnızca tavan-notu; insidans-hanesine yazılmadı)
- **TEK-SPOT-TAVANI:** 1×-idrar (B/C) / 2×-gebe + eksik-1-5y (A) bile kronik-maruziyet-kanıtı DEĞİL; tavan-aşımı hüküm-dışı. Karışım-null/negatif (A-BPA/DEHP-kovaryet-değiştirmedi; B-WQS-negatif) doz-atfını zayıflatır
- **İnsana çeviri mesafesi:** Doz-mesafesi KÜÇÜK (çevresel idrar-düzeyi, Cincinnati/NHANES/BCERP-genel-popülasyon; mesleki-altı; matriks-içi ~1 kat); bağlam-mesafesi BÜYÜK (Cincinnati-iç-şehir + NHANES-kesitsel + BCERP-kız-tek-cinsiyet + %43/%18-kayıp → genel-popülasyona genellenemez; obez-bazı %26-%57 kohort-bağımlı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Kalloo 2018:** "Repeated triclosan not associated with 8y adiposity; weak inverse among girls, imprecise; no sex-difference; exposure misclassification possible." Nedensellik iddia etmez ("no evidence", "may").
- **Yu 2024:** "Single (except TCS) and mixed phenols negatively correlated with obesity; HDL mediates single+mixed, LDL only BP-3; mixture reflects real-life." Nedensellik iddia etmez (kesitsel-itiraflı).
- **Deierlein 2017:** "Enterolactone inverse, 2,5-DCP positive, triclosan positive only among overweight; parabens/BP-3 null; childhood exposure may influence adiposity through adolescence." Nedensellik iddia etmez ("may", "suggest").
- **Veriyle uyumlu mu:** kısmen. Kohort-Fig/Tab ile UYUMLU (çoklu-sonlanım + doz-eğim + yaş-trajektori + metabolit-ayrışma + null/ters cephesi); "popülasyon-sürücüsü" genellemesiyle UYUMSUZ (örneklem-seçilmiş, trik-null-ağırlıklı, tek-pozitif-cep fazla-kilo-tabakalı, eklemli-seri + PAF YOK, yazarların-kendi-ihtiyatı var).
- **Fark nerede:** Yazarlar "associated/may/need-follow-up" dili kullanır; veri yalnızca trikte null + paraben-ters/ayrışık-alt-grup-amplifikatörüdür; ekolojik-yük hesabı YOKTUR. Kalloo-tartışma NHANES-çelişki-itirafı + Deierlein-tartışma ters-nedensellik-itirafı + Yu-tartışma statik-örnek-itirafı bu-kayıtta tavan-hükmüdür.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Üç kohort da non-randomize; maruziyet spot-idrar (yarılanma ~21sa, gestasyonel-seyreltme + emzirme-transferi kısmi); (A) %43 + (C) %18 kayıp-izlem (seçim-yanlılığı; IPW/duyarlılık-benzer ama kalıntı); (A/C) BIA ayak-ayak DXA-değil (hidrasyon-duyarlı); diyet/kozmetik FFQ/kısa-anket (PVC/ambalaj/ürün-konfounder yanlış-sınıflama; A'da kaba-diyet, B'de kısa, C'de site-SES-vekil); tek-şehir/tek-cinsiyet (A/C) + kesitsel-tek-nokta (B)
- **İstatistik sorunlar:** Çoklu-analit (trik+paraben+BP-3+BPA+DEHP+DCP+enterolakton) × çoklu-sonlanım (BMIZ/WC/%BF/kategorik) × çoklu-tabaka (cinsiyet × yaş × fazla-kilo × ırk) — düzeltme YOK; GA-alt-sınırları 1.0/0'da (A-tüm-NS, B-TCS-Q4 0.78-1.40-null, C-fazla-kilo-alt-sınır 0.50/0.81/1.17'de kırılgan + B-BP-3-Q2 0.88-1.56-ters); non-monoton-plato + eşik-artefaktı (kreatinin-ayar-aç/kapa %5-50-atenuasyon C'de + A'da-benzer); WQS-tek-yön-kısıtı + BKMR-prior-duyarlı; post-hoc ≥85p-etkileşimi (C) + sex-int-NS-üstü-yorum (A, p=0.37-0.96)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** (A) NIEHS R01-ES024381/025214/020349/021357/014575 + P01-ES11261 (beyanlı); (B) beyanlı-yok/N/A; (C) NIEHS/NCI-BCERP + CDC-laboratuvar (beyanlı). Beyanlı-ücretli-bilirkişilik YOK
- **Tekrarlanabilirlik (K10):** TAM-replikasyon YOK: doz-kesimi (log10-sürekli/kuartil/tertil/10-kat) farklı, cinsiyet/fazla-kilo-yönü kohort-arası ters (A-kız-ters-eğimli vs C-fazla-kilo-pozitif vs B-düz-null), DCP/paraben-sıralaması tutarsız, kreatinin/sg-metriği farklı. Yön-çoğaltma KISMEN (Han/Hu-pozitif vs Li-ters vs Lankester-pozitif aynı-NHANES-ters-yön; Buckley-null + Xue-null destekler). Fig-düzey bağımsız-tekrar YOK (bu-üçlüde trik ters-yönde değil ama null-ağırlıklı; C-pozitif-cep tek-kohort-tek-cinsiyet)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (T428 Fig-tarama kaydı; iddia-defterine satır yazılmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (aynı gerekçe)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Han-2021 PMID 34455189 (Çin-okul trik+TCC-obezite; tam-metin-Fig-gerekli)
  - Hu-2022 PMID 35569301 (7y-kuzey-Çin-trik; tam-metin-Fig-gerekli)
  - Chen-2022 PMID 35952793 (tekrarlı-çocukluk-trik-7y-büyüme; tam-metin-Fig-gerekli)
  - Colombini-SEPAGES 2025 PMID 39672490 (3y-yağ fenol/paraben; tam-metin-Fig-gerekli)
  - Li-NHANES-ters + Lankester-NHANES-pozitif + Xue-null (NHANES-çelişki-üçlüsü; Fig-gerekli)
  - Buckley-prenatal-null (prospektif-tekrar; Fig-gerekli)
- **Açtığı veri açığı:** (1) Eklemli triklosan-serum + obezite-prevalans joint-serisi YOK; (2) PAF TAHMİNİ YOK; (3) tekrarlı-idrar (≥3×-gebe + çocukluk) + DXA-yağ-kütlesi + kozmetik/diyet-ayarlı lipofilik-tavanı-kapatan kohort YOK; (4) ikame-kimyasallar (triklokarban/klorofenol) × prospektif-%yağ joint-serisi YOK; (5) pre-kayıtlı, doz-eşik-önceden-belirlenmiş, cinsiyet/fazla-kilo-hipotezi-önceden-kilitli bağımsız-replikasyon YOK
- **Dokunulmayanlar:** ledger / Z-skoru / sentez / iddia-defteri / INDEX / chunk / peer / trap / omurga — hiçbirine yazılmadı; yalnızca bu yeni dosya yazıldı
