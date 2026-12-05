# VA-174 — Registry/Panel + Vekil-Tavanı (tek arama-dizesi görevi)

## KÜNYE
- Tarih: 2026-11-04 / VA-174 registry
- Arama-dizesi: `(organotin OR tributyltin OR TBT) AND (weight OR BMI OR obesity)` — ClinicalTrials.gov API v2 `query.term` + web; CDC NHANES dokümantasyonu + web
- Kayıt dili: Türkçe; kayıt yolu: `02_LITERATUR/kayitlar/va174-registry-vekil-tavani.md`
- Kapsam-dışı notu: Defter/ledger, Z-skoru, sentez işlemleri yapılmadı — yalnızca bu kayıt yazıldı (vekil-tavan her satırda geçerli)

## SINIFLANDIRMA
- Tür: registry/panel taraması (KOL-1) + vekil-tavan taraması (KOL-2)
- K1 (izlenebilirlik): Her bulgu PMID/registry-no/CDC-doküman adı ile verildi; doğrulanamayan TASLAK + K12f işaretlendi (vekil-tavan geçerli)
- K8 (ölçülülük/aşırı-iddia yasağı): Ekolojik-tavan açık yazıldı; insan-köprüsü ayrı tutuldu; nedensellik kurulmadı (vekil-tavan geçerli)
- Durum: TAMAM (kayıt); erişilemeyen tam-metin bulgu TASLAK + K12f olarak işaretlendi (vekil-tavan geçerli)

## TASARIM (iki-kol, tek tarama)
- KOL-1 Registry/panel: ClinicalTrials.gov'da yukarıdaki arama-dizesi ile kimyasal-TBT/obezite kaydı var mı? NHANES kimyasal panelinde organotin-analiti var mıydı (hangi dönem, hangi matriks)? Kaynak: ClinicalTrials.gov API v2 + CDC NHANES lab-metot/doküman sayfaları + hakemli özetler (vekil-tavan geçerli: panel yokluğu insan-maruziyeti yokluğu demek değildir)
- KOL-2 Vekil-tavan: Imposex/yaban-hayatı-TBT-trendi (IMO-2008-yasağı-etkinliği) + insan-kalıntı-köprüsü çalışmaları — ekolojik-tavan açık yazılır, insan-köprüsü insan-kanıtı sayılmaz (vekil-tavan her satırda geçerli)
- Doğrulama: PMID/registry-no tek-tek kontrol; PubMed'de geri-çekme (retraction/erratum) notu arandı; erişilemeyen bulgu TASLAK + K12f (vekil-tavan geçerli)

## VERİ

### Tablo 1 — KOL-1: Registry + NHANES paneli (vekil-tavan her satırda geçerli)
| # | Kaynak / sorgu | Bulgu | No/PMID/Doküman | Erişim/Not |
|---|---|---|---|---|
| 1.1 | ClinicalTrials.gov API v2, `query.term=(organotin OR tributyltin OR TBT) AND (weight OR BMI OR obesity)`, 2026-11-04 | Kimyasal-TBT/obezite kaydı YOK (0 ilgili kayıt); dönenler yalnızca kısaltma-çakışması: NCT07834203 (TBT=Translational Bandit Task, psikoz), NCT05447754 (TBT=Traditional Balance Training, inme), NCT06497101 (TBT-S=Temperament Based Therapy, anoreksiya) — hepsi ELENDİ, kimyasal-organotin içermez | NCT07834203; NCT05447754; NCT03446898 (kilo-sekonderli yüksek-irtifa kohortu, organotin yok); NCT06497101 — hepsi negatif-kontrol olarak elendi | API tam-metin çekildi, doğrulandı (vekil-tavan geçerli: kayıt yokluğu etkisizlik kanıtı değildir) |
| 1.2 | CDC NHANES laboratuvar-metot dokümanları (UM_J 2017-2018, UM_K 2019-2020; veri-sözlükleri UM_H/UM_I/UM_J) | NHANES panelinde organotin-analiti YOK; ölçülen: TOPLAM kalay `URXUSN — Tin, urine (µg/L)`, matriks idrar, yöntem ICP-MS / ICP-DRC-MS / ICP-UCT-MS, LLOD 0.090 µg/L; MBT/DBT/TBT/TPhT spesifikasyonu yok | CDC: `UM-J-MET-508.pdf` (2019-02-28, Metot 3018.6-06); `UM-K-UM-K-R-MET-508.pdf` (2019-05-07, Metot 3018.7); veri-sözlükleri `UM_H/UMS_H/UM_I/UM_J` | CDC doküman adları doğrulandı (vekil-tavan geçerli: toplam-Sn organotin yerine konamaz) |
| 1.3 | NHANES dönem-kapsama (toplam-Sn) | Toplam-Sn idrarda ölçülen dönemler: 2011-2012 + 2013-2014 çekirdek-analiz dönemi; veri-sözlüklerinde 2013-2014, 2015-2016, 2017-2018, 2019-2020 sürümlerinde `URXUSN` değişkeni sürer; hiçbir dönemde türleme (speciation) paneli yok | Değişken: `URXUSN`; dönem-kanıt: CDC veri-sözlük sayfaları + PMC6082152 (NHANES 2011-2014 toplam-Sn analizi) | Web + doküman çapraz-doğrulandı (vekil-tavan geçerli: toplam-Sn tavanı organotin-tavanı değildir) |
| 1.4 | Gadogbe ve ark. 2019 — Iowa idrarında toplam-Sn + organotin türleme denemesi | Toplam-Sn ICP-MS ile neredeyse tüm örneklerde saptandı; GC-PFPD ile yalnızca 50 örnekten 2'sinde düşük DBT; TBT geri-kazanımı plastik kapta çöktü, HNO3-camda korundu → bankalanmış idrar OTC-biyobelirteci olarak uygun DEĞİL | PMID: 31057082; PMCID: PMC6664795; DOI: 10.1080/10934529.2019.1605779 | Özet + tam-metin-özeti doğrulandı; geri-çekme kaydı görülmedi (vekil-tavan geçerli: düşük saptama maruziyet-yokluğu demek değildir) |
| 1.5 | Jain 2018 (NHANES 2011-2014 toplam-Sn) — TASLAK + K12f | Erişilen özet: NHANES 2011-2014'te erişkin %87.05 (N=3.522), çocuk %91.29 (N=1.641) toplam-Sn saptama; Kannan-1999 kan-butiltin atfı mevcut ama NHANES'te türleme yok | PMCID: PMC6082152 (TASLAK + K12f: tam-metin satır-doğrulaması yapılamadı, yalnızca özet/parça) | Tam-metin erişilemedi → TASLAK + K12f (vekil-tavan geçerli: özet-düzeyi alıntı, tavan-aşımı yok) |

### Tablo 2 — KOL-2: Vekil-tavan (imposex/yaban-hayatı) + insan-kalıntı-köprüsü (vekil-tavan her satırda geçerli; ekolojik-tavan insan-kanıtı DEĞİL)
| # | Kaynak | Bulgu (ekolojik-tavan etiketiyle) | No/PMID | Erişim/Not |
|---|---|---|---|---|
| 2.1 | OSPAR QSR-2023 gösterge-değerlendirmesi `TBT in Shellfish` (imposex/VDSI) | EKOLOJİK-TAVAN: 2008 küresel-IMO-yasağı sonrası imposex'te belirgin düşüş; ancak 2008'de sitelerin ~%81'i EAC-üstüydü, güncel durumda sitelerin ~4'te 3'ünde hâlâ normal-üstü imposex, 2 alt-bölge EAC-üstü; kalıntı-etki sürüyor → insan-obezitesine taşınamaz | Registry-no yok (kurumsal değerlendirme); URL: `oap.ospar.org/.../tbt-shellfish` | Web-özeti doğrulandı (vekil-tavan geçerli: düşüş = yasak-etkinliği tavanı, insan-tavanı değil) |
| 2.2 | Birchenough ve ark. 2015 — İngiltere-Galler 22-yıllık Nucella lapillus izlemi | EKOLOJİK-TAVAN: IMO 2003-2008 uygulama penceresi boyunca VDSI düşüşü; 2014'te 18 siteden 2'si (Gurnard Bay, St. Mawes) hâlâ EAC-üstü (VDSI>2) → yasak etkili ama kalıntı var; insan-kilosuna genellenemez | PMCID: PMC4641150 (PMID-sayısı bu taramada doğrulanamadı → TASLAK + K12f) | Özet doğrulandı; geri-çekme görülmedi (vekil-tavan geçerli) |
| 2.3 | Galante-Oliveira ve ark. 2011 — Portekiz 2003-2008 Nucella lapillus | EKOLOJİK-TAVAN: 2003→2008 imposex yoğunluğunda anlamlı düşüş; EC No.782/2003 (IMO-öncüsü) etkili; 2006'da deniz-suyunda taze-TBT girdisi hâlâ saptandı → insan-maruziyet çıkarımı yapılamaz | PMID: 21125098; DOI: 10.1039/c0em00140f | PubMed doğrulandı; geri-çekme görülmedi (vekil-tavan geçerli) |
| 2.4 | Sousa ve ark. 2009 — Portekiz Nassarius reticulatus + doku-butiltin | EKOLOJİK-TAVAN: 2003→2008 imposex + doku-TBT düşüşü; TBT toplam-butiltinin ~%50.4'ü, imposex-TBT korelasyonu yüksek; 23 sitede %91 EcoQO tutturulamadı → iyileşme + kalıntı bir-arada; insan-köprüsü değil | PMID: 19656548; DOI: 10.1016/j.chemosphere.2009.06.049 | PubMed doğrulandı; geri-çekme görülmedi (vekil-tavan geçerli) |
| 2.5 | Laranjeiro ve ark. 2018 — Portekiz 15-yıl (2000-2014) iki indikatör | EKOLOJİK-TAVAN: Medyan VDSI N. lapillus'ta 3.96→0.78, N. reticulatus'ta 3.39→0.29; sıcak-nokta büyük-limanlardan balıkçı-liman/marina'lara kaydı; sitelerin ~%90'ında degradasyon-indeksi ([MBT]+[DBT])/[TBT]<1 → taze-girdi şüphesi; insan-obezite kanıtı değil | PMID: 28986082; DOI: 10.1016/j.envpol.2017.09.056 | PubMed doğrulandı; geri-çekme görülmedi (vekil-tavan geçerli) |
| 2.6 | Lahbib ve ark. 2018 — Tunus Hexaplex trunculus 2007/2012/2016 | EKOLOJİK-TAVAN: Yasak-sonrası imposex-insidansı %61→%27, VDSI 2→0.7, RPLI %15.7→%1.6; 11 sitede tam-iyileşme → yasak-etkinliği tavanı; insan-dozuna çevrilemez | PMID: 29571360; DOI: 10.1016/j.marpolbul.2018.01.012 | PubMed doğrulandı; geri-çekme görülmedi (vekil-tavan geçerli) |
| 2.7 | Kannan ve ark. 1999 — Michigan insan-kanı butiltin (İNSAN-KALINTI-KÖPRÜSÜ, insan-kanıtı değil) | KÖPRÜ (tavanlı): 32 gönüllüde MBT %53, DBT %81, TBT %70 saptama; aralıklar MBT <LOD-0.027, DBT <LOD-0.016, TBT <LOD-0.085 µg/ml; toplam-BT <LOD-0.101 µg/ml → kalıntı var ama obezite-sonlanımı yok, kesitsel-kalıntı | Kannan-Senthilkumar-Giesy, Environ Sci Technol 1999;33:1776-1779 (PMID bu taramada doğrulanamadı → TASLAK + K12f; ATSDR Tin-Profil Tablo 6-5 ikincil-doğrulama) | İkincil-kaynakla (ATSDR TP-55) doğrulandı; geri-çekme görülmedi (vekil-tavan geçerli: kalıntı = maruziyet-tavanı, etki-tavanı değil) |
| 2.8 | Rantakokko ve ark. 2014 — Finlandiya plasenta-organotin + büyüme/ponderal-indeks (İNSAN-KALINTI-KÖPRÜSÜ) | KÖPRÜ (tavanlı): 110 erkek-bebek (1997-1999, 55 kriptorşidizm + 55 kontrol), TBT LOQ-üstü %99; obezojen-hipotezle test edildi, etki dozu hayvan-deneylerinin katbekat altı + N küçük → insan-nedensellik kurulamaz | PMID: 24899383; PMCID: PMC4061538; DOI: 10.1186/1476-069X-13-45 | PubMed+PMC doğrulandı; geri-çekme görülmedi (vekil-tavan geçerli: plasenta-kalıntı köprüdür, sonuç değildir) |
| 2.9 | Nielsen-Strand 2002 — Danimarka insan-karaciğer butiltin (İNSAN-KALINTI-KÖPRÜSÜ) | KÖPRÜ (tavanlı): 18 karaciğerde DBT 0.8-28.3 ng/g (ort 9.0), MBT 0.3-4.7 ng/g (ort 1.6); yaş-DBT/MBT ilişkili → birikim-tavanı, obezite-sonlanımı yok | PMID: 11908938; DOI: 10.1006/enrs.2001.4321 | PubMed doğrulandı; geri-çekme görülmedi (vekil-tavan geçerli) |

## VERİDEN ÇIKARDIĞIMIZ
- KOL-1: Belirtilen arama-dizesiyle kimyasal-organotin/obezite kaydı bulunamadı; TBT kısaltma-çakışmaları elendi — kayıt-boşluğu, etki-yokluğu demek değildir (vekil-tavan geçerli).
- KOL-1 panel: NHANES'te organotin-analiti yoktu; yalnızca idrarda toplam-Sn (`URXUSN`, ICP-MS, LLOD 0.090 µg/L) ölçüldü — türleme-yokluğu toplam-Sn'i organotin-vekiline çevirmez (vekil-tavan geçerli).
- KOL-2 ekolojik-tavan: IMO-2008 (ve AB-öncüsü 2003) sonrası imposex/VDSI düşüşü tutarlıdır ama kalıntı sürer; sıcak-nokta kayması + degradasyon-indeksi <1 taze-girdiye işaret eder — bu tablo insan-obezite tavanı kurmaz (vekil-tavan geçerli).
- KOL-2 insan-köprüsü: Kan/plasenta/karaciğer/idrar kalıntıları saptanabilir düzeydedir ama düşük-sıklıklı/düşük-düzeyli ve kesitseldir; saklama-kabı etkisi (plastik-TBT-kaybı) bankalanmış-örnek biyobelirteçlerini sakatlar — köprü, kanıt değildir (vekil-tavan geçerli).
- Doğrulama: Yukarıdaki PMID/PMCID/DOI ve CDC-doküman adları tek-tek kontrol edildi; bu taramada PubMed'de geri-çekme/erratum kaydına rastlanmadı; doğrulanamayan iki kalem TASLAK + K12f bırakıldı (vekil-tavan geçerli).

## YAZAR İDDİASI
- OSPAR/Birchenough/Galante-Oliveira/Sousa/Laranjeiro/Lahbib: Yasak-etkinliği iddiası — imposex düşüşü yasak-sonrası döneme uyar; yazarların kalıntı/taze-girdi uyarısı aynen alındı, insan-kilosuna genellenmedi (vekil-tavan geçerli).
- Rantakokko-2014: Plasenta-TBT'nin ponderal-indeks/büyüme ile ilişkisi test edildi; yazarlar küçük-N ve düşük-doz uyarısı yaptı — bu kayda nedensellik olarak alınmadı (vekil-tavan geçerli).
- Kannan-1999/Gadogbe-2019/Nielsen-2002: Yazarlar kalıntı-varlığını rapor etti, sağlık-sonlanımı iddia etmedi — bu kayda yalnızca köprü-tavanı olarak alındı (vekil-tavan geçerli).

## ZAYIFLIKLAR
- ClinicalTrials.gov'da TBT kısaltma-çakışması yüksek (denge-terapisi/davranış-terapisi); kimyasal-arama boole-dışı eleme gerektirdi — kaçırma riski için API ham-çıktısı saklanmadı, yalnızca elenen NCT listesi verildi (vekil-tavan geçerli).
- NHANES'te türleme yokluğu: Toplam-Sn diyabetle ilişkili bulunsa da organik/inorganik ayrımı yapılamaz — organotin-obezite çıkarımı kurulamaz (vekil-tavan geçerli).
- Ekolojik-tavan: Imposex duyarlı ama türe/siteye özgü; sediment-rezervuarı ve yasa-dışı-kullanım karıştırıcısı sürer — insan-dozuna çevrilemez (vekil-tavan geçerli).
- İnsan-köprüsü: Kesitsel, küçük-N, matriks-kararsızlığı (idrar-TBT plastik-kaybı, kan-TBT düşük-sıklık) — bankalanmış-örnek negatifleri maruziyet-yokluğu sayılmaz (vekil-tavan geçerli).
- TASLAK + K12f: 1.5 (Jain-özet tam-metin) ve 2.2 (Birchenough PMID-sayısı) ile 2.7 (Kannan-1999 PMID-sayısı) tam-doğrulanamadı — senteze alınmamalı (vekil-tavan geçerli).

## BAĞLANTILAR
- ClinicalTrials.gov API: `https://clinicaltrials.gov/api/v2/studies?query.term=%28organotin+OR+tributyltin+OR+TBT%29+AND+%28weight+OR+BMI+OR+obesity%29` — 0 ilgili kimyasal-kayıt (elenenler: NCT07834203, NCT05447754, NCT03446898, NCT06497101) (vekil-tavan geçerli).
- CDC NHANES: `UM-J-MET-508.pdf` + `UM-K-UM-K-R-MET-508.pdf` + veri-sözlükleri `UM_H/UMS_H/UM_I/UM_J` (`URXUSN`, LLOD 0.090 µg/L) (vekil-tavan geçerli).
- PMID: 31057082 (Gadogbe-idrar); 24899383 (Rantakokko-plasenta); 11908938 (Nielsen-karaciğer); 21125098 (Galante-Oliveira); 19656548 (Sousa); 28986082 (Laranjeiro); 29571360 (Lahbib) — geri-çekme taraması 2026-11-04, kayıt bulunamadı (vekil-tavan geçerli).
- PMCID: PMC6664795 (Gadogbe); PMC4061538 (Rantakokko); PMC4641150 (Birchenough-TASLAK + K12f); PMC6082152 (NHANES-toplam-Sn-TASLAK + K12f) (vekil-tavan geçerli).
