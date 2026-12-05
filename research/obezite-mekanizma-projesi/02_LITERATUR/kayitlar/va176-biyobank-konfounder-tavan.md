# VA-176 — Biyobank + Konfounder/Tavan (tek tarama, iki kol)

## KÜNYE
- Tarih: 2026-11-04
- Alt-soru: VA-176 biyobank
- Arama dizeleri (tek sefer):
  - KOL-1: ClinicalTrials.gov: `(microplastic OR nanoplastic) AND (weight OR BMI OR obesity)` + `microplastic nanoplastic biobank cohort BMI obesity anthropometry blood stool`
  - KOL-2: `microplastic analytical ceiling FTIR Raman LOD blank control fecal excretion exposure vs elimination` + `microplastics fecal BMI obesity cross-sectional` + `microplastics packaged ultra-processed food confounder obesity`
- Kapsam: Yalnızca bu kayıt. Defter/ledger/Z-skoru/sentez yapılmadı.
- Kurallar: K1 (doğrulanabilirlik); K8 (tavan-aşımı yok). Tavanlar her satırda geçerli.

## SINIFLANDIRMA
- Tür: negatif-ağırlıklı tarama kaydı (KOL-1'de doğrudan MNP × antropometri biyobank/paneli YOK; en yakın kayıt tek RCT yan-ölçümü).
- Kanıt düzeyi: kayıt-tarama + insan gözlemsel (kesitsel/pilot, n=8–442) + metodoloji kılavuzları. Nedensellik kurulamaz.
- Dil: Türkçe. Doğrulanamayan her bulgu `TASLAK + K12f` işaretli.

## TASARIM (iki-kol)
- KOL-1 Biyobank/kayıt: MNP ölçümü + antropometri (kilo/BMI/vücut-yağı/bel) taşıyan kohort/panel/biyobank var mı? Varsa n + matris + yöntem + dönem. ClinicalTrials.gov sorgusu kayıt var mı?
- KOL-2 Konfounder/tavan: (a) analitik-tavan (FTIR/Raman LOD, kör-kontrol, polimer-heterojenliği, boyut-eşiği); (b) yutma-konfounderı (ambalajlı/ultra-işlenmiş gıda = hem MNP hem kalori karışımı); (c) dışkı-MNP-atılım-yorumu (maruziyet mi atılım mı?).
- Doğrulama: PMID/registry-no tek tek kontrol; geri-çekilme notu arandı (2026-11-04 erişimiyle).

## VERİ

### Tablo 1 — KOL-1: Biyobank / kayıt / MNP × antropometri
| Kaynak | n + matris + yöntem + dönem | Antropometri bağı | Durum |
|---|---|---|---|
| ClinicalTrials.gov doğrudan sorgu `(microplastic OR nanoplastic) AND (weight OR BMI OR obesity)` — 2026-11-04 | Kayıt taraması (web) | Birincil sonlanımı kilo/BMI/obezite olan MNP-maruziyet kohortu/paneli bulunamadı | Negatif tarama (tavan: arama-motoru kapsamıyla sınırlı) |
| NCT07416214 (Fudan; Lactiplantibacillus Plantarum PD01; RCT çift-kör plasebo) | Fekal MNP, Py-GC/MS, 11 polimer (PC/PE/PP/PS/PA6/PET/PLA/PVC/PA66/PBAT/PMMA), µg/g kuru-ağırlık; 2 aya kadar. Yan ölçüm: vücut-yağ %, iskelet-kas, visseral-yağ alanı (açlık, mesane boş). Son güncelleme 2026-08-17, Completed | Var (yan-sonlanım; birincil sonlanım fekal MNP) — MNP × antropometri taşıyan tek kayıt | Doğrulandı (registry-no). PMID yok (registry kanıtı) |
| NCT07748767 (MNP-CMD prospektif kohort) | Kan MNP (Py-GC/MS + LDIR + SEM-EDS planlanan), n=184 tahmini, 2027–2029 | Yok (koroner mikrovasküler disfonksiyon + MACE; BMI birincil değil) | Doğrulandı; VA-176 dışı |
| NCT07658443 (DFPP, within-subject paired, n=20) | Kan MNP (Nile-Red nano-flow ~50 nm) + PFAS, pre/post DFPP | Yok | Doğrulandı; VA-176 dışı |
| NCT06323603 (mesleki biyomonitoring) | Tekstil/plastik-geri-dönüşüm işçileri + kontrol, biyolojik örnek | Yok | Doğrulandı; VA-176 dışı |
| Kurulmuş MNP × antropometri biyobankı/paneli | Yok (bu taramada) | — | Negatif bulgu (tavan: yokluk iddiası bu taramayla sınırlı) |
| Nurture doğum kohortu — PMID 38138068 (Plastic-bottle sıklığı × büyüme) | n=442 bebek (3.ay biberon sıklığı × 12.ay antropometri: skinfold, length-for-age, weight-for-length + 16S/SCFA alt-grup n=70) | Var ama MARUZIYET PROXY (ölçülmüş MNP yok; biberon sıklığı) | Doğrulandı (PMID). Doğrudan MNP kanıtı değil |
| PIAMA doğum kohortu kan — PMID 41459190 (Nardella vd 2025) | n=102, tam-kan Py-GC/MS | Yok (astım kohortu; BMI sonucu yok) | Doğrulandı (PMID). Yöntem-tavan kaynağı olarak kullanılır |
| Barcelona kesitsel — PMID 41802662 (Miguela-Benavides vd 2026) | n=50 sağlıklı yetişkin, spot idrar + dışkı, HPLC-HRMS (0.7–20 µm), 6 polimer; dışkı %52 / idrar %48 saptama | Yok (sonlanım: calprotectin/zonulin/laktoferrin + böbrek belirteçleri) | Doğrulandı (PMID) |
| Harald Gotts vd 2025 (obeziteli kilo-kaybı çalışması taban hattı, Norveç) | n TASLAK + K12f; dışkı µ-FTIR/Raman; ClinicalTrials-no: "not applicable" | Var (obezite örneklemi) ama diyet-ilişkisi bulunamadı | TASLAK + K12f (n ve PMID bu taramada doğrulanamadı) |
| Schwabl vd 2019 (ilk dışkı serisi) | n=8, FTIR, 50–500 µm, ort. 20 parça/10 g (PP %62.8, PE %17) | Yok | PMID bu taramada numarayla doğrulanamadı → TASLAK + K12f (atıf: Ann Intern Med 2019;171:453–457) |
| Hartmann vd 2024 — PMID 39197786 | n=15, FTIR, 5–50 µm kalitatif + 50–500 / 500–5000 µm kantitatif; medyan 3.5 partikül/g (50–500 µm); PE en sık | Yok (diyet-senaryo müdahalesi) | Doğrulandı (PMID) |
| Song vd 2024 — PMID 39579919 | n=78 (3 şehir), Py-GC/MS kütle-konsantrasyon; medyan 54.7 (10.1–102.7) µg/g; saptama %98.7 (PE/PVC/PS/PP/PET/PA66) | Yok (etken: şehir + ısıtılmış-gıda + şişe-su + paket-servis sıklığı) | Doğrulandı (PMID) |
| Yan vd 2022 — PMID 34935363 (dışkı MNP × IBD) | IBD 41.8 vs sağlıklı 28.0 items/g dm; PET + poliamid baskın | Yok (IBD şiddeti; BMI yok) | Doğrulandı (PMID) |
| Take-out × obezite (n=121, HME/LME, Raman + 16S/ITS) | Fekal MNP + mikrobiyota + BMI ilişkisi iddia ediliyor | Var iddiası | TASLAK + K12f (bu taramada PMID/DOI doğrulanamadı; konfounder-tavan nedeniyle tek başına kullanılamaz) |

Geri-çekilme notu: yukarıda PMID ile doğrulanan kayıtlar için 2026-11-04 PubMed taramasında geri-çekilme/retraction bildirimi görülmedi (tavan: anlık tarama; tam retraction-watch yerine geçmez).

### Tablo 2 — KOL-2: Konfounder / tavan
| Başlık | Eşik / değer | Yorum (tavan her satırda) |
|---|---|---|
| FTIR boyut-tavanı | FTIR ~>20 µm'de güvenilir polimer-tanımlama; altı belirsiz (interlab kılavuz özeti) | Nano-fraksiyon FTIR ile görülemez; "sıfır" ≠ yokluk |
| Raman boyut-tavanı | Raman ~>1 µm'de tanımlama; altı (nanoplastik) rutin-dışı | Kan/doku nano-yükü bu yöntemlerle eksik kalır |
| Kör-kontrol / LOD | LOD = 10 kör-blank ortalaması + 3×SD (Braun kılavuzu); interlab blank ~91 ± 141 partikül; geri-kazanım ~%92 ± 12 | Blank-düzeltmesiz raporlama önerilir; blank-üstü farklar küçüldükçe yorum zayıflar |
| Py-GC/MS LOD (kan) | Nardella 2025: LOD 14 ng/mL (PP) – 245 ng/mL (PE); LOQ 48–817 ng/mL (21 uzun-dönem blankten) | Matris-etkisi + geri-kazanım tavanı; düşük-kan değerleri LOD-altı kalabilir |
| Polimer-heterojenliği | Kan: PET/PE/stiren-toplamı baskın (Leslie PMID 35367073, ort. 1.6 µg/mL, ≥700 nm); dışkı: PE/PET/PP/PVC/PS/PA karışık, çalışmaya göre değişir | Tek-polimer toplamı diğer polimerleri temsil etmez; polimer-bazında rapor gerekir |
| Boyut-eşiği (dışkı fraksiyonu) | Hartmann 2024: 5–50 µm yalnızca kalitatif; 50–500 µm kantitatif | Küçük-fraksiyon sayıları karşılaştırılamaz; yöntem-fraksiyonu belirtilmeden etki yorumu yapılamaz |
| Ambalajlı-gıda konfounderı | Hartmann 2024: plastik-ambalaj/hazırlama + yüksek-işlenmiş gıda dışkı-MNP ile anlamlı ilişkili; Song 2024: ısıtılmış-gıda + şişe-su + paket-servis sıklığı ilişkili | Ambalajlı/ultra-işlenmiş gıda hem MNP hem kalori/mikrobiyota yolunu taşır; MNP × BMI ham ilişkisi kaloriyle karışır — ayarlamasız yorum yapılamaz |
| Dışkı-MNP yorumu (maruziyet mi atılım mı?) | Çoğu yutulan MNP dışkıyla atılır; emilim <%0.3, yalnızca <150 µm geçiş iddiası (derleme); sıçan 200 µm kümülatif atılım ~%83.7 (144 sa) | Dışkı-MNP = yutulan − tutulan − transite-bağımlı; yüksek dışkı hem yüksek-maruziyet hem iyi-atılım olabilir; iç-doz göstergesi değildir |
| Hastalık-karışımı | Yan 2022: IBD'de dışkı-MNP yüksek + şiddetle pozitif korelasyon; yazarlar "maruziyet mi retansiyon mu" ikilemini açık bırakır | Bağırsak-geçirgenlik/motilite hastalığı MNP-atılımını değiştirir; obezitede benzer ters-nedensellik tavanı geçerli |

## VERİDEN ÇIKARDIĞIMIZ
- KOL-1: Bu tek taramada MNP ölçümü + antropometri taşıyan kurulmuş biyobank/kohort/panel bulunamadı; tek istisna NCT07416214'ün fekal-MNP (birincil) + vücut-kompozisyonu (yan) ölçümüdür.
- KOL-2: Analitik-tavan (özellikle <20 µm FTIR, <1 µm Raman, blank/LOD) + ambalajlı-gıda kalori-karışımı + dışkı-atılım ikilemi birlikte çalışır; ham MNP × BMI ilişkisi bu üç tavan düzeltilmeden yorumlanamaz.
- Doğrulanmış insan dışkı-MNP aralıkları çalışmaya/yönteme bağımlı (3.5 partikül/g ile 54.7 µg/g farklı metriklerdir; birbirine çevrilemez).

## YAZAR İDDİASI
- Hartmann vd: ambalaj/plastik-kullanım + yüksek-işlenmiş gıda dışkı-MNP ile ilişkili; az-ambalajlı/az-işlenmiş seçim maruziyeti azaltabilir (pilot, n=15).
- Song vd: şehir + ısıtılmış-gıda + şişe-su paket-servis sıklığıyla ilişkili (n=78 kesitsel).
- Leslie vd (PMID 35367073): plastik-parçacık kana geçebilir (n=22, ort. 1.6 µg/mL, ilk-kütle ölçümü).
- Kannan derlemesi: MP'lerin obezojen-hipotezi (kuramsal; insan-nedenselliği yok).
- Take-out × obezite (TASLAK + K12f): paket-servis sıklığı MNP + BMI + disbiyoz ilişkisi iddia eder (bu kayıtta doğrulanmadı).

## ZAYIFLIKLAR
- n küçük (8–121) ve kesitsel/pilot ağırlık; Nurture (n=442) proxy-maruziyetli.
- Yöntem heterojenliği (sayı/g vs µg/g; FTIR vs Raman vs Py-GC/MS vs HPLC-HRMS) toplulaştırmayı engeller.
- Blank-düzeltme/LOD raporlaması tutarsız; nano-fraksiyon kapsanmıyor.
- Ambalajlı-gıda = kalori + MNP karışımı; diyet-ayarlamasız BMI ilişkisi yanlı.
- Dışkı-MNP iç-dozu göstermez; transit/mikrobiyota/hastalık (IBD-tavanı) atılımı değiştirir.
- Schwabl-2019 PMID + Harald Gotts-2025 n/PMID + take-out-obezite PMID bu taramada doğrulanamadı → TASLAK + K12f.
- Retraction-taraması anlık PubMed/erişimle sınırlı; tam dergi-düzeltme takibi değildir.

## BAĞLANTILAR
- PMID 39197786 — Hartmann dışkı/diyet pilotu.
- PMID 39579919 — Song çok-merkezli dışkı kütle-konsantrasyonu.
- PMID 34935363 — Yan dışkı-MNP × IBD.
- PMID 35367073 — Leslie kan Py-GC/MS (≥700 nm).
- PMID 38138068 — Nurture plastik-biberon × antropometri (proxy).
- PMID 41802662 — Barcelona dışkı+idrar × bağırsak/böbrek.
- PMID 41459190 — PIAMA n=102 kan yöntem-geliştirme.
- NCT07416214 / NCT07748767 / NCT07658443 / NCT06323603 — registry-no doğrulandı (ClinicalTrials.gov, 2026-11-04 erişimi).
- TASLAK + K12f: Schwabl-2019 PMID, Harald Gotts-2025, take-out-obezite n=121 makalesi — erişim/doğrulama yok.
