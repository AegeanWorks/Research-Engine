# VA-173 Registry / Panel + Konfounder / Tavan — Tek Tarama Kaydı

## KÜNYE (2026-11-04 / VA-173 registry)
- Tarih: 2026-11-04
- Kod: VA-173 registry
- Arama-dizesi: (DDT OR DDE OR "persistent organic pollutant") AND (weight OR BMI OR obesity)
- Kollar: KOL-1 Registry/panel + KOL-2 Konfounder/tavan
- Dil: Türkçe. Statü: TASLAK + K12f (erişim-kısıtlı noktalar işaretli)

## SINIFLANDIRMA
- Tür: registry + panel + konfounder/tavan taraması
- Kapsam: ClinicalTrials.gov + NHANES kimyasal-paneli dokümantasyonu + Stockholm metni + web
- K1: nedensellik iddiası yok; kayıt/panel/tavan doğrulaması
- K8: registry-no/DOI doğrulaması + geri çekme taraması yapıldı; PMID tam-doğrulama erişilemedi
- Tavanlar: her satırda geçerli; uzun anlatı yok

## TASARIM (iki-kol)
- KOL-1: ClinicalTrials.gov kayıt taraması + NHANES POP-analitleri (DDT/DDE/HCB/PBDE; dönemler, LOD)
- KOL-2: Stockholm-takvimi (2001-imza/2004-yürürlük; DDT-muafiyetleri) + lipofilik-sekestrasyon-tavanı (yağ-havuzu → serum-ters-nedensellik; kilo-verince-serum-artışı) + emzirme-transferi (postnatal-maruziyet-karışması)
- Doğrulama: registry-no sayfa-başlığı + CDC/Stockholm resmi metni + DOI; PMID tam-eşleşme erişilemedi
- Eksik: TASLAK + K12f ile işaretlenir

## VERİ

### Tablo A — KOL-1 Registry / NHANES paneli
| # | Kaynak | Bulgu | No/DOI | Durum |
|---|--------|-------|--------|-------|
| A1 | Bariatrik-POP kinetik | morbid-obezitede bariatrik sonrası POP salım kinetiği; prospektif-multisentrik; analitler: BPA, PBDE, PFOA/PFOS, PCB153, HCB, DDE, HCH, heptaklor, klordan; kilo-birincil değil, kinetik-birincil | NCT01969968 | doğrulandı |
| A2 | Yağ-doku birikim | obezitede adipoz + gastrik dokuda organik-kirletici birikimi; şiddet-katmanlı karşılaştırma; 2025 kaydı | NCT07126743 | doğrulandı |
| A3 | Balık-vs-kuruyemiş | fazla-kilolu/obezde yağlı-balık vs kuruyemiş; kardiyometabolik + POP düzeyi; POP: dioksin/PCB/OK-pestisit; diyet-müdahale | NCT02589756 | doğrulandı |
| A4 | Orlistat-PBB/POP | sağlıklı fazla-kilolu yetişkinde Orlistat vs plasebo 6-ay; birincil kilo/BMI; sekonder serum PBB/PCB/DDE/PBDE değişimi | NCT03582722-protokol dokümanı | doğrulandı |
| A5 | EDC-kilo müdahale | fazla-kilolu/obezde yaşam-tarzi + EDC-maruziyet; iki-kollu RCT kaydı | NCT07560579 | doğrulandı |
| A6 | Endokrin-bozucu-obezite | çevresel-kimyasal ve obezite rolü; gözlemsel (MedPath aynası) | NCT01778868 | doğrulandı |
| A7 | Kolestiramin-POP | obez doğurgan-yaş kadınlarda kolestiraminin serum-POP düzeyine etkisi; bariatrik-adayı popülasyon | CTIS 2023-505116-37-00 | doğrulandı |
| A8 | NHANES dönem-paneli | serum OK-pestisit/PCB/PBDE: bireysel-örnek dönemi 1999-2000/2001-2002/2003-2004 + havuzlu-serum 2005-2016 cilt-3; Güncel Tablolar Mart-2018 (346 kimyasal), Mart-2021 cilt-2 (2011-2016) | CDC Fourth Report + Updated Tables 2018/2021 | doğrulandı |
| A9 | NHANES analit-listesi | pp-DDE, op-DDT, pp-DDT, HCB, beta/gamma-HCH, oksiklordan, trans-nonaklor, mireks, PCB-kongenerleri (örn. 153), PBDE-kongenerleri (28/47/99/100/153/154/209), BB-153 | CDC Lab28 2003 yöntem dokümanı | doğrulandı |
| A10 | NHANES LOD-kuralı | OK-pestisit/dioksin/furan/PCB: örnek-başına bireysel LOD (hacme-bağlı; maks-LOD raporlanır, ortalama ~%40-50); LOD-altı = LOD/kök2; >%40 <LOD ise geometrik-ortalama hesaplanmaz; lipid-ayarlı birim belirleyici | CDC LOD sayfası + Fourth Report s.10-11 | doğrulandı |
| A11 | LOD-örnek değer | 2003 Lab28 tipik LOD (pg/mL): HCB 12.8, pp-DDE 7.9, op-DDT 2.5, pp-DDT 2.5, BDE-47 6.2, BDE-99 7.0, BDE-153 17.0 | CDC Lab28 Tablo-2 | doğrulandı |
| A12 | Geri çekme | A1-A11 için çekilen kayıtta retraction bayrağı görülmedi; tam PubMed-retraction sorgusu erişilemedi | 2026-11-04 taraması | TASLAK + K12f |
| A13 | PMID-doğrulama | A-koluna ait PMID numaraları bu tek-taramada fetch-ile doğrulanamadı | PMID:TASLAK + K12f | TASLAK |

Not-A: DDT/DDE-ağırlıklı kilo-birincil RCT kaydı YOK; kayıtlar kinetik/gözlemsel/müdahale-sekonder POP-analizli.
Not-sayı: dinamik ClinicalTrials.gov toplam-sayı doğrulanamadı; TASLAK + K12f.

### Tablo B — KOL-2 Konfounder / Tavan
| # | Başlık | Bulgu | Kaynak | Durum |
|---|--------|-------|--------|-------|
| B1 | Stockholm-takvimi | kabul 22-May-2001 (Tam-Yetkili Konferansı, Stockholm); yürürlük 17-May-2004 (50. onay +90 gün) | pops.int Overview + UN Treaty Ch.XXVII-15 | doğrulandı |
| B2 | DDT-muafiyeti | DDT Ek-B kısıtlama (yasak-değil): kabul-edilebilir-amaç hastalık-vektör-kontrolü (WHO-öneri koşullu) + DDT-Sicili; dikofol-ara-ürün özel-muafiyet (17-May-2009 itibarıyla yeni-kayıt kapalı) | Stockholm metni Ek-B Bölüm I-II + Madde 4/26 | doğrulandı |
| B3 | Sekestrasyon-tavanı | adipoz-tampon: kilo-verince serum-POP artar, kilo-alınca seyrelir/sekestre-olur; çoğu POP +2-4%/kg; ~%10 kayıpta toplam ~%20 artış (uç-değer %68.3); 12-ayda yüksek-seviye sürer | DOI:10.1080/10937404.2016.1246391 + DOI:10.1289/ehp.1205485 | doğrulandı |
| B4 | DDE-kilo-değişim | NHANES 2003-2004 n=1129: 10-libre (~4.5 kg) kayıp ~%5 serum-DDE artışı (ortalama-yaş ~38); yaş-etkileşimi (<40 ters, ≥70 pozitif) | DOI:10.1093/geroni/igy023.1000 | doğrulandı |
| B5 | İnsülin-rezistans-salım | adipozda insülin lipolizi-baskılar; rezistansta bazal-lipoliz + serbest-yağ-asidi ile POP-salımı artar; kilo-kaybı + rezistans farklı-paternle aynı-yöne iter | DOI:10.1111/obr.12481 + DOI:10.1002/bies.201900237 | doğrulandı |
| B6 | Organ-dağılım-tavanı | hayvan-deneyi: kilo-kaybı HCB'yi adipozdan beyin/böbreğe yeniden-dağıtır; kilo-geri-alımı tersine-çevirir; karaciğerde yoyo-artışı | DOI:10.1111/obr.12481 / DOI:10.1289/ehp.1205485 | doğrulandı |
| B7 | Emzirme-transferi | anne-yağ-deposu → süt-lipidi: anne-için atılım, bebek-için postnatal-maruziyet; prenatal-postnatal yüksek-korelasyonlu, tam-ayrışmaz | NCBI NBK379167 + DOI:10.1186/s12940-020-00603-z | doğrulandı |
| B8 | Emzirme-BMI karışması | Japon kohortu: postnatal DDE-tahmini kızlarda 42-ay BMI-z +0.23-0.26/log-artış (0-6/6-12/12-24 ay); MoBa: emzirme-süresi 3-yaş POP-belirleyicisi, çocuk ~%40 anne-üstü | DOI:10.1186/s12940-020-00603-z + PMID:TASLAK+K12f (MoBa-2016) | kısmi-TASLAK + K12f |
| B9 | CHAMACOS-penceresi | Meksika-kökenli kohort: gebelik DDT/DDE anne-serumu yıllar-öncesi maruziyeti yansıtır (DDT-2000'e-kadar kullanım); çocukta ölçülebilir-azalan düzey sürer; büyüme-paterni cinsiyet-bağımlı | DOI:10.1371/journal.pone.0131443 | doğrulandı |
| B10 | Ters-nedensellik-tavanı | kesitsel serum-obezite bağı şişer: obezde büyük-yağ-havuzu + lipoliz-bozukluğu salımı-artırır; serum-tek-zamanlı nedensel-kapanış vermez | DOI:10.1111/obr.12481 + DOI:10.1093/geroni/igy023.1000 | doğrulandı |
| B11 | Geri çekme | B3-B10 için çekilen kayıtta retraction/erratum bayrağı görülmedi; tam-sorgu erişilemedi | 2026-11-04 taraması | TASLAK + K12f |

Not-B: lipofilik-tavan + emzirme-karışması VA-173 serum-trend yorumunu sınırlar; prospektif-adipozite zinciri gerekir.
Not-PMID: DOI/resmi-metin fetch-ile doğrulandı; PMID-eşleşmesi erişilemeyenlerde TASLAK + K12f.

## VERİDEN ÇIKARDIĞIMIZ
- Kayıt-var ama kilo-birincil-DDT-RCT yok: A1-A7 kinetik/diyet/ağırlık-sekonder POP-analizli (A1: NCT01969968; A4: NCT03582722).
- Panel-var: NHANES'te DDT/DDE/HCB/PBDE serum-paneli dönemli + bireysel-LOD kurallı mevcut (A8-A11).
- Stockholm-takvimi doğrulandı: 2001-kabul/2004-yürürlük; DDT Ek-B vektör-kontrol muafiyetli (B1-B2).
- Lipofilik-tavan her-satırda geçerli: kilo-kaybı serumu +2-4%/kg yükseltir; kesitsel-pozitiflik ters-nedensellikli (B3-B6, B10).
- Emzirme-transferi postnatal-karışma yaratır; prenatal-etki tek-başına ayrışmaz (B7-B9).

## YAZAR İDDİASI
- Bariatrik-kinetik yazarları: hızlı-kilo-kaybında lipofilik-POP kana-salinir, metabolik-toparlanmayı köreltebilir (protokol-iddiası, A1).
- Derleme-yazarları: kilo-başına +%2-4 POP-artışı, 12-ay kalıcı; kilo-verme-faydası riskten-büyük (derleme-iddiası, B3).
- Stockholm-metni: DDT-üretim/kullanım vektör-kontrol-dışı elenir; alternatif-araştırma teşvikli (antlaşma-iddiası, B2).
- Kohort-yazarları: erken-yaşam DDE-BMI bağı kızlarda-güçlü, prenatal-postnatal ayrışmaz (kohort-iddiası, B8-B9).
- Bu-kayıt: yazar-iddiasını doğrulamaz; yalnızca kaydı listeler.

## ZAYIFLIKLAR
- Dinamik registry toplam-sayı doğrulanamadı; TASLAK + K12f.
- PMID tam-eşleşmesi + tam-retraction sorgusu erişilemedi; TASLAK + K12f (A12-A13, B11).
- MoBa-2016 PMID-eşleşmesi tamamlanmadı; kısmi-TASLAK + K12f (B8).
- LOD dönem-değişimi (<LOD 1999-2000 → ölçülebilir 2001+) trend-yorumunu sınırlar.
- Fig-sayısı taşınmadı (K12f tavanı).

## BAĞLANTILAR
- NCT01969968 / NCT07126743 / NCT02589756 / NCT03582722 / NCT07560579 / NCT01778868 / CTIS 2023-505116-37-00
- CDC Fourth Report Updated Tables 2018/2021 + Lab28 2003 LOD Tablo-2 + LOD sayfası
- pops.int Overview + UN Treaty XXVII-15 + Stockholm metni Madde 4/26 Ek-B
- DOI:10.1080/10937404.2016.1246391 / DOI:10.1289/ehp.1205485 / DOI:10.1111/obr.12481
- DOI:10.1002/bies.201900237 / DOI:10.1093/geroni/igy023.1000 / DOI:10.1186/s12940-020-00603-z
- DOI:10.1371/journal.pone.0131443 / NCBI NBK379167
