# ÇALIŞMA KAYDI ŞABLONU — T457 VA-hipotalamus AgRP-eksitatör yeniden-kablolama (tek-kaynak / figür+supplement)

> Kopya → `02_LITERATUR/kayitlar/vaH-agrp-L3.md` olarak kaydedildi.
> **Kural K1:** "VERİ" sayılarla dolduruldu (sayılar Fig lejand/metinden; abstract'tan sayı ALINMADI) → kayıt taslak değildir.
> Arama dizesi (2020–2026): `AgRP glutamatergic excitatory rewiring perineuronal net digestion high-fat diet` — PubMed E-utilities exact-AND `count=0` döndü; EN İYİ-1 yakın-aday olarak AgRP-glutamaterjik yeniden-kablolamanın devre-spesifik nedensel kanıtı seçildi. PNN-digesyon + HFD ayakları bu kaynakta YOK (bilerek eksik bırakıldı, uydurulmadı).
> Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümündedir.

---

## KÜNYE
- **Başlık:** A synaptic amplifier of hunger for regaining body weight in the hypothalamus.
- **Yazarlar / yıl / dergi:** Grzelka K, Wilhelms H, Dodt S, Dreisow ML, Madara JC, Walker SJ, Wu C, Wang D, Lowell BB, Fenselau H / 2023 / Cell Metab 35(5):770–785.e5
- **DOI / PMID:** 10.1016/j.cmet.2023.03.002 / PMID 36965483 / PMCID PMC10160008 (NIHMS1882224 author manuscript)
- **Tam metne erişildi mi:** evet (PMC tam-metin: Summary/Introduction/Results Fig 1–6 lejandları + Results metni okundu; abstract VERİ olarak KULLANILMADI → kayıt **taslak değildir**)
- **Supplement okundu mu:** evet — ana-metin atıflarıyla doğrulandı: Fig S1A,B (ChR2 hedefleme + NPY-hrGFP kimliği + 43/57 ve 32/39 deteksiyon) + S1C (AMPAR/NMDAR) + S2A (açlık-şeması) + S2B/S3A/S3B (hM3Dq-Fos/beslenme kontrolleri) + S4A,B,C (CMP/CR Fos/sEPSC + CR-şeması) + S5A,B (fiber-yerleşimi) + S6A,B (mCherry/MK-801 kontrolleri) + STAR-Methods atıflı; supplementten sayı UYDURULMADI
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T457 vaH-agrp-L3

## SINIFLANDIRMA
- **D kodu:** D2 (fare hipotalamus devresi: ex vivo dilim elektrofizyolojisi + in vivo opto/kemogenetik + beslenme/ağırlık — preklinik hayvan)
- **E kodu:** E3 · **Gerekçe:** kullanılan doz = devre-manipülasyonları (ChR2 473 nm 5 ms + HFpS 50 Hz 10 dk; hM3Dq/CNO + hGlyR/IVM IP; NMDAR-blokajı D-AP5 ex vivo + MK-801 in vivo; açlık 16-saat/overnight + CR %75 1-hafta + CMP ~3.8–4 g/gün 6-gün) ; insanda ölçülen aralık = YOK (opto/kemogenetik insan-eşdeğeri yok; beslenme-protokolleri insan-diyeti değil) ; oran = hesaplanamaz (birim-uyumsuzluğu → muhafazakâr E3)
- **İlgili katman(lar):** L3 (nöronal devre/sinaptik plastisite — PVH→AgRP glutamaterjik; dosya-adı katmanı)
- **İlgili hipotez kartı/kartları:** VA-hipotalamus T457 (AgRP-eksitatör yeniden-kablolama)
- **Rakip model bağlantısı:** M-EBM (açlık-sürücüsü/enerji-dengesi kolu; kilo-geri-alımı bağlamı)

## TASARIM
- **Model sistemi:** fare; (i) `Trh-ires-Cre; Npy-hrGFP` (PVH→AgRP haritalama/kayıt), (ii) `Slc17a6-ires-Cre; Npy-hrGFP` (DMH-Vglut2→AgRP; Slc17a6=Vglut2), (iii) `Trh-ires-Cre` (kemogenetik/optogenetik davranış); ARC AgRP = NPY-hrGFP+ (ARC'de NPY yalnızca AgRP'de); yaş/cinsiyet dağılımı ana-metin excerpt + lejandlarda SAYI olarak VERİLMEDİ (bu kayda taşınmadı, uydurulmadı); insan popülasyonu YOK
- **n:** toplam belirtilmemiş (dilim-kayıt + davranış kohortları ayrı) ; grup başına fare-sayısı Fig lejandlarında: Fig 1C 4/5, 1D 5/5, 1E 7/7, 1F 4/3, 1G 7/7, 1H 4/3; Fig 3A 4/4, 3C 2/2, 3D 2/2, 3E 2/2, 3F 5/4; Fig 4C 4/3/4/3; Fig 4F 4/4; Fig 4G 4/4/3; Fig 5B 4/8/3, 5C 2/2; Fig 6B 4/3/4 ; **biyolojik replikat** fare (yukarıdaki N'ler) / teknik replikat dilim/hücre (hücre-sayısı bu kayda sayı-olarak TAŞINMADI)
- **Süre:** akut açlık overnight/16-saat; refeed takibi 1/2/4/7-gün; CMP 6-gün + 7-gün ad-lib test; CR 7-gün; HFpS 10-dk → kayıt 2–4-saat sonra (ex vivo 2-saat + Sr2+; in vivo 4-saat); beslenme 1/4/8/24-saat; ağırlık günler–1-hafta
- **Maruziyet / müdahale:** AAV-FLEX-ChR2-mCherry/EYFP (PVH veya DMH); AAV-FLEX-hGlyR-mCherry + IVM IP (inhibisyon; tek-doz etki-süresi 2–3 gün); AAV-FLEX-hM3Dq-mCherry + CNO IP (aktivasyon; dilim 4-saat sonra); HFpS 50 Hz 10-dk (PVH→ARC terminalleri, ex vivo + in vivo fiber); NMDAR-blokajı D-AP5 (stimulasyon-sırasında ex vivo) ve MK-801 (HFpS/CNO-öncesi in vivo); beslenme-protokolleri: overnight açlık, 16-saat açlık, CR %75 1-hafta, CMP ~3.8–4 g/gün 6-gün
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** fed vs fasted; VEH vs IVM/CNO; kontrol-yarı-küre (unilateral-hM3Dq'da kontra-AgRP); uyarılmamış-dilim (no-light); mCherry-kontrol-farelerde CNO/MK-801 (etkisiz); D-AP5/MK-801-blokajı (NMDAR-gereklilik kontrolü); chow-ad-lib + CMP-sonrası 1-hafta ad-lib normalizasyon-kontrolü
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı — / uygulayıcı — / analiz — (bildirimi YOK)
- **Birincil sonlanım (önceden belirlenmiş):** YOK (kayıt/protokol yok; devre-plastisite + beslenme/ağırlık keşifsel-mekanistik)
- **Ölçüm yöntemi:** ex vivo tam-hücre (AgRP): Sr2+-çözeltide ışık-uyarımlı kuantal EPSC (le-qEPSC; 300 ms pencere, pulstan 25 ms sonra; 473 nm 5 ms); PPR (50 ms-aralıklı çift-puls), CV, AMPAR (−70 mV)/NMDAR (+40 mV) oranı; sEPSC frekans/genlik; FISH (Trh/Adcyap1/Fos); in vivo beslenme (1/4/8/24-saat) + vücut-ağırlığı; opto-fiber HFpS
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması var mı?) yok (preklinik; ön-kayıt yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — **bildirilmedi (chow; kompozisyon/yağ-kaynağı/sükroz-eşlemesi bu kayda sayı-olarak taşınmadı)**
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — **hayır (HFD YOK; açlık/CR/CMP + chow)**
- [ ] Sükroz/nişasta eşlenmiş — **hayır**
- [ ] Termonötralite belirtilmiş (___ °C) — **hayır**
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — **kısmen (dark-cycle-onset + light-cycle-onset CNO; tam döngü-sıcaklık YOK)**
- [ ] Barındırma (tekli/çoklu) belirtilmiş — **hayır**
- [ ] Her iki cinsiyet — **belirtilmedi (excerpt/lejandda cinsiyet-sayısı YOK)**

Hücre çalışması ise (§3.4): uygulanamaz (dilim + in vivo; pasaj/serum/O2 satırı YOK) — fonksiyonel ölçüm VAR (ephys + Fos + beslenme/ağırlık)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bağlantı-verimi (le-EPSC deteksiyonu) | — | PVH→AgRP 43/57 hücre; DMH→AgRP 32/39 hücre | — | PVH %75.4; DMH %82.1 (hesap) | p YOK (verim-oranı) | Fig S1A,B + metin |
| PVH→AgRP le-qEPSC (açlık-etkisi) | fed frekans (bazal) | fasted frekans ~2-kat ↑; genlik değişmedi | ~+1-kat (2-kat ifadesi metinden) | ~+%100 (metin-ifadesi) | p<0.05/0.01 (yıldız; test: unpaired t); N=4/5 fare | Fig 1C + metin |
| DMH→AgRP le-qEPSC (açlık-etkisi) | fed | fasted genlik ↑; frekans değişmedi | — (yön-artış; sayı-tablo YOK) | — | p<0.05/0.01; N=5/5 | Fig 1D + metin |
| PPR + CV (PVH girişi) | fed | fasted: PPR değişmedi; CV değişmedi | 0 (fark-saptanmadı) | 0 | NS; N=7/7 | Fig 1E + metin |
| PPR + CV (DMH girişi) | fed | fasted: PPR değişmedi; CV değişmedi | 0 | 0 | NS; N=4/3 | Fig 1F + metin |
| AMPAR/NMDAR (PVH girişi) | fed | fasted: oran değişmedi | 0 | 0 | NS; N=7/7 | Fig 1G + metin |
| AMPAR/NMDAR + AMPAR le-EPSC (DMH girişi) | fed | fasted: oran değişmedi; AMPAR le-EPSC genliği ↑ | — (genlik-artışı; sayı-tablo YOK) | — | p-yıldızlı (oran NS); N=4/3 | Fig 1H + metin |
| PVH-susturma → refeed-beslenme | VEH | hGlyR/IVM: 1-saat + 4-saat fark YOK; 8-saat + 24-saat alım ↓; izleyen-günlerde kilo-geri-alımı ↓ | — (zaman-etkisi; gram-tablo YOK) | — | 8/24-saat *–**** (two-way ANOVA Sidak); Fig 2C | Fig 2A–C + metin |
| DMH-susturma → refeed-beslenme/ağırlık | VEH | hGlyR/IVM: alım + kilo-geri-alımı anlamlı-etkisiz | 0 | 0 | NS | Fig 2D + metin |
| Fos (PVH Trh+/Adcyap1+; PACAP+) | fed | overnight-fasted: Fos ↑ (görüntü + analiz) | — (yön-artış) | — | p-yıldızlı; N=4/4 | Fig 3A + metin |
| PVH-susturma → AgRP sEPSC (fasted) | VEH-fasted (yüksek frekans) | IVM-fasted: frekans ↓ (artış-kalktı); genlik değişmedi | — | — | p-yıldızlı; N=2/2 | Fig 3C + metin |
| PVH-aktivasyon (CNO, fed, 4-saat) → AgRP sEPSC | VEH-fed | CNO-fed: frekans ↑; genlik değişmedi | — | — | p-yıldızlı; N=2/2 | Fig 3D + metin |
| Unilateral-PVH-aktivasyon → AgRP sEPSC | kontra-AgRP | ipsi-AgRP: frekans ↑; kontra değişmedi | — (taraf-etkisi) | — | p-yıldızlı; N=2/2 | Fig 3E + metin |
| PVH-aktivasyon → PVH→AgRP le-qEPSC | VEH | CNO: frekans ↑; genlik değişmedi | — | — | p-yıldızlı; N=5/4 | Fig 3F + metin |
| Refeed-seyri (overnight-açlık sonrası ad-lib) | — | alım 4-gün ↑, 7-günde söndü; ağırlık-eğrisi eşlikli | — | — | repeated-measures one-way ANOVA *-**** | Fig 4A,B + metin |
| Refeed-gün-2 → PVH→AgRP le-qEPSC | fed/ad-lib-kontrol | gün-2-refed: frekans ↑; genlik değişmedi; 1-hafta ad-lib: kontrole-döndü | — | — | *-*** (one-way ANOVA); N=4/3/4/3 | Fig 4C + metin |
| CMP (6-gün ~3.8–4 g/gün) → 7-gün ad-lib | fed | CMP-sonrası ad-lib alım + ağırlık ↑; le-qEPSC frekans gün-2-refed ile farksız-yüksek (kontrol-üstü) | — | — | *-****; N=4/3/4/3 (ephys); beslenme/ağırlık repeated-measures | Fig 4C,D,E + metin |
| CMP/CR → Fos (PVH PACAP+ + AgRP) | fed | CMP-1-hafta: PVH-Fos ↑; CR-7-gün (%75): PVH-Fos ↑ + AgRP-Fos ↑ + sEPSC ↑ | — | — | *-**** (one-way ANOVA); Fig 4F N=4/4; 4G N=4/4/3 | Fig 4F,G + S4A,B + metin |
| Ex vivo HFpS (50 Hz 10-dk, ARC-terminalleri) → le-qEPSC (2–3-saat sonra) | uyarılmamış-dilim | HFpS: frekans ↑; genlik değişmedi; D-AP5-varlığında artış YOK | — | — | * (one-way ANOVA Tukey); N=4/8/3 | Fig 5A,B + metin |
| In vivo HFpS → le-qEPSC (4-saat sonra) + 24-saat alım | no-light | frekans ↑; 24-saat alım ↑ (1-saat + 1–4-saat artışlı; 8–24-saat eğilim); MK-801-öntedavi: 24-saat artış YOK | — | — | *(t-test/ANOVA); N=2/2 (ephys) | Fig 5C,D + metin |
| Kemogenetik PVH-aktivasyon (tek-CNO) → le-qEPSC + 24-saat alım | VEH | frekans ↑ (MK-801 ile azaldı); 24-saat alım ~5.5 g (≈açlık-sonrası-24-saat ile eşdeğer); CNO+MK-801: 0–8-saatte körleşti, sonra tam-kalktı, 24-saat ↓ | ~5.5 g (tek-nokta mutlak; bazal-tablo YOK) | — | *(ANOVA); N=4/3/4 (ephys); mCherry-kontrollerde CNO/MK-801 etkisiz | Fig 6A,B,C + S6B + metin |
| PNN-digesyon (ChABC/MMP/aggrecan) + HFD→ARC-PNN | — | BU ÇALIŞMADA YOK (ölçülen: PVH/DMH→AgRP glutamaterjik plastisite; WFA/aggrecan/ChABC/MMP/HFD YOK) | — | — | — | Fig 1–6 + S1–S6 taraması (negatif-bulgu) |

- **Dağılım ölçüsü:** mean ± s.e.m. (Fig 1/2/3/4/5/6 lejandları) ← SEM; SD'ye çeviri YAPILMADI (n-fare verildi, hücre-n YOK)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) mutlak-gram yalnızca: CMP ~3.8–4 g/gün + tek-CNO ~5.5 g/24-saat (Fig 4D/6C metin-ifadesi); ephys mutlak pA/Hz tablosu YOK (etki frekans/genlik-yönü + yıldız + N ile raporlu; figür-barından sayı-okuma YAPILMADI)
- **Doz–yanıt (K4):** kaç doz seviyesi 1 (HFpS 50 Hz 10-dk tek-protokol; CNO/IVM tek-doz; MK-801/D-AP5 tek-koşul; CR tek-seviye %75; CMP tek-seviye ~3.8–4 g) ; monotonik mi değerlendirilemez ; eğrinin şekli süre-etkisi (4-gün ↑ → 7-gün sönme; 0–8-saat kısmi → 24-saat tam-MK-801-blokajı)
- **Zaman seyri:** etki 4-saatte sEPSC/le-qEPSC'de GÖRÜLDÜ; 2-günde refed'de SÜRDÜ; 1-hafta ad-lib'de SÖNDÜ; CMP'de 1-hafta SÜRDÜ; HFpS-sonrası saatler-gün (2–4-saat ephys + 24-saat beslenme) SÜRDÜ
- **Etki büyüklüğü (standardize):** d HESAPLANMADI (ham-ort/SD-tablosu YOK; ~2-kat + ~5.5 g mutlaklar standardize-edilemedi)
- **Dropout / kayıp veri:** bildirimi YOK; ITT/per-protocol uygulanamaz (preklinik devre)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** (i) tüm ephys-etkiler yön + yıldız + N ile raporlu, pA/Hz-tablosu YOK; (ii) beslenme-gramları yalnızca ~5.5 g ve ~3.8–4 g mutlaklarıyla metinde, tam-zaman-tablosu YOK; (iii) Fig S1–S6 ham-görüntü/sayı-tablosu bu kayda taşınmadı (deteksiyon-oranları 43/57 + 32/39 hariç); (iv) yaş/cinsiyet/ağırlık-bazalleri excerpt'te sayı-olarak YOK

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - PVH-TRH→AgRP glutamaterjik girişi açlıkla SEÇİCİ-güçlenir: le-qEPSC frekans ~2-kat ↑, genlik/PPR/CV/AMPAR-NMDAR değişmez → işlevsel-sinaps-sayısı-artışı yorumu (DMH-Vglut2→AgRP'de ters-örüntü: genlik ↑, frekans değişmez → postsinaptik-iletim-artışı; giriş-spesifik).
  - PVH-aktivitesi GEREKLİ+YETERLİ: susturma açlık-sonrası 8/24-saat alımı + kilo-geri-alımını düşürür (1/4-saat etkisiz; DMH-susturma etkisiz); aktivasyon (CNO/HFpS) ipsilateral-AgRP'de frekansı artırır, kontrada artırmaz → sistemik-hormonal-artefakt dışlanır.
  - Güçlenme UZUN-SÜRELİDİR: gün-2-refed'de sürer, 1-hafta-ad-lib'de söner, CMP'de 1-hafta sürer; NMDAR-blokajı (D-AP5/MK-801) hem ephys-artışı hem 24-saat hiperfajiyi kaldırır; tek-CNO ~5.5 g/24-saat açlık-eşdeğeri alım üretir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - PNN-digesyonu GÖSTERMİYOR — WFA/aggrecan/ChABC/MMP ölçümü/manipülasyonu YOK; arama-dizesindeki "perineuronal net digestion" bu kaynakta KARŞILANMIYOR; PNN→eksitatör-yeniden-kablolama nedenselliği BU KAYNAKTAN kurulamaz.
  - HFD GÖSTERMİYOR — HFD/DIO maruziyeti YOK (manipülasyonlar açlık/CR/CMP + chow-ad-lib); "high-fat diet" ayağı KARŞILANMIYOR; fruktoz/HFD-genellemesi YAPILAMAZ.
  - Tüm-glutamaterjik-giriş GENELLEMESİ YAPILAMAZ — sEPSC-artışı PVH-girişine atfedildi (DMH-girişi farklı-plastisite gösterdi; diğer ARC-girişleri test-edilmedi).
  - Kalıcı-obezite-fenotipi GÖSTERMİYOR — sonlanımlar günler–1-hafta beslenme/ağırlık; kronik-DIO/insan-kilo-geri-alımı doğrudan-ölçülmedi.
- **Nedensellik etiketi (K6):** YETERLİ (PVH→AgRP güçlenmesi → uzun-süreli hiperfaji/ağırlık-artışı için, BU paradigmalarda) · **Gerekçe:** gereklilik (hGlyR/IVM-susturma 8/24-saat + kilo-geri-alımını düşürür) + yeterlilik (unilateral-CNO/HFpS ipsilateral-frekansı artırır) + NMDAR-blokajıyla çift-yönlü-kaldırma (D-AP5 + MK-801); ancak PNN/HFD-halkalarına nedensellik TAŞINMAZ
- **Ters nedensellik kontrolü (K7):** uygulanabilir (artan-alım→devre-aktivasyonu ters-yönü) ve kısmen-dışlandı · ayrıştırıcı veri var (unilateral-aktivasyonda kontra-AgRP'de artış YOK + uyarılmamış-dilim/mCherry-kontrolleri + D-AP5/MK-801-blokajı)
- **İnsana çeviri mesafesi:** büyük — fare ARC/PVH opto-kemogenetiği + akut-açlık/CR/CMP; insan-hipotalamusunda PVH-TRH→AgRP homolog-güçlenme + NMDAR-bağımlı-günler-süren-amplifikasyon BU ÇALIŞMADA YOK; doz-birimleri insanla eşlenemez

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - "activity-dependent, remarkably long-lasting amplification of PVHTRH→AgRP glutamatergic transmission; silencing inhibits potentiation + diminishes regain; brief stimulation enduringly potentiates this hunger synapse NMDAR-dependently and triggers weight gain; synaptic amplifier as target against regain."
- **Veriyle uyumlu mu:** evet / kısmen · **Fark nerede:** PVH-giriş-seçiciliği + gereklilik/yeterlilik + NMDAR-bağımlı-uzun-sürellik Fig-desteğiyle UYUMLU; "kilo-geri-alım-hedefi" terapötik-uzantısı bu çalışmanın günler–1-hafta fare-verisinden TAŞINMIŞTIR (insan-DIO/tekrar-kilo-alımı bu çalışmada ÖLÇÜLMEDİ).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Arama-kapsamı açığı: PNN-digesyon YOK + HFD YOK → T457-dizesinin 2 ayağı karşılanmıyor; EN-İYİ-yakın-aday olarak kaydedildi, PNN/HFD-kanıtı olarak KULLANILAMAZ.
  - Yaş/cinsiyet/barındırma/termal/diyet-kompozisyonu excerpt + lejandlarda SAYI-olarak YOK (bu kayda taşınmadı); N'ler fare-sayısıdır, hücre/dilim-sayısı + randomizasyon + körleme BİLDİRİLMEDİ.
  - Tek-protokol farmakoloji/opto (HFpS 50 Hz 10-dk tek; CNO/IVM tek-doz; D-AP5/MK-801 tek-koşul) → doz-yanıt/eşik YOK.
  - Mutlak-ephys-tablosu YOK (pA/Hz sayıları figür-barında; bu kayıt bar-okuması YAPMADI).
- **İstatistik sorunları:** yıldız-p'ler var ama CI YOK; çoklu-karşılaştırma-düzeltmesi Fig 1'de belirtilmemiş (unpaired-t çoklu-giriş); Fig 3C/D/E'de N=2/2 fare (çok-küçük-N; güç-hesabı imkânsız); bireysel-hücre-nokta/waterfall bu kayda taşınmadı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** yazar-beyanı "no competing interests" (Cell Metab COI-satırı; sayı-hükmünü etkilemez).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayda TAŞINMADI (tek-çalışma kaydıdır); etki-büyüklüğü tekrarda — (PVH→AgRP ~2-kat-frekans + ~5.5 g/24-saat bağımsız-tekrarı bu dosyada AÇILMADI).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no Stage-3'te ana-oturum verir — buraya numara uydurulmadı): PVH-TRH→AgRP glutamaterjik güçlenme açlık/CR/CMP'de olur, NMDAR-bağımlıdır, günlerce sürer, hiperfaji + kilo-geri-alımıyla eşliklidir (Fig 1/3/4/5/6 Fig-düzeyi)
- **Bu çalışmanın zayıflattığı iddia(lar):** "tüm-AgRP-glutamaterjik-girişler homojen-güçlenir" (DMH-girişi farklı-plastisite gösterdi → homojenlik-ididası zayıflar); PNN/HFD-iddiaları bu kaynakla NE desteklenir NE zayıflatılır (ölçülmedi)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Zhang N et al. Front Physiol 2021 PMID 34393830 PMCID PMC8355523 — hipotalamik-PNN cinsiyet/diyet taraması (ARH-PNN'de HFD-etkisi YOK, TE'de dişi-spesifik ↑; Fig-düzeyi AÇILMADI, bu kayda sayı TAŞINMADI).
  - Sun J et al. Mol Psychiatry 2024 PMID 38001338 — mikroglia→AgRP-PNN plastisitesi (abonelik-duvarlı; Fig-borcu AÇILMADI).
  - Carbonell A et al. Mol Metab 2026 PMID 42880449 — ARC-PNN bifazik DIO-remodelingi (ahead-of-print, PMCID YOK; Fig-borcu AÇILMADI).
  - Payant MA et al. Mol Metab 2025 PMID 40653085 PMCID PMC12304765 — fruktoz→NPY/AgRP sinaptik-eksitasyon (diyet-eksitatör-aday; Fig-borcu AÇILMADI).
- **Açtığı veri açığı:** (i) aynı-PVH→AgRP-paradigmasında PNN-durumu (WFA/aggrecan) + ChABC-digesyonunun le-qEPSC-frekansına etkisi; (ii) HFD/DIO-zemininde PVH→AgRP güçlenmesinin varlığı/süresi; (iii) Fig-barlarının ham-pA/Hz-tablosu + hücre-n + cinsiyet/yaş-tablosu + CI'lı-etki-büyüklükleri.

(End of file — T457 vaH-agrp-L3; tek-kaynak / figür+supplement; sayı Fig/Tab/metin-Yöntemden, abstract'tan sayı ALINMADI; sayı UYDURULMADI.)
