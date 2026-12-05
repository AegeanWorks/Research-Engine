# VA-182 Registry / Panel + Konfounder / Tavan — Tek Tarama Kaydı

## KÜNYE (2026-11-04 / VA-182 registry)
- Tarih: 2026-11-04
- Kod: VA-182 registry
- Arama-dizesi: (phthalate OR DEHP) AND (weight OR BMI OR obesity)
- Kollar: KOL-1 Registry/panel + KOL-2 Konfounder/tavan
- Dil: Türkçe. Statü: TASLAK + K12f (erişim-kısıtlı noktalar işaretli)

## SINIFLANDIRMA
- Tür: registry + panel + konfounder/tavan taraması
- Kapsam: ClinicalTrials.gov + CDC NHANES laboratuvar-metot dokümanları + EPA biomonitoring-metot + web
- K1: nedensellik iddiası yok; kayıt/panel/tavan doğrulaması
- K8: registry-no/DOI/PMID doğrulaması + geri çekme taraması yapıldı; tam-retraction-sorgusu erişilemedi
- Tavanlar: her satırda geçerli; uzun anlatı yok

## TASARIM (iki-kol)
- KOL-1: ClinicalTrials.gov kilo-birincil kayıt var mı taraması + NHANES ftalat-analitleri (hangi metabolitler, hangi dönemler, LOD)
- KOL-2: kısa-yarılanma-ölçüm-hatası (tek-spot-idrar; gün-içi-değişkenlik) + PVC-ürün-konfounderı (işlenmiş-gıda-ambalajı-ortak-kaynak) + eş-maruziyet-karışımı (BPA/fenol-korelasyonu)
- Doğrulama: registry-no sayfa-başlığı + CDC/EPA metot-PDF LOD-tablosu + PMID/DOI fetch; eşleşmeyen TASLAK + K12f
- Eksik: TASLAK + K12f ile işaretlenir

## VERİ

### Tablo A — KOL-1 Registry / NHANES paneli
| # | Kaynak | Bulgu | No/DOI | Durum |
|---|--------|-------|--------|-------|
| A1 | PERTH-maruziyet-azaltma | plastik-maruziyet-azaltma girişimi; birincil: idrar DEHP-kompoziti (MEHP+MEOHP+MEHHP+MECPP) + DiBP/MiBP + BBP/MBzP % -değişim 1-4 hf; kilo-birincil değil, HOMA-IR sekonder | NCT06571994 | doğrulandı |
| A2 | Kilo-birincil-yok | (phthalate OR DEHP) AND (weight OR BMI OR obesity) havuzunda kilo-birincil ftalat-RCT kaydı yakalanmadı; A1 maruziyet-azaltma-tasarımı | 2026-11-04 taraması | TASLAK + K12f |
| A3 | NHANES analit-çekirdeği | MEP, MBP, MiBP, MCPP, MEHP, MBzP, MNP, MEOHP, MEHHP, MECPP, MCOP, MCNP, MCHP, MMP, MOP; 2015-2016 genişleme: MHNCH, MCOCH, MEHHTP, MECPTP, MONP, DINCH-alternatifleri | CDC PHTHTE_I_MET (2015-16) + PHTHTE_J (2017) | doğrulandı |
| A4 | NHANES dönem-kuralı | 1999-2000: MBP+MIB birlikte-tek (MBP adıyla), MEOHP/MEHHP ölçülmedi (ΣDEHP eksik); 2001-2018: MBP/MIB ayrı, MEHP+MEOHP+MEHHP üçlü-ΣDEHP; 1/3-alt-örneklem 6+ yaş + 3-5 yaş tam | EPA Biomonitoring-Phthalates 2023/2021 + CDC PHTHTE_J | doğrulandı |
| A5 | NHANES LOD-örnek | 2009-10 (ng/mL): MCHP 0.402, MBzP 0.216, MEHP 0.5, MOP 0.84, MNP 0.77, MCOP 0.2, MCNP 0.2; 2005-06: MCPP 0.2, MEP 0.8, MiBP 0.3, MBP 0.6, MEHHP 0.7, MECPP 0.6, MEOHP 0.7, MEHP 1.2 | CDC PHTHTE_F_MET + phthte_d_met | doğrulandı |
| A6 | NHANES LOD-kuralı | dönemler-arası maks-LOD ile standardizasyon (Zota Tablo-S1); LOD-altı = LOD/kök2; %40-üstü <LOD ise geometrik-ortalama hesaplanmaz | CDC Fourth Report s.10-11 + Zota-Supp Tablo-S1/S2 | doğrulandı |
| A7 | Kohort-zemin (kayıt-dışı) | CHAMACOS N=345: prenatal DEP/DBP/BBzP/DEHP iki-ölçüm; 12-yaşta iki-kat-artışta fazla-kilo OR DEP 1.3, DBP 1.2, DEHP 1.3 | PMID:28426647 / DOI:10.1038/pr.2017.112 | doğrulandı |
| A8 | Geri çekme | A1-A7 için çekilen kayıtta retraction bayrağı görülmedi; tam-PubMed-retraction-sorgusu erişilemedi | 2026-11-04 taraması | TASLAK + K12f |
| A9 | PMID-doğrulama | A-kolu PMID-eşleşmesi fetch-ile doğrulandı (A7); dinamik registry-toplam-sayı doğrulanamadı | PMID:TASLAK + K12f (sayı) | kısmi-TASLAK + K12f |

Not-A: kilo-birincil ftalat-RCT kaydı YOK; tek-yakalanan NCT maruziyet-azaltma + metabolik-sekonderli.
Not-sayı: dinamik ClinicalTrials.gov toplam-sayı doğrulanamadı; TASLAK + K12f.

### Tablo B — KOL-2 Konfounder / Tavan
| # | Başlık | Bulgu | Kaynak | Durum |
|---|--------|-------|--------|-------|
| B1 | Yarılanma-tavanı | eliminasyon hızlı: DEHP ~2-4 sa, DnBP/DiBP ~24 sa, DiNP ~48 sa; tek-spot uzun-dönem-maruziyeti temsil-etmez | Koch-Calafat-via-PMC3002195 + Antwerp-derleme | doğrulandı |
| B2 | ICC-DEHP-düşük | DEHP + DiNP-metabolitleri düşük ICC 0.06-0.29 (3-ay, 33-erkek, 2-spot+3-sabah+3x24sa); DEP/DBP/BBzP orta 0.51-0.59, en-yüksek 24sa-havuzda | PMID:23234290 / DOI:10.1021/es303640b | doğrulandı |
| B3 | ICC-gün-içi | 7-gün tüm-spot (n=401): MMP 0.002-kötü, BPA 0.121-kötü, MEP 0.514-orta, MBzP 0.462-orta; MEHP kısa-süreli-belirteç; kreatinin/SG-düzeltme ICC-artırır | PMID:35131323 / DOI:10.1016/j.envres.2022.112885 | doğrulandı |
| B4 | ICC-diyet-kaynaklı-kötü | diyet-baskın DEHP/DINP/DIDP kısa-dönem ICC <0.4-kötü; DEP/DnBP/DiBP/BBzP daha-sürekli-kaynakla tutarlı; sabah-void 5-gün stabil, 24sa-havuza yakın | PMID:32980307 / DOI:10.1016/j.envres.2020.110248 | doğrulandı |
| B5 | PVC-ambalaj-ortak-kaynak | NHANES 2009-16 6+ yaş: UPF-pay dilimi arttıkça ΣDiNP, mCNP, mCPP, mBzP, BPF geometrik-ortalaması monoton-artar; hazır-ısıtılan kaplarda daha-yüksek | PMID:32735599 / DOI:10.1371/journal.pone.0236738 | doğrulandı |
| B6 | Enerji-alım-aracılığı | simüle-DEHP-maruziyet-modeli: log-BMI~log-DEHP eğimi sim 0.048 vs NHANES 0.019; şişmanlarda-yüksek-enerji → yüksek-DEHP-alımı bağı-açıklar | PMID:29421411 / DOI:10.1016/j.envint.2018.01.023 | doğrulandı |
| B7 | Kreatinin-metrik-yanlılığı | simülasyonda gerçek-null iken: kreatinin-düzeltmeli-negatif, rekonstrüe-alım-pozitif sapar; ham-konsantrasyon/atım-hızı null-kalır | Christensen-2014 NHANES-2009-10-simulasyonu | TASLAK + K12f (PMID-eşleşmesi eksik) |
| B8 | Eş-maruziyet-karışımı | NHANES 2005-10 6-19y 9-kimyasal: WQS-indeks OR 1.48; ağırlık 2,5-DCP 0.41 + BPA 0.17 + MEP 0.14; BKMR genel-trend-artan ama anlamsız | PMID:32867766 / PMCID:PMC7457345 | doğrulandı |
| B9 | Geri çekme | B1-B8 için çekilen kayıtta retraction/erratum bayrağı görülmedi; tam-sorgu erişilemedi | 2026-11-04 taraması | TASLAK + K12f |

Not-B: tek-spot-DEHP + ambalaj-ortak-kaynak + BPA/karışım VA-182 kesitsel-obezite yorumunu sınırlar; tekrarlı-sabah-void + enerji-alım-ayarlı prospektif gerekir.
Not-PMID: B7 PMID-eşleşmesi çıkarılmadı; TASLAK + K12f.

## VERİDEN ÇIKARDIĞIMIZ
- Kayıt-var ama kilo-birincil-yok: tek-yakalanan NCT06571994 maruziyet-azaltma-birincilli, kilo-birincil-değil (A1-A2).
- Panel-var: NHANES ftalat-çekirdeği + 2015-16 alternatif-genişlemeli, dönem-kırılmalı + maks-LOD/LOD-kök2 kurallı mevcut (A3-A6).
- Ölçüm-tavanı her-satırda geçerli: DEHP ICC 0.06-0.29-kötü, tek-spot yanlış-sınıflandırır, gücü-düşürür (B2-B4).
- Ambalaj-tavanı her-satırda geçerli: UPF-pay → ΣDiNP/mCNP/mCPP/mBzP-artışı; BMI-DEHP bağı enerji-alımıyla açıklanabilir (B5-B6).
- Karışım-tavanı her-satırda geçerli: BPA/fenol-eş-maruziyeti tekil-ftalat etkisini şişirir; WQS/BKMR-ayrımı gerekir (B8).

## YAZAR İDDİASI
- PERTH-kaydı-yazarları: plastik-azaltma idrar-ftalatını 1-4-haftada düşürür, HOMA-IR-sekonder bakılır (protokol-iddiası, A1).
- CDC/EPA-metot-yazarları: dönem-maks-LOD + LOD-kök2 standardizasyonu trend-karşılaştırmayı kurtarır (metot-iddiası, A4-A6).
- Mok-vd.: MEHP kısa-süreli-DEHP-belirteci, sabah-void günlük-dozu yakalar (yorum-iddiası, B3).
- Buckley-vd./PMID:32735599: ambalaj-temaslı-UPF ftalat/BPA-yolu obezite-bağını açıklayabilir (hipotez-iddiası, B5).
- Campbell-vd.: BMI-DEHP ilişkisi nedensel-değil, enerji-alım-aracılıklı (model-iddiası, B6).
- Bu-kayıt: yazar-iddiasını doğrulamaz; yalnızca kaydı listeler.

## ZAYIFLIKLAR
- Dinamik registry toplam-sayı doğrulanamadı; TASLAK + K12f (A2, A9).
- Tam-retraction-sorgusu erişilemedi; TASLAK + K12f (A8, B9).
- B7 PMID-eşleşmesi çıkarılmadı; TASLAK + K12f.
- Tek-spot-DEHP kesitsel-obezite tahmini tavanlı; tekrarlı-ölçüm yok.
- Fig-sayısı taşınmadı (K12f tavanı).

## BAĞLANTILAR
- NCT06571994
- CDC PHTHTE_F_MET (2009-10) / phthte_d_met (2005-06) / PHTHTE_I_MET (2015-16) / PHTHTE_J (2017)
- EPA Biomonitoring-Phthalates 2023 + Zota-Supp Tablo-S1/S2 + CDC Fourth Report s.10-11
- PMID:28426647 / PMID:35131323 / PMID:23234290 / PMID:32980307
- PMID:32735599 / PMID:29421411 / PMID:32867766 / PMCID:PMC7457345 / PMCID:PMC3002195
