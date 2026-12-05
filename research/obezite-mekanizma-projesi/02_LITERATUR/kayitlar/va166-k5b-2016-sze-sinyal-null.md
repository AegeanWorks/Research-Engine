# ÇALIŞMA KAYDI — Sze & Schloss 2016, obezite-mikrobiyom meta-analizi (10 çalışma, sinyal-yok denecek kadar zayıf)

> Kural K1: VERİ bölümü Fig 1–6 + Tab 1 + Fig S1–S10 ve metin-içi havuz tahminleri + güç/örneklem simülasyonlarıyla dolduruldu (Fig + supplement okundu).
> Sorgu damgası: 2026-11-04 · Europe PMC REST: TITLE_ABS:(microbiota OR microbiome) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(confounding OR diet OR antibiotic) (+ web doğrulaması)

---

## KÜNYE
- **Başlık:** Looking for a Signal in the Noise: Revisiting Obesity and the Microbiome.
- **Yazarlar / yıl / dergi:** Sze MA, Schloss PD / 2016 / mBio 7(4):e01018-16
- **DOI / PMID:** 10.1128/mBio.01018-16 / PMID 27555308 (PMCID PMC4999546; Europe PMC ile doğrulandı 2026-11-04, isOpenAccess=Y, inPMC=Y, inEPMC=Y; düzeltme kaydı: mBio 2017;8(6):e01995-17, PMID 29208750)
- **Tam metne erişildi mi:** evet (PMC4999546; Tab 1 + Fig 1–6 + Metot/İstatistik okundu)
- **Supplement okundu mu:** evet (Fig S1 alfa-metrik panelleri, Fig S2 huni-grafikleri, Fig S3 RR meta-analizi, Fig S4 takson-seviye çapraz-doğruluk, Fig S5–S10 güç/örneklem simülasyonları + GitHub işlem-hattı atfı alındı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va166-k5b (aleyhte-kanıt alt-oturumu)

## SINIFLANDIRMA
- **D kodu:** (öneri) D3 — insan kohortlarının (kesitsel ağırlıklı, 10 çalışma, toplam n=2786) objektif 16S biyobelirteciyle tek-tip yeniden-analizli meta-analizi; prospektif değil (D3'ün zayıf ucu) · Nihai kod ana oturum kararı
- **E kodu:** (öneri) E1 · **Gerekçe:** kullanılan doz = insan fekal aralığının kendisi (gözlemsel; müdahale yok) ; insanda ölçülen aralık = aynı ; oran = ~1 kat
- **İlgili katman(lar):** L7 (mikrobiyota: 16S alfa/beta-diversite, B/F oranı, OTU/genus sınıflandırıcı) + L1 (fenotip: obez/non-obez BMI>30 ikiliği + sürekli BMI)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar — VA-166 mikrobiyota-obezite nedensellik adayı; aleyhte)
- **Rakip model bağlantısı:** M-MB (test edilen: taksonomik kompozisyon obeziteyi açıklar/öngörür) + platform-karıştırıcı (çalışma/16S-bölge/sekans-platformu etkisi)

## TASARIM
- **Model sistemi:** insan popülasyonu; 10 bağımsız çalışma (ABD/Avrupa/çok-etnik; %10.8–67.8 obez; yaş ~2–88; kadın %46.7–98.9 — Tab 1); 16S V1-V2/V1-V3/V3-V5/V4/V3-V4, 454 (7 çalışma) + MiSeq (3 çalışma)
- **n:** toplam 2786 (çalışma başına 30–982; Tab 1 toplamı: 172+30+982+287+63+104+146+64+731+207); grup başına çalışma-içi non-obez/obez dengesi değişken (çoğu dengesiz) ; **biyolojik replikat** 2786 fekal örnek / teknik replikat yok (rarefaksiyon n=1000/örnek)
- **Süre:** kesitsel (her çalışmada tek zaman); meta-analiz penceresi ≤10 yıl (PRISMA taraması: 187 + 10 ek → 197 → 11 uygun → 1 dışlandı [BMI>30 yok] → 10)
- **Maruziyet / müdahale:** yok (gözlemsel yeniden-analiz); maruziyet-vektörü = obezite statüsü (BMI>30 = obez) + sürekli BMI
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** muhafazakar alternatif = çalışma-içi non-obezler (her test çalışma-içi t-testi) + havuzda çalışma-rastgele-etkili model; yayın-yanlılığı kontrolü = huni-grafikleri (Fig S2) + obezite-dışı amaçlı 3 veri-setinin dahil edilmesi
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (hesaplamalı yeniden-analiz; tek-tip mothur hattı v1.37.0, UCHIME + %3 OTU)
- **Birincil sonlanım (önceden belirlenmiş):** (i) havuzlanmış alfa-diversite/filum metrikleri (random-effects) + RR, (ii) random-forest obezite-sınıflandırıcının çalışmalar-arası doğruluğu, (iii) güç/örneklem simülasyonları
- **Ölçüm yöntemi:** 16S rRNA (mothur; Shannon, richness, evenness, Bacteroidetes/Firmicutes/B-F oranı; Bray-Curtis + AMOVA; AUCRF random-forest, 10-kat CV; pwr/metafor/epiR)
- **Kayıt (registry) no ve protokol uyumu:** (K9) yok (gözlemsel meta-analiz; PRISMA akışı Fig 1'de beyanlı; sonlanım-kayması yok — analiz-planı Metot'ta önceden tanımlı)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan verisi yeniden-analizi)
Hücre çalışması ise (§3.4): uygulanamaz (insan verisi yeniden-analizi)

## VERİ  ⟵ *sayılar buraya; yorum yok*

**Pencere + doz birimi + endikasyon notu:** pencere = kesitsel (tek dışkı-örneği/katılımcı); doz birimi = obezite-ikiliği (BMI>30) + sürekli BMI; endikasyon işleme = her çalışma kendi BMI-dağılımıyla alındı, Turnbaugh-dışı çocuk-dışlama + IBD/probiyotik-klinik-dışlama (Fig 1); diyet işleme = diyet-kovaryat düzeltmesi YOK (ham 16S + BMI ilişkkisi; diyet-karıştırma bu kaydın aleyhte-argümanıdır, yazar-düzeltmesi değil); antibiyotik işleme = çalışma-dışı bırakma kriteri değil (dahil çalışmalarda raporlanmadı).

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Shannon-diversite (havuz, random-effects) | non-obez referans | obez daha-düşük | — | −%2.07 | p<0.011 | Fig 2A + metin |
| Richness (havuz) | non-obez referans | obez daha-düşük | — | −%7.47 | p<0.011 | Fig S1 + metin |
| Evenness (havuz) | non-obez referans | obez daha-düşük | — | −%0.88 | p<0.011 | Fig S1 + metin |
| B/F oranı (havuz) | non-obez referans | fark yok | — | — | NS | Fig 2B + metin |
| Bacteroidetes tekil (havuz) | — | fark yok | — | — | NS | Fig S1 + metin |
| Firmicutes tekil (havuz) | — | fark yok | — | — | NS | Fig S1 + metin |
| Çalışma-içi anlamlı testler | 60 testte (6 metrik×10 çalışma) yalnızca 7 p<0.05 (richness 3, diversity 2, evenness 1, Bacteroidetes↑ 1; Firmicutes 0, B/F 0) | — | — | — | çalışma-içi t-testi | Fig 2 + Fig S1 |
| RR: düşük-Shannon → obezite | — | RR 1.27 | — | — | %95 CI 1.09–1.48; p<0.0044 (havuz) | Fig 3A |
| RR: düşük-richness → obezite | — | RR 1.30 | — | — | 1.13–1.49; p<0.0044 | Fig S3 + metin |
| RR: düşük-evenness → obezite | — | RR 1.20 | — | — | 1.06–1.37; p<0.0044 | Fig S3 + metin |
| RR: filum-metrikleri | — | — | — | — | tümü NS | Fig 3B + Fig S3 |
| Beta-diversite AMOVA (çalışma-içi) | 7/10 NS | 3/10 anlamlı: Escobar p=0.047, Goodrich p<0.001, Turnbaugh p=0.040 | — | — | — | Tab 1 |
| Sınıflandırıcı OTU AUC (10-kat CV, eğitim-seti) | — | 0.52–0.69 aralığı (10 çalışma) | — | — | — | Fig 4A |
| Sınıflandırıcı genus AUC (eğitim-seti) | — | 0.51–0.65 aralığı | — | — | — | Fig 4B |
| Çapraz-çalışma doğruluk (bir model → diğer 9 set) | — | model-başına medyan 0.33 (Turnbaugh) – 0.65 (HMP); genel medyan 0.57 (metin: %56.68) | — | — | — | Fig 5 (+ Fig S4: filum/sınıf/seviye iyileştirmez) |
| Sürekli BMI açıklanan varyans (medyan) | — | OTU %12.9 / genus %8.2 | — | — | — | metin |
| Güç: %5 Shannon farkı | >0.80 güce sahip tek çalışma Goodrich (n=982); 6/10 %10 farkı tespit edebilir | — | — | — | — | Fig 6A + Fig S6–S10 |
| Güç: B/F %15 fark | hiçbir çalışmada yeterli güç yok (max güç 0.25) | — | — | — | — | Fig S5 |
| Gerekli n/grup (medyan): Shannon %1/%5/%10/%15 | — | ~3400 / ~140 / ~35 / ~16 | — | — | dengeli-tasarım varsayımı | Fig 6B |
| Gerekli n/grup (medyan): B/F %1/%5/%10/%15 | — | ~160000 / ~6300 / ~1600 / ~700 | — | — | — | Fig S5 |

- **Dağılım ölçüsü:** çalışma-içi normalleştirilmiş t-testi + havuz random-effects (CI'lı); figürlerde çalışma-başına nokta-tahmin + CI; SEM değil — çeviri yok
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Tab 1: ort-BMI 24.3–31.6 (aralık 14.0–127.0); obez-% 7.8–67.8; mutlak Shannon ortalamaları figür-ölçeğinde (havuz-fark yalnızca %2.07)
- **Doz–yanıt (K4):** sürekli-BMI modellerinde açıklanan varyans medyan %12.9 (OTU) / %8.2 (genus) — monotonik taksonomik doz-grad yanı YOK (sınıflandırıcı eğrileri Fig 4–5)
- **Zaman seyri:** uygulanamaz (kesitsel)
- **Etki büyüklüğü (standardize):** havuz-anlamlı ama biyolojik-olarak-marjinal (yazar-ifadesi): Shannon −%2.07, RR 1.20–1.30; çapraz-çalışma doğruluk medyanı 0.57 (yazı-tura 0.50'ye 7 puan)
- **Dropout / kayıp veri:** uygulanamaz (kamusal veri yeniden-kullanımı; 1 çalışma önsel-kriterle dışlandı; Fig 1 PRISMA)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 5 ısı-matrisi (model×test-set doğruluğu; Turnbaugh-modeli en-kötü 0.33); Fig 6B örneklem-eğrileri (Shannon vs B/F ölçek-farkı ~45 kat); Fig S2 huni-grafikleri (seçim-yanlılığı işareti yok)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Tek-tip hatta sokulmuş 10 çalışmada (n=2786) obezite-16S ilişkisi havuzda-anlamlı ama miktar-olarak-cüce (Shannon −%2, RR ≤1.30); çalışma-içi 60 testin 53'ü null; B/F efsanesi havuzda-null; bir çalışmada eğitilen taksonomik model başka çalışmada yazı-turayı geçemiyor (medyan 0.57); B/F'de %15 farkı görecek güç hiçbir çalışmada yok.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Mikrobiyomun obeziteyle işi yok" göstermez — havuz-anlamlı sinyal VAR (KORELE-düzey); ancak bu sinyal, çalışma/region/platform heterojenliği içinde kayboluyor (AMOVA 7/10 NS; AUC 0.52–0.69). Transkript/metabolit-düzeyi iddiayı da çürütmez (16S-taksonomiyle sınırlı).
- **Nedensellik etiketi (K6):** KORELE (zayıf) · **Gerekçe:** yön-belirsiz kesitsel veri + havuz-anlamlılık var ama etki-cüce + çalışmalar-arası taşınabilirlik yok (nedensel/intrinsik okuma için gereken genellenebilir imza sağlanamadı)
- **Ters nedensellik kontrolü (K7):** uygulanabilir — ayrıştırıcı veri YOK (longitudinal-öncelik/MR/müdahale-geri-dönüş bu kayıtta yok)
- **İnsana çeviri mesafesi:** doğrudan insan (aynı ölçüm); evren 10 çalışmanın katılımcı-karması (çocuk-hariç, IBD-hariç) — diyet/antibiyotik-kovaryatlı kohortlara çevrilemez (bu meta-analizde düzeltilmedi)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Obeziteyle ilişkili küçük bir mikrobiyom-sinyali var ama çoğu çalışmanın tespit-gücünün altında; taksonomiye-dayalı obezite-sınıflandırma güvenilmez; gelecek çalışmalar ~140/grup (Shannon %5) ölçeğinde planlanmalı; sinyalin yokluğu mikrobiyomun rolü-olmadığı anlamına gelmez (fare-müdahaleleri + bireysel-imza/transkript olasılığı korunur)."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — yazarlar etkiyi küçümsemiyor, aksine "anlamlı-ama-marjinal" çerçevesini Fig 2–6 ile niceliyor; fare-nedenselliği insan-verisine taşımıyor (Discussion'da ayrı-tutulmuş)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** 16S-region heterojenliği (V1–V4 arası 5 farklı bölge; doğrudan-birleştirme imkânsız → havuz yalnızca alfa-metriklerde); 454 (yüksek-hata) + MiSeq karışımı; rarefaksiyon n=1000 (derinlik-kesmesi); BMI>30 ikiliği (sürekli-analiz ikincil); diyet/antibiyotik/ilaç kovaryatı YOK (bu, aleyhte-kullanımı güçlendirir ama yazar-lehine-düzeltme değildir)
- **İstatistik sorunlar:** çalışma-içi dengesiz non-obez/obez oranları (örn. HMP %10.8 obez); çoklu-test (60 test, düzeltmesiz çalışma-içi p'ler — ancak ana-havuz random-effects); çapraz-çalışma eşik-seçimi eğitim-setinden (iyimser-yanlılık olasılığı — buna rağmen doğruluk düşük, yani yanlılık aleyhte-argümanı zayıflatmaz)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH U01AI2425501 + P30DK034933 (makalede beyanlı)
- **Tekrarlanabilirlik (K10):** işlem-hattı açık (GitHub) + kamusal veri → hesaplamalı-tekrarlanabilir; bağımsız-klinik-tekrar bu kayıtta yok (Walters/Finucane öncülleri aynı-yönde: 7/10 NS örüntüsü)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** "Obezitenin intrinsik/tanınabilir bir 16S-taksonomik imzası vardır; tek-çalışma B/F-oranı ve diversite-farkı genellenebilir" okumasını zayıflatır (havuz-B/F null + çapraz-doğruluk ~0.57 + AMOVA 7/10 NS); "tek küçük kohort anlamlı-null bulduysa güç-yeterlidir" varsayımını çürütür (güç-örüntüsü Fig 6)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Walters ve ark. mBio yeniden-analizi (platform-etki öncülü); Finucane ve ark. (3-çalışma + metagenomik öncül); Turnbaugh ikiz-kohortu orijinali (Tab 1'deki en-obez-ağırlıklı set, %67.8); Goodrich 982-kişilik set (tek başına %5-fark-gücü olan çalışma)
- **Açtığı veri açığı:** diyet/antibiyotik/ilaç-kovaryatlı, tek-region/tek-platform, dengeli-obezite-oranlı ≥140/grup prospektif kohort (bu kayıt diyet-düzeltmesizdir; Zhernakova-kaydı tamamlayıcıdır)
