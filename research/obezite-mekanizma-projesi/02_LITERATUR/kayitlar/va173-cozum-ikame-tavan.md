# VA-173 ÇÖZÜM — İKAME-TAVANI + KOHORT-BAĞIMSIZLIK İSKELETİ (TASLAK)

> T364 VA-173 AJAR-çözüm işçisi · TEK-arama-ailesi · registry-alanları + başlık/özet-tavanı YALNIZCA · Fig/Tab çıkarımı YOK → TASLAK, iddia üretmez.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` (calisma-kydi yazımı düzeltildi).
> Kural: ledger/Z/sentez/iddia/INDEX'e dokunulmadı · omurga yeniden okunmadı · İKAME-TAVANI + TEKRAR-TAVANI her satırda işletildi.
> K6: N/A · K7: AÇIK.

---

## KÜNYE
- **Başlık:** VA-173 ikame-tavanı + kohort-bağımsızlık + ülke/SES iskeleti — BPS/BPF-ikame analojisi ve POP-kohort bağımsızlık kontrolü
- **Yazarlar / yıl / dergi:** T364 literatür işçisi / 2026 / kayıt-dosyası (birincil araştırma değil)
- **DOI / PMID:** yok (kayıt-dosyası; aday PMID'ler VERİ tablosunda)
- **Tam metne erişildi mi:** hayır (yalnızca registry-alanları + Europe PMC başlık/özet → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T364 VA-173 ikame-tavan işçisi
- **TEK-arama-ailesi (verbatim, bu turda çalıştırılan YEGÂNE dize):**
  `TITLE_ABS:(DDT OR DDE OR PCB OR "persistent organic pollutant") AND TITLE_ABS:(substitution OR replacement OR BPS OR BPF OR cohort OR country OR SES)`
- **Tekrar-üretim URL'si (Europe PMC REST):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(DDT%20OR%20DDE%20OR%20PCB%20OR%20%22persistent%20organic%20pollutant%22)%20AND%20TITLE_ABS:(substitution%20OR%20replacement%20OR%20BPS%20OR%20BPF%20OR%20cohort%20OR%20country%20OR%20SES)&format=json&pageSize=25&resultType=core`
- **Çalıştırma:** 2026-11-04 · `resultType=core` · `pageSize=25` · ilk-25 başlık/özet dilimi tarandı
- **Dönen / isabet:** **hitCount=1723** (sorgu-anlık iz; `POP` kısaltması + PCB/PFOS gürültüsü taşır — kanıt-sayısı DEĞİL)
- **Doğrulama:** PMID'ler Europe PMC REST `EXT_ID` tekil-çekimle başlık/özet düzeyinde doğrulandı; `PUB_TYPE:"Retraction"` izinde bu kayıttaki çekirdek PMID'lerde geri-çekme bayrağı görülmedi (tam-retraction sorgusu TASLAK-K12f ile işaretli)
- **Kapsam-dışı bırakılanlar:** Fig/Tab sayıları, tam-metin etki-büyüklükleri, ledger/Z-skor/sentez — bu kayda alınmadı

## SINIFLANDIRMA
- **D kodu:** D0 (tarama/iskelet kaydı; etki tahmini üretmez)
- **E kodu:** E4-gözlemsel-tavan · **Gerekçe:** kullanılan doz = yok (maruziyet-kompozisyonu + kohort-bağımsızlık izi) ; insanda ölçülen aralık = registry + başlık/özet düzeyi ; oran = hesaplanamaz (TASLAK)
- **İlgili katman(lar):** L1 (kohort-bağımsızlık) + L2 (serum/idrar-trend + ikame-kompozisyonu)
- **İlgili hipotez kartı/kartları:** H-omurgası kilitli — yeniden okunmadı; zincir çakışırsa mevcut iddia-no'ya bağlanır, bu turda ikinci iddia yazılmadı
- **Rakip model bağlantısı:** M-OBS (gözlemsel çevresel model içi tavan-kontrolü; model-testi değil)
- **Tavan-tanımları (bu kayıtta her satıra işletilir):**
  - **İKAME-TAVANI:** Yasaklanan/azalan analit (DDT/DDE/PCB/PBDE/BPA) düşüşü ≠ toplam-obesojen-yük düşüşü. İkame(ler) (DDT→piretroid; PBDE→OPFR; BPA→BPS/BPF; DEHP→DiNP/DiDP) aynı-kohortta aynı-matriksle eş-zamanlı ölçülmeden "yük bitti" okunamaz.
  - **TEKRAR-TAVANI:** Ön-kayıtlı, doz-eşiği-önceden-kilitli, cinsiyet-hipotezi-önceden-kilitli bağımsız-replikasyon YOKSA tek-kohort sinyali genellenemez.

## TASARIM
- **Model sistemi:** Literatür-iskelet taraması; insan doğum-kohortları (prenatal-POP → çocuk-adiposite) + tekrarlı-kesitsel serum-trendleri + BPS/BPF-ikame analojisi; ülke/SES-katmanı (ABD/İspanya/Faroe/Yunanistan/Çin)
- **n:** tarama n = 1723 başlık/özet (ilk-25 tarandı); Fig/Tab düzeyine inen **yok (0)** — bu kayıt Fig üretmez
- **Süre:** sorguda tarih-filtresi yok; aday dönemleri 1997-2000 kayıt → 2026-yayınlar + 2000-2014 ikame-penceresi + 2001-2016 serum-trend penceresi
- **Maruziyet / müdahale:** yok (gözlemsel iskelet)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok
- **Randomizasyon:** uygulanamaz · **Körleme:** katılımcı — / uygulayıcı — / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** (i) aynı-kohortta POP-düşüş × ikame-artış × adiposite-joint-modeli VAR MI? (ii) CHAMACOS/INMA/Faroe birbirinden bağımsız ülke/SES mi, aynı-popülasyon çift-sayımı var mı?
- **Ölçüm yöntemi:** Europe PMC REST `hitCount` + başlık/özet taraması; PMID `EXT_ID` doğrulama; registry-no sayfa-başlığı kontrolü
- **Kayıt (registry) no ve protokol uyumu (K9 — sonlanım kayması var mı?):** Aşağıdaki registry-alanları başlık-düzeyinde doğrulandı, kilo-birincil DDT-RCT kaydı YOK (sonlanım-kayması değil, kayıt-yokluğu): NCT01969968 / NCT07126743 / NCT02589756 / NCT03582722 / NCT07560579 / NCT01778868 / CTIS 2023-505116-37-00 — hepsi kinetik/gözlemsel/diyet-müdahale-sekonder-POP-analizli; DDT/DDE-ağırlıklı kilo-birincil RCT YOK.

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (iskelet-taraması).
Hücre çalışması ise (§3.4): uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok* — BU KAYITTA Fig/Tab SAYISI YOK (başlık/özet + registry-alanları YALNIZCA; her satırda tavan işletildi)

| # | Kayıt (registry / başlık-özet düzeyi) | Ülke / SES / kohort (bağımsızlık hanesi) | İKAME-TAVANI (satır-tavanı) | TEKRAR-TAVANI (satır-tavanı) | Kaynak (Fig YOK — başlık/özet + tarih) |
|---|---|---|---|---|---|
| S1 | Warner 2014 (9y) + 2017 (12y) + 2013 (7y) CHAMACOS — prenatal DDT/DDE → çocuk-BMI (erkek-baskın sinyal, özet-düzeyi) | ABD-Salinas, Meksika-kökenli düşük-gelirli tarım-toplumu; n 270/261/240; bağımsız-kohort (Menorca/Faroe ile kişi-çakışması YOK) | İKAME-TAVANI: DDT/DDE-düşüş × piretroid/OPFR/BPS/BPF eş-ölçümü YOK → "yük bitti" okunamaz | TEKRAR-TAVANI: cinsiyet-hipotezi-önceden-kilitli bağımsız-replikasyon YOK; 7y-null→9/12y-erkek yönü tek-kohort-içi | PMID 24722999 / 28917205 / 23512307 — Europe PMC başlık/özet 2026-11-04 |
| S2 | Valvi 2012 INMA-Menorca — kord PCB/DDE/DDT → 6.5y-overweight (RR 1.70/1.67 özet-düzeyi, TASLAK-sayı) | İspanya-Menorca ada-kohortu; n 344; düşük-SES-değil, Akdeniz-diyet bağlamı; CHAMACOS/Faroe ile bağımsız | İKAME-TAVANI: PCB/DDE yanında BPS/BPF/piretroid/OPFR ölçümü YOK → ikame-karışması dışlanamaz | TEKRAR-TAVANI: DDE-T2-anlamlı/T3-null non-monoton + kız-baskın (CHAMACOS-erkek ile yön-tutarsız) → tam-replikasyon DEĞİL | PMID 22027556 — Europe PMC başlık/özet 2026-11-04 |
| S3 | Tang-Péronard 2014 Faroe — maternal PCB/DDE → 5/7y-BMI/ΔBMI/bel (fazla-kilolu-anneli-kızda yoğun, özet-düzeyi) | Faroe Adaları deniz-ürünü-yüksek arka-plan; n 561/539; bağımsız (coğrafya + diyet + SES farklı) | İKAME-TAVANI: PCB/DDE/HCB/MeHg yüksek-korelasyonlu; ikame-alev-geciktirici/pestisit ayrışması YOK → atıf-kirliliği tavanı | TEKRAR-TAVANI: etki yalnızca fazla-kilolu-anneli-kız alt-grubunda; erkek + normal-kilolu-anne null → bağımsız-ön-kayıtlı-tekrar YOK | PMID 24153349 — Europe PMC başlık/özet 2026-11-04 |
| S4 | Karachaliou 2026 Rhea-Girit — emzirme-süresi + yerleşim × OC/PCB çocuk-maruziyeti longitudinal (başlık/özet) | Yunanistan-Girit Rhea-kohortu; yeni-ülke (önceki üçten bağımsız); emzirme-transferi penceresi | İKAME-TAVANI: emzirme = postnatal-ikame-maruziyet yolu; prenatal-postnatal ayrışması YOK → ikame-tavanı AÇIK | TEKRAR-TAVANI: sonlanım maruziyet-düzeyi (adiposite-joint DEĞİL) → VA-173 adiposite-replikasyonu sayılmaz | PMID 42956633 (DOI 10.1016/j.envint.2026.110583) — başlık/özet 2026-11-04 |
| S5 | Yao 2026 Wuhan-Zhuhai — serum PCB → öngörülen-10y-ASCVD-riski (kesit + longitudinal, adiposite DEĞİL) | Çin Wuhan-Zhuhai kohortu; yeni-ülke/SES (Asya-kentsel-mesleki); önceki Avrupa/ABD kohortlarından bağımsız | İKAME-TAVANI: PCB-ASCVD ilişkisi adiposite-joint DEĞİL → POP-yük × kilo-eklemi kurulamaz | TEKRAR-TAVANI: VA-173 adiposite-sonlanımı taşımaz → tekrar-hanesine giremez | PMID 42700667 (DOI 10.1016/j.envint.2026.110493) — başlık/özet 2026-11-04 |
| S6 | Perry 2026 Faroe-sperm — in-utero/çocukluk OC/PFAS → erişkin-sperm-aneuploidi (başlık/özet) | Faroe 1986-87 doğum-kohortu (S3'ten farklı doğum-dönemi + farklı sonlanım); ülke aynı, soru farklı → adiposite-bağımsızlığına katkı YOK | İKAME-TAVANI: PFAS + OC-karışımı; ikame-ayrışması YOK | TEKRAR-TAVANI: sonlanım aneuploidi (adiposite DEĞİL) → tekrar sayılmaz | PMID 42067914 / PMCID PMC13281659 — başlık/özet 2026-11-04 |
| S7 | Li 2022 NHANES serum-OCP-trendi — DDE 444.53→198.97 / DDT 6.36→2.96 ng/g-lipid (özet-alıntı, TASLAK-K12f) | ABD-genel-popülasyon tekrarlı-kesitsel; n 12,421 (6 cycle); kohort-bağımsızlık sorusuna doğrudan-girmez (trend-kanıtı) | İKAME-TAVANI: DDT/DDE-düşüş VAR ama piretroid/OPFR/BPS/BPF aynı-modelde YOK → toplam-yük düşüşü hükmü YASAK | TEKRAR-TAVANI: tekrarlı-kesitsel + havuz-serum → birey-içi boyuna-tekrar DEĞİL | PMID 35409545 / PMCID PMC8997618 — özet + MDPI-açık-önbellek 2026-11-04, Fig-görsel TASLAK-K12f |
| S8 | BPS/BPF-ikame analojisi — Ye 2015 (BPA-GM düşüş + BPS %25→%74) + Lehmler 2018 (NHANES 2013-14 BPS/BPF ubikiter) | ABD-convenience (n 616) + ABD-NHANES (n 2676); VA-173 POP-kohortlarından ülke-kesişir-kişi-bağımsız (farklı-örneklem) | İKAME-TAVANI (ana-hüküm): BPA-düşüşüne karşılık BPS/BPF-yükselişi KANITLI → POP-düşüşünün ikamesiz-okunması YASAK; VA-173 kohortlarında eş-zamanlı BPS/BPF/piretroid/OPFR ölçümü YOK → tavan VA-173'e taşınır | TEKRAR-TAVANI: analoji-kohortu (VA-183 alanı) → VA-173 adiposite-tekrarı sayılmaz | PMID 26360019 / 29978145 — başlık/özet 2026-11-04 |
| R1-R7 | Registry-alanları: NCT01969968 / NCT07126743 / NCT02589756 / NCT03582722 / NCT07560579 / NCT01778868 / CTIS 2023-505116-37-00 (hepsi kinetik/gözlemsel/sekonder-POP) | Ülke/SES: çok-merkezli ABD/Avrupa kayıtları; kohort-bağımsızlık sorusuna prospektif-adiposite-kanıtı VERMEZ (kayıt-var-sonuç-yok) | İKAME-TAVANI: hiçbir kayıtta POP × ikame-Paneli × kilo-birincil-joint-protokol YOK | TEKRAR-TAVANI: kayıt-var-tamamlanmış-joint-sonuç YOK → tekrar-kapısı AÇIK kalır | ClinicalTrials.gov + CTIS başlık-düzeyi 2026-11-04 |

- **Dağılım ölçüsü:** yok (Fig/Tab çıkarımı yapılmadı; TASLAK)
- **Baz değer (baseline) ve mutlak ölçek (K8):** verilemedi — K8 karşılanamadı; bu kayıt D0-tavanında kalır (S7/S8 mutlakları yalnızca özet-alıntı izidir, tablo-sayısı DEĞİL)
- **Doz–yanıt (K4):** yok (başlık/özet-tavanı doz-eğrisi kuramaz)
- **Zaman seyri:** kurulamaz (ülke-düzeyi POP-ikame × obezite ortak-serisi YOK)
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** tarama-kapsamı: 1723 isabetin 25'i tarandı (%1.5); 1698'i açılmadı (kapsam-dışı, eksiklik DEĞİL — TEK-aile kuralı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (Fig okunmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor (iskelet-hükmü):** Üç çekirdek-kohort (S1-S3) kişi-düzeyinde birbirinden BAĞIMSIZDIR (farklı ülke + farklı dönem + farklı SES/diyet: Salinas-düşük-gelirli-Latina-tarım / Menorca-Akdeniz-ada / Faroe-deniz-ürünü-İskandinav). Yeni-ülke sinyalleri (S4-Girit, S5-Çin) coğrafi-yayılımı büyütür ama adiposite-joint-tekrarı VERMEZ. Serum-trend (S7) POP-düşüşünü gösterir; ikame-analojisi (S8) BPA→BPS/BPF geçişini kanıtlar → POP-düşüşünün ikamesiz-okunması YASAKLANIR.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) `hitCount=1723` kilo-sinyali DEĞİLDİR (çoğunluk gürültü + kardiyo/üreme/karaciğer sonlanımları); (ii) ülke-farklılığı = bağımsız-replikasyon DEĞİLDİR (doz-kesimi + cinsiyet-yönü + sonlanım tutarsız: erkek-baskın vs kız-baskın vs alt-grup-yoğun); (iii) ayrı-yayınlanan trendlerin (S7 + obezite-prevalans) yan-yana-konması eklemli-analiz DEĞİLDİR (EKLEMLİ≠AYRI); (iv) BPS/BPF-analojisi (S8) VA-173 POP-etkisini KANITLAMAZ, yalnızca tavanı taşır.
- **Nedensellik etiketi (K6):** N/A — **Gerekçe:** Fig/Tab düzeyinde sayı çıkarımı yapılmadı (registry + başlık/özet-tavanı); TASLAK iskelet nedensellik işletmez.
- **Ters nedensellik kontrolü (K7):** AÇIK (kapatılamadı) — **Gerekçe:** lipofilik-sekestrasyon (kilo-verince-serum-artışı +2-4%/kg) + emzirme-transferi (prenatal-postnatal yüksek-korelasyon) hiçbir satırda ayrıştırılmadı; maternal-prepregnancy-BMI-ayarı tavanı kapatmaz; S4 emzirme-karışmasını doğrular yönde (başlık-düzeyi).
- **İnsana çeviri mesafesi:** kurulamaz — veri yok (TASLAK).
- **Substitüsyon-hükmü (bu kaydın cevabı):** BULUNAMADI — aynı-kohortta POP-trendi × ikame-trendi (piretroid/OPFR/BPS/BPF) × adiposite-joint-modeli bu TEK-ailede **0 (sıfır)**. İkame-YÜKÜ sorusu AJAR-borcu olarak kalır.
- **Bağımsızlık-hükmü (bu kaydın cevabı):** KİŞİ-BAĞIMSIZLIK VAR, HÜKÜM-BAĞIMSIZLIĞI YOK — kohortlar farklı-kişi/farklı-ülke/SES ama yön/alt-grup/doz-kesimi tutarsız + ön-kayıtlı-kilitli-tekrar YOK → TEKRAR-TAVANI aşılamaz.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Warner/Valvi/Tang özet-cümleleri (S1-S3):** "prenatal-POP may/support obesogen hypothesis, sex-modified, need-follow-up" — nedensellik iddiası YOK, yazar-ihtiyatı VAR (bu kayıt doğrulamaz).
- **Li 2022 (S7):** "yasaklardan ~30-yıl-sonra OCP-düşüşü, düzenleme işledi" — adiposite-iddiası TAŞIMAZ.
- **Ye 2015 / Lehmler 2018 (S8):** "BPA-azalırken BPS/BPF-artabilir, ulusal-temsili-doğrulama gerekir" — risk-sıralaması YOK.
- **Rhea/Wuhan/Faroe-sperm (S4-S6):** maruziyet-tanımlayıcı + farklı-sonlanım iddiaları; VA-173 adiposite-sorusuna taşınamaz.
- **Veriyle uyumlu mu:** değerlendirilemez (TASLAK — Fig YOK).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** TEK-aile + başlık/özet-tavanı: tam-metinde-geçen ikame/joint-seriler kaçmış olabilir; 1723'ün 1698'i açılmadı (kural-gereği kapsam-dışı); registry-toplam-sayı dinamik-doğrulanamadı (TASLAK-K12f).
- **İstatistik sorunları:** `hitCount` sorgu-anlık-izdir, kanıt-sayısı değildir; LSGM/medyan alıntıları (S7/S8) özet-düzeyidir, tablo-sayısı sayılmaz; alt-grup-etkileşimleri (cinsiyet × maternal-BMI × ülke/SES) çoklu-test-düzeltmesizdir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (Fig-dışı iskelet; K12f tavanı).
- **Tekrarlanabilirlik (K10):** TEK-dize + URL + `hitCount=1723` + PMID `EXT_ID` başlık/özet-doğrulamaları + tarih (2026-11-04) verildi; Europe PMC REST ile tekrarlanabilir. Bağımsız-tekrar (ön-kayıtlı-kilitli) BULUNAMADI.
- **Tavan-uyarıları:** İKAME-TAVANI her satırda (S1-S8, R1-R7); TEKRAR-TAVANI her satırda; KESİTSEL≠PROSPEKTİF + PENCERE-TAVANI + EKLEMLİ≠AYRI korunur.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK iskelet; iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler (Fig-çıkarımı sonraki-iş, bu kayıt açmadı):** PMID 42956633 (Rhea-emzirme) / 42700667 (Wuhan-PCB-ASCVD) / 42067914 (Faroe-sperm) / 35409545 (Li-NHANES-trend) / 26360019 (Ye-BPS) / 29978145 (Lehmler-NHANES-ikame) + S1-S3 çekirdek-kohort tam-metinleri
- **Açtığı veri açığı (VA-173 AJAR-borcu):** (1) aynı-kohortta legacy-POP × ikame (piretroid/OPFR/BPS/BPF) × adiposite-joint-serisi YOK; (2) ön-kayıtlı, doz-eşiği + cinsiyet-hipotezi-kilitli bağımsız-replikasyon YOK; (3) ülke/SES-tabakalı PAF tahmini YOK; (4) maternal-lipid-dinamikleri + emzirme-ayarlı lipofilik-tavanı-kapatan kohort YOK
- **Omurga kilidi:** H-omurgası yeniden okunmadı; defter/ledger/Z-skor/senteze dokunulmadı

---
- **Birim:** iskelet-taraması (doğrudan Fig yok) · **Evren:** Europe PMC TEK-aile (1723 isabet / ilk-25 başlık-özet) + registry-alanları (7 kayıt) · **Dönüm:** ikame-joint 0 + kişi-bağımsızlık VAR / hüküm-bağımsızlığı YOK
- **Arama damgası:** TEK-dize + URL yukarıda verbatim, 2026-11-04 · **Statü:** TASLAK (registry + başlık/özet-tavanı; K6 N/A + K7 AÇIK)
