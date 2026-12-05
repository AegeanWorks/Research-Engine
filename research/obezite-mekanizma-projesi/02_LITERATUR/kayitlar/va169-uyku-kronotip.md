# ÇALIŞMA KAYDI — va169 uyku-kronotip-ışık (T414 Figür-tarama)

> Kopya → `02_LITERATUR/kayitlar/va169-uyku-kronotip.md` olarak kaydedildi (üç-eksende tek Figür-tarama kaydı).
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz. Abstract'tan sayı taşınmadı.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık (A — uyku-kohortu):** Association between reduced sleep and weight gain in women.
- **Yazarlar / yıl / dergi (A):** Patel SR, Malhotra A, White DP, Gottlieb DJ, Hu FB / 2006 / Am J Epidemiol 164(10):947–954
- **DOI / PMID (A):** 10.1093/aje/kwj280 / PMID 16914506 (PMCID: PMC3496783; Europe PMC doğrulandı, 2026-11-06)
- **Başlık (B — kronotip):** The association between metabolic parameters and evening chronotype and social jetlag in non-shift workers: A meta-analysis.
- **Yazarlar / yıl / dergi (B):** Zhang R, Cai X, Lin C, Yang W, Lv F, Wu J, Ji L / 2022 / Front Endocrinol (Lausanne) 13:1008820
- **DOI / PMID (B):** 10.3389/fendo.2022.1008820 / PMID 36479212 (PMCID: PMC9720311; Europe PMC doğrulandı, 2026-11-06)
- **Başlık (C — ışık-maruziyeti):** Association of Exposure to Artificial Light at Night While Sleeping With Risk of Obesity in Women.
- **Yazarlar / yıl / dergi (C):** Park YM, White AJ, Jackson CL, Weinberg CR, Sandler DP / 2019 / JAMA Intern Med 179(8):1061–1071
- **DOI / PMID (C):** 10.1001/jamainternmed.2019.0571 / PMID 31180469 (PMCID: PMC6563591; Europe PMC doğrulandı, 2026-11-06)
- **Tam metne erişildi mi:** evet / evet / evet (A: PMC3496783 tam metin Tablo 1–3 + Fig 1–2 okundu; B: PMC9720311 fullTextXML Tablo 1–2 + Fig 1–5 okundu; C: PMC6563591 tam metin Tablo 1–4 + Fig akış-diyagramı okundu; hiçbir sayı abstract'tan alınmadı)
- **Supplement okundu mu:** hayır / hayır / hayır (A: ayrı suplement yok; B: Suppl Tab 1–2 çekilmedi, ana metin esas; C: eTable/eFigure değerleri taşınmadı, ana metin esas)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T414 VA-169 Figür-tarama turu

> **Arama kaydı (üç sorgu, damga 2026-11-06, Europe PMC REST):** `TITLE:"Association between reduced sleep and weight gain in women"` → hitCount **1** (PMID 16914506); `"light at night" AND obesity AND TITLE:"Association of Exposure to Artificial Light at Night"` → hitCount **2** (PMID 31180469 dahil); `EXT_ID:36479212` → hitCount **1** (PMC9720311). Dahil kararı: üçü de VA-169 H09 uyku/kronotip/ışık eksenini Figür düzeyinde kapatır; T253/T308 omurgası yeniden okunmadı.

## SINIFLANDIRMA
- **D kodu:** (öneri) A: D3z — prospektif kohort ancak maruziyet (uyku) + sonuç (kilo) özbildirim (validasyonlu: uyku-günlük r=0.79, kilo-tartı r=0.96) → z-cap; B: D0-meta (27 çalışma havuzu, alt-analizlerin tamamı kesitsel; RCT yok; 2 kohortun izlem verisi meta dışı) → tek başına nedensellik kurmaz; C: D3z — prospektif kohort, bazal obezite ÖLÇÜLMÜŞ (eğitimli personel), izlem kilo özbildirim (r=0.99) → z-cap. Nihai kod ana oturum kararı.
- **E kodu:** (öneri) A/B/C: E1 — deneysel doz yok; gerçek-dünya uyku-süresi / kronotip / oda-ışığı maruziyeti, insanda gözlenen aralık içinde · **Gerekçe:** kullanılan doz = kategorik maruziyet (saat/anket/oda-ışığı); insanda ölçülen aralık = doğrudan kohort popülasyonu; oran = tanımsız (tür/dönüşüm extrapolasyonu yok)
- **İlgili katman(lar):** (öneri) L10 — uyku süresi + kronotip/sosyal-jetlag + gece-ışığı (fiziksel/çevresel bağlam); ikincil L1 (kilo/BMI/bel). Nihai atama ana oturum.
- **İlgili hipotez kartı/kartları:** (ana oturum atar)
- **Rakip model bağlantısı:** M-CIRC (sirkadiyen bozulma / uyku-kısıtı / ışık-maruziyeti yolu)

## TASARIM
- **Model sistemi (A):** insan popülasyonu; Nurses' Health Study kadın hemşireler; 1986'da 39–65 yaş, kardiyovasküler-kanser-diyabetsiz; 65 yaşta sansür.
- **n (A):** toplam 68 183 (≤5sa 2 953 + 6sa 17 406 + 7sa 28 717 + 8sa 16 047 + ≥9sa 3 060) ; **biyolojik replikat** 68 183 / teknik replikat yok (gözlemsel kohort; lineer-mixed + Cox).
- **Süre (A):** 16 yıl (1986→2002, 8 iki-yıllık anket); medyan izlem 12 yıl; 15-kg için 754 316 kişi-yılı, obezite için 651 824 kişi-yılı.
- **Maruziyet / müdahale (A):** tek-soruluk alışılmış uyku-süresi ("24 saatte toplam gerçek uyku", 1986): ≤5 / 6 / 7 (ref) / 8 / ≥9 sa. Müdahale yok.
- **Model sistemi (B):** meta-havuz; vardiyasız yetişkinler (genel popülasyon + T2DM/kronik/obez/bariatrik alt gruplar); çocuk yok, vardiyalı yok.
- **n (B):** 27 çalışma (19 kronotip + 8 SJL); BMI analizi 17 çalışma: E-tip 42 422 (40 673 genel + 1 749 kronik) + M-tip 122 258 (120 415 + 1 843) ≈ 164 680; 25 çalışma NOS 6–9, 2 çalışma 5 puan.
- **Süre (B):** kesitsel havuz (2 kronotip + 2 SJL kohortunun izlemi meta dışı, yalnızca bazal kullanıldı).
- **Maruziyet / müdahale (B):** akşam-kronotipi vs sabah (MEQ/kısaltılmış-MEQ/tek-soru/MSF; analiz en-geç vs en-erken); büyük-SJL (≥1sa) vs küçük (<1sa). Müdahale yok.
- **Model sistemi (C):** insan popülasyonu; Sister Study ABD+Porto Riko kadınlar (meme-kanserli kızkardeşi olan), 35–74 yaş; vardiyalı/gündüz-uyuyan/gebeler dışlandı.
- **n (C):** toplam 43 722 (ışık-yok 7 807 + minik-gece-lambası 17 320 + oda-dışı 13 471 + oda-içi/TV 5 124) ; **biyolojik replikat** 43 722 / teknik replikat yok.
- **Süre (C):** bazal 2003–2009 + izlem 2015'e (ortalama 5.7 ± 1.0 yıl).
- **Maruziyet / müdahale (C):** uyurken oda-ışığı (4 kademe: yok / minik-lamba / oda-dışı / oda-içi-veya-TV-açık; çoklu-yanıt en-yüksekte). Müdahale yok.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** A: 7sa-uyku referans; B: sabah-kronotipi / küçük-SJL referans; C: ışık-yok referans; karmaşık-örneklem/ağırlık yok (kohort içi Cox/log-lineer).
- **Randomizasyon:** yok / yok / yok (üçü de gözlemsel) · **Körleme:** katılımcı — / uygulayıcı — / analiz — (üçünde de körlük bildirilmemiş; C'de bazal antropometri eğitimli personelce)
- **Birincil sonlanım (önceden belirlenmiş):** A: mutlak kilo-değişimi + ≥15-kg kazanç + insidan obezite (BMI>30); B: BMI/bel + açlık-glukoz/HbA1c/T2DM + lipidler (WMD/OR); C: prevalan obezite (BMI≥30/25, BK≥88cm, BKO≥0.85, BBO≥0.5) + insidan ≥5-kg / BMI+%10 / fazla-kilo / obezite.
- **Ölçüm yöntemi:** A: özbildirim kilo (r=0.96, fark 1.5kg) + 1976 boyu; uyku-tek-soru (günlük-validasyon r=0.79); B: havuz-içi heterojen (MEQ/MSF/tek-soru); C: bazal ÖLÇÜLMÜŞ boy/kilo/bel/kalça + izlem özbildirim (r=0.99, fark 0.86kg).
- **Kayıt (registry) no ve protokol uyumu:** (K9) üçünde de ön-kayıt yok; A: NHS protokolü; B: PROSPERO CRD42022303401 (meta-kayıt); C: Sister Study release 5.0.2; sonlanım-kayması bildirilmemiş.

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (üçü de insan) — tüm maddeler uygulanamaz.
Hücre çalışması ise (§3.4): uygulanamaz — tüm maddeler uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

### Uyku-süresi (kayıt zorunluluğu — Patel Tab 1–3 + Fig 1–2)
| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bazal ağırlık/BMI, ≤5sa vs 7sa | 67.0kg, BMI 24.9 (7sa, n=28 717) | 69.6 ± 15.6kg, BMI 26.1 ± 5.5 (≤5sa, n=2 953) | +2.6kg / +1.2 BMI | — | yaş-adj bazal-fark +2.47kg (1.97–2.98); mixed-model +2.54kg (1.97–3.11) | Tab 1 + metin (PMID 16914506) |
| Bazal ağırlık/BMI, 6sa vs 7sa | 67.0kg, BMI 24.9 | 68.3 ± 14.0kg, BMI 25.5 ± 4.9 (n=17 406) | +1.3kg / +0.6 BMI | — | yaş-adj +1.24kg (0.99–1.29); mixed +1.29kg (1.03–1.54) | Tab 1 + metin |
| 16-yıl ek-kazanç (yaş+BMI-adj, 2002), ≤5sa vs 7sa | 0.00 ref (7sa) | — | +1.14kg | — | (0.49–1.79) | Tab 2 (PMID 16914506) |
| 16-yıl ek-kazanç (yaş+BMI-adj, 2002), 6sa vs 7sa | 0.00 ref | — | +0.71kg | — | (0.41–1.00) | Tab 2 |
| 16-yıl ek-kazanç (tam-adj, 2002), ≤5sa / 6sa vs 7sa | 0.00 ref | — | +0.78kg / +0.53kg | — | (0.13–1.44) / (0.23–0.82) | Tab 2 |
| 4-yıl ek-kazanç (yaş+BMI-adj, 1990) ≤5sa / 6sa | 0.00 ref | — | +0.52kg / +0.29kg | — | (0.28–0.75) / (0.17–0.40) | Tab 2 |
| 10-yıl ek-kazanç (1998) ≤5sa / 6sa | 0.00 ref | — | +1.02kg / +0.51kg | — | (0.59–1.45) / (0.30–0.71) | Tab 2 |
| ≥15-kg kazanç HR (Model1 yaş+izlem+BMI), ≤5sa / 6sa vs 7sa | 1.00 ref (7 164 olay/10.5%) | — | — | +32% / +12% | 1.32 (1.19–1.47) / 1.12 (1.06–1.19) | Tab 3 |
| ≥15-kg kazanç HR (Model3 tam-adj) ≤5sa / 6sa | 1.00 ref | — | — | — | 1.28 (1.15–1.42) / 1.10 (1.04–1.17) | Tab 3 |
| İnsidan obezite HR (Model1), ≤5sa / 6sa vs 7sa | 1.00 ref (9 509 olay/15.9%, 59 813 non-obezden) | — | — | +15% / +6% | 1.15 (1.04–1.26) / 1.06 (1.01–1.11) | Tab 3 |
| İnsidan obezite HR, bazal-BMI<25 tabakası ≤5sa / 6sa | 1.00 ref | — | — | — | 1.58 (1.25–1.99) / 1.21 (1.07–1.36) | Tab 3 |
| Eşik-gradyanı (tam-adj) ≤5sa vs 7sa, 10-kg→25-kg tanımı | HR 1.23 (10-kg) | HR 1.46 (25-kg) | — | — | 10-kg (1.14–1.32); 25-kg (1.18–1.80) | Fig 2 |
| Ortalama ağırlık seyri 1986→2002 (yaş-adj) | 7sa eğrisi | ≤5sa/6sa üstte, 8sa/≥9sa 7sa-bandında | grafik-düzey | — | sayı-tablosu yok (yalnızca eğri) | Fig 1 |

### Kronotip + sosyal-jetlag (Zhang Fig 2–5 + Tab 2)
| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI akşam-vs-sabah (tüm havuz) | sabah ref | akşam | WMD +0.44 kg/m² | — | (0.30–0.57), p<0.001, I² yüksek | Fig 2A + metin (PMID 36479212) |
| BMI genel-pop alt-grup (10 çalış, E 40 673/M 120 415) | sabah ref | akşam | WMD +0.54 kg/m² | — | (0.25–0.84), p<0.001, I² %96 | Tab 2 |
| BMI kronik-hastalık alt-grup (7 çalış, E 1 749/M 1 843) | sabah ref | akşam | WMD +0.42 kg/m² | — | (0.28–0.56), p<0.001, I² %84 | Tab 2 |
| BMI nitelikli-anket alt-grup (12 çalış, E 2 216/M 3 608) | sabah ref | akşam | WMD +0.59 kg/m² | — | (0.41–0.77), p<0.001, I² %95 | Tab 2 |
| Açlık-glukozu akşam-vs-sabah | sabah ref | akşam | WMD +5.83 mg/dl | — | (3.27–8.38), p<0.001 | Fig 3A |
| Açlık-glukozu (T2DM-dışı) | sabah ref | akşam | WMD +4.69 mg/dl | — | (2.14–7.24), p<0.001 | metin §3.3 |
| T2DM prevalansı akşam-vs-sabah | sabah ref | akşam | OR 1.59 | — | (1.01–2.51), p=0.04 | Fig 3C |
| Total-kolesterol akşam-vs-sabah | sabah ref | akşam | WMD +6.63 mg/dl | — | (0.69–12.56), p=0.03 | Fig 4A |
| HDL-C akşam-vs-sabah | sabah ref | akşam | WMD −1.80 mg/dl | — | (−2.30–−1.31), p<0.001 | Fig 4B |
| SJL büyük-vs-küçük bel-çevresi | küçük-SJL ref | büyük-SJL | WMD +0.80 cm | — | (0.77–0.83), p<0.001 | Fig 5B |

### Işık-maruziyeti (Park Tab 1–4)
| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bazal BMI/BK/uyku (ışık-yok vs oda-içi/TV) | BMI 27.0 ± 5.7; BK 84.5 ± 13.8cm; uyku 7.1 ± 1.1sa (n=7 807) | BMI 29.2 ± 6.3; BK 89.6 ± 15.0cm; uyku 6.7 ± 1.3sa (n=5 124) | +2.2 BMI / +5.1cm / −0.4sa | — | — | Tab 1 (PMID 31180469) |
| Prevalan BMI≥30 PR (multi-adj) oda-içi/TV vs yok | 1 ref (%25.4) | %40.0 | — | PR 1.06 | (1.05–1.08), trend p<0.001 | Tab 2 |
| Prevalan BK≥88cm PR oda-içi/TV vs yok | 1 ref (%35.5) | %50.5 | +15.0pp | PR 1.22 | (1.18–1.28), trend p<0.001 | Tab 2 |
| Prevalan herhangi-ışık BMI≥30 PR | 1 ref | %29.4 | — | PR 1.03 | (1.02–1.03) | Tab 2 |
| İnsidan ≥5-kg RR (multi-adj) oda-içi/TV vs yok | 1 ref (1 080 olay/%15.6) | 893 olay/%21.5 | +5.9pp | RR 1.17 | (1.08–1.27), trend p<0.001 | Tab 3 |
| İnsidan BMI-+%10 RR oda-içi/TV vs yok | 1 ref (754/%10.9) | 591/%14.3 | +3.4pp | RR 1.13 | (1.02–1.26), p-trend 0.04 | Tab 3 |
| İnsidan fazla-kilo RR (BMI<25'ten ≥25'e, n=17 179) | 1 ref (459/%14.8) | 266/%21.5 | +6.7pp | RR 1.22 | (1.06–1.40), p-trend 0.03 | Tab 3 |
| İnsidan obezite RR (BMI<30'dan ≥30'a, n=31 188) | 1 ref (306/%5.8) | 246/%9.6 | +3.8pp | RR 1.33 | (1.13–1.57), p-trend <0.001 | Tab 3 |
| İnsidan obezite herhangi-ışık RR | 1 ref | 1 665 olay/%7.3 | — | RR 1.19 | (1.06–1.34) | Tab 3 + abstract-sonuç |
| Tabakalı ≥5-kg RR: normal/şişman/obez-bazal (oda-içi/TV vs yok) | normal 1.17 / şişman 1.15 / obez 1.06 | — | — | — | (1.00–1.38)/(1.01–1.32)/(0.93–1.21), etkileşim p=0.01 | Tab 4 |

- **Dağılım ölçüsü:** A: tanımlayıcı SD (Tab 1), sonuç HR (%95 GA) Cox + fark (%95 GA) lineer/mixed; ampirik-varyans SE. B: WMD/OR (%95 GA), I² (%73–97), random-effects (I²>%50). C: PR/RR (%95 GA) genelleştirilmiş-log-lineer (robust-hata), trend-ordinal. ← *(SEM yok; SEM ise SD'ye çevrilmedi — SEM raporlanmadı)*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) A: 7sa 67.0kg/BMI 24.9; B: havuz-içi grup-ortları Suppl Tab 2'de (ana metin WMD-only); C: ışık-yok BMI 27.0/BK 84.5cm, oda-içi/TV BMI 29.2/BK 89.6cm; insidans-paydalar Tab 3'te.
- **Doz–yanıt (K4):** A: 3 düzeyde monoton-azalan-ek (≤5 > 6 > 7 ≈ 8 ≈ ≥9; Fig 2'de 10-kg→25-kg HR 1.23→1.46 monoton-artan); B: doz yok (ikili kronotip/SJL; Tab 2'de anket-kalitesine göre etki-farkı var); C: 4-kademe monoton-artan prevalans/insidans (yok < minik < oda-dışı < oda-içi/TV; tüm trend p<0.05).
- **Zaman seyri:** A: fark 4-yılda görünür (+0.52kg), 10-yılda büyür (+1.02kg), 16-yılda kalır (+1.14kg); B: tek-kesit (zaman yok); C: tek-izlem 5.7y (ara-ölçüm yok).
- **Etki büyüklüğü (standardize):** hesaplanmadı (ham + HR/RR/PR tabloda; A küçük-mutlak, C küçük-orta, B BMI +0.44 küçük).
- **Dropout / kayıp veri:** A: 1986 yanıtlılarından analiz 68 183; sansür 65-yaş + KV/kanser/diyabet-dışı; kayıp-kişi-yılı metinde yok (medyan-izlem 12y). B: NA (meta; 2 kohort-izlem meta-dışı). C: izlem-BMI vermeyen 4 772 (%10.9) dışlandı (dışlananlar daha-ışıklı + daha-ağır: BMI 28.8 vs 27.3); ters-olasılık-ağırlığı + tek-kardeş + kanser-dışı duyarlılıkları sonucu değiştirmedi.
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A Fig 1 yıl-yıl ağırlık-eğrileri sayı-tablosuz (yalnızca grafik); B Fig 2B bel (ns, sayı verilmedi), Fig 3B HbA1c (ns), Fig 4C TG (ns), Fig 5A/C/D/E SJL-null panelleri (sayı verilmedi); C Fig akış-diyagramı (n-eleme), eTable uyku/diyet/aktivite-mediator-ayarlı sönümlü-sonuçlar (taşınmadı).

### Aleyhte-veri (K5, kayıt zorunluluğu — boş bırakılmadı)
- A-uyku-null: 8sa vs 7sa 16-yıl-fark −0.06kg (−0.36–0.24) ns + tam-adj +0.02 ns; ≥9sa +0.49 (−0.11–1.09) ns; 15-kg HR 8sa 1.00 (0.94–1.06) ns, ≥9sa 1.07 (0.95–1.20) ns; obezite HR 8sa 1.03 (0.97–1.08) ns, ≥9sa 1.05 (0.95–1.17) ns (Tab 2–3). Diyet/aktivite-ayar HR'ı sönümlendirmedi (mekanizma-aleyhi: alım/hareket-artığı yok; Tab 1'de kısa-uyuyan daha-AZ kalori bildirdi).
- B-kronotip-null: bel-çevresi akşam-vs-sabah FARK YOK (Fig 2B); HbA1c FARK YOK (Fig 3B); TG FARK YOK (Fig 4C); diğer-ölçüm alt-grubu BMI WMD +0.21 (−0.13–0.55) p=0.23 ns (Tab 2); SJL BMI/glukoz/HbA1c/HDL DÖRDÜ DE NULL (yalnızca bel +0.80cm pozitif, Fig 5). Havuz tamamı kesitsel + I² %73–97 (nedensellik-tavanı).
- C-ışık-gradyan/sensitivite: minik-gece-lambası PR/RR'ları zayıf (Tab 2'de 1.01–1.05; Tab 3'te ≥5-kg 1.01 (0.94–1.07) ns, BMI-+%10 1.04 (0.96–1.12) ns); tabakada obez-bazalda ≥5-kg RR 1.06 (0.93–1.21) ns + etkileşim p=0.01 (etki normal/şişmanda); uyku/diyet/aktivite-ek-ayarlı analizde ilişki SÜRDÜ (uyku-aracılığı-aleyhi: sönümlenmedi).
- Aranan ama bulunamayan aleyhte: erkek-çoğunluklu prospektif uyku→kilo kohortunda sıfır-etki (bu turda taranmadı; VA-169 borcu).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** üç eksen de aynı-yönlü ama KÜÇÜK-mutlak: kısa-uyku 16-yılda +0.7–1.1kg ek-kazanç ve ≥15-kg HR 1.1–1.3 (en-yağsızda obezite-HR 1.58); akşam-kronotipi BMI +0.44 ve glukoz/lipid-bozulması; oda-içi/TV-ışığı insidan-obezite RR 1.33 ve ≥5-kg RR 1.17. Doz-benzeri-gradyanlar (uyku-kısalığı, ışık-kademesi, eşik-kazanç eşiği) iç-tutarlı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** hiçbiri popülasyon-kaymasını açıklayacak BÜYÜKLÜKTE değil; 8sa/≥9sa-null + SJL-dört-null + minik-lamba-zayıflığı "daha-fazla-bozukluk = daha-fazla-kilo" genellemesini yasaklar; diyet/aktivite-sönümlenmemesi alım/hareket-kanalını DOĞRULAMAZ (ölçüm-kaba); kesitsel-kronotip + özbildirim-uyku/ışık nedensellik KURMAZ.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** üçü de randomizasyonsuz gözlemsel; artık-karıştırıcı (SES/psikiyatri/apne/depresyon/tenure) + ters-nedensellik (obezite→uyku/apne/ışık-açık-uyuma) dışlanamaz; B tamamı-kesitsel.
- **Ters nedensellik kontrolü (K7):** kısmen uygulanabilir; A: bazal-BMI-decile-ayarı + lean-tabakada DAHA-BÜYÜK etki (aleyhte-değil, destekleyici) ama tek-zamanlı-uyku + sansür-kuralı nedeniyle ayrıştırıcı-değil; C: bazal-ölçümlü-obezite + entry-BMI-tabakalı-izlem + gece-u yanıp-sık-uyanma-dışı-duyarlılık (RR 1.27–1.64'e YÜKSELDİ) ayrıştırıcı-veri sağlar ama apne/diyabet-kanalı modellenmedi; B: uygulanamaz (kesitsel).
- **İnsana çeviri mesafesi:** doğrudan insan verisi; ancak A yalnız-orta-yaş-kadın-hemşire (çoğunlukla-Beyaz), C yalnız-kadın + kızkardeş-kanser-öykülü-gönüllü, B heterojen-anket + yüksek-heterojenite → erkek/genç/yaşlıya teşmil yok.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** A: "kısa-uyku gelecek-kilo-artışı ve insidan-obeziteyle ilişkili; 7sa-altında uyku-yetersizliği obezite-önlemede yeni-hedef olabilir." B: "akşam-kronotipi ve büyük-SJL obezite ve olumsuz glukoz/lipid-profilleriyle ilişkili." C: "uyurken-ışık kilo-alımı ve fazla-kilo/obezite-gelişimi için risk-faktörü olabilir; gece-ışığını azaltmak obezite-önlemeye katkı sağlayabilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** A "yaklaşık-1kg/16y" küçük-mutlak özet-grafiklerde geri-planda, HR-görece-risk öne-çıkarıldı; B kesitsel-havuzdan "ilişkili" dili doğru ama Discussion'daki mekanizma-cümleleri (davranış/genetik/saat-geni) bu-veride test-edilmedi; C "uyku/diyet/aktiviteden-bağımsız" cümlesi ek-ayarlı-modellere dayanır (resmi-mediation yok, zaman-sırası kurulamaz) + TV/ışık-birleşik-kategorisi ışık-şiddeti/lüks-ölçümü içermez.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** A: tek-zamanlı-özbildirim-uyku (16-yıl-sabit-varsayımı; non-diferansiyel-yanlış-sınıflama nule-eğimli), özbildirim-kilo, yalnız-kadın-hemşire, 65-yaş-sansürü yaş-etkisini keser, horlama/vardiya kaba-ayarlı, kortikosteroid/psikiyatri-eksik, depresyon-ölçümü uyku-sorusundan SONRA (1992/1996); B: anket-heterojenliği (MEQ/tek-soru/MSF karışık), kronotip-sayı-katmanları farklı (en-uç-katman-karşılaştırması), T2DM/antidiyabetik-lipid-ilaç-karıştırıcısı, izlem-dışlama; C: maruziyet-özbildirim-4-kategori (lüks-sü hafta-ölçümü yok, TV-ışık-birleşik), izlem-kilo-özbildirim, %10.9-izlem-kaybı (dışlanan-daha-ağır/ışıklı), gönüllü-kohortu (kızkardeş-kanserli), tek-izlem-noktası, gece-atıştırma/SES-artığı.
- **Seçim analizleri (kayıt zorunluluğu):** (i) entry-BMI: A Tab 1 + Tab 3 lean/obez-tabakalı (lean'da etki-BÜYÜK: 1.58 vs 1.14); C Tab 4 bazal-BMI-tabakalı (obezde SÖNDÜ: 1.06 ns, etkileşim p=0.01) + bazal-ölçümlü Tab 1; B entry-BMI-ayarı havuz-içi-bildirimli (çoğu-çalışma ayarlı) ama insidans-kısıtı YOK (kesitsel); (ii) exit-direction: A vardiya-öyküsü kovaryat (tenure-gradyanı modellenmedi); C izlemde-kanser-dışı + gece-sık-uyanma-dışı + şekerleme-dışı duyarlılıkları (etki BÜYÜDÜ); (iii) yanıt-veren/vermeyen: C dışlanan-vs-dahil Tab-karşılaştırmalı (yukarıda); A yanıtsız-karşılaştırması YOK; (iv) sağlıklı-çalışan: A hemşire-kohortu + 65-yaş-sansürü, C gönüllü-kohortu — yönü belirsiz, açıkça-modellenmedi.
- **İstatistik sorunlar:** A: çoklu-zaman×çoklu-eşik (şişme-riski; Fig 2 eşiği-monoton ama CI-genişliyor), Tab 3 dipnot-n-tutarsızlığı (metin 59 813 vs tablo-notu 58 863 non-obez; olay 9 509 sabit — ana-oturum-notu); B: I² %73–97 (random-effects'e rağmen havuz-sayısı şişkin-görünebilir), alt-grup-çokluğu + küçük-çalışma-etkisi, huni-grafiği-görsel (sayısal-test yok); C: çoklu-sonlanım×tabaka (Tab 4 etkileşimleri düzeltmesiz), trend-testi ordinal-kodlu (eşit-aralık-varsayımı), PR/RR-robust-hata (nadir-olmayan-sonlanımda OR-şişmesi yok — PR/RR-doğru).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** A: NIH DK58845/P30DK46200/CA87969/AG024837/HL073146/HL081385 + AHA; Malhotra/White solunum-cihaz-firmalarıyla ilişkili (beyan-eksiği yok); B: Beijing-NSF 7202216 + NSFC 81970698 + NKRDP 2018YFC1314100; ticari-ilişki yok beyanı; C: NIEHS-intramural Z01-ES044005; çıkar-çatışması yok beyanı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var ___ ; etki büyüklüğü tekrarda ___ (ana oturum doldurur)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no) (ana oturum işler)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum işler)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (yok — bu turda atıf-listesi taranmadı; ana oturum isterse: Hasler-2004 psikiyatri-riskli-kohort + Gangwisch-2005 NHANES-I + Obayashi-yaşlı-Japon-lüks-ölçümü + UK-kadın-ışık-kesiti)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı) (ana oturum işler)
