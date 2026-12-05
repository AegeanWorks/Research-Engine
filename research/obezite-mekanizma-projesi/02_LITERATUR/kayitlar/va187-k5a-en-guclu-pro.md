# ÇALIŞMA KAYDI — VA-187 K5a EN-GÜÇLÜ PRO (GI-sürücüsü steelman)

> K5a adversarial steelman: GI/rafine-tahıl → prospektif kiloadsı tezinin EN GÜÇLÜ Fig-düzeyi kaydı. Figür+supplement-only kuralıyla okundu; yazar cümlesi yalnızca YAZAR İDDİASI'nda.

---

## KÜNYE
- **Başlık:** Association between changes in carbohydrate intake and long term weight changes: prospective cohort study
- **Yazarlar / yıl / dergi:** Wan Y, Tobias DK, Dennis KK, Guasch-Ferré M, Sun Q, Rimm EB, Hu FB, Ludwig DS, Devinsky O, Willett WC / 2023 / BMJ (382:e073939)
- **DOI / PMID:** DOI 10.1136/bmj-2022-073939 · PMID 37758268 · PMCID PMC10523278 (CC BY-NC open access)
- **Tam metne erişildi mi:** evet (PMC tam metin + Tab1-3 + Fig1-2 ana metinde; sayı abstracttan değil Fig/Tab'dan)
- **Supplement okundu mu:** evet (kısmi-Fig-düzeyi: Suppl Fig1 kohort-tutarlılık + Suppl Fig2 beşli-lineerlik + Suppl Fig3 substitüsyon + Suppl Tab1-14 atıfları ana metinde doğrulandı; ham suppl PDF ayrıca indirilmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5a swarm worker (T350 VA-187)

## SINIFLANDIRMA
- **D kodu:** D3z (insan prospektif kohort, öz-bildirim maruziyeti — FFQ-GI + öz-bildirim kilo; biyobelirteç yok → D3 değil D3z; GUIDELINE §3.1 + T350 ölçüm-tavanı)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = 100 g/gün karbonhidrat-değişim birimi (lif için 10 g/gün; GI için 10 birim; GL için 100 birim); insanda ölçülen aralık = aynı kohortlarda 4-yıllık değişim dağılımı (örn. total karbonhidrat 4y değişim 5–95 centil ≈ −104/+112 g/gün, Tab1; lif/starch/şeker değişimleri onlarca g/gün bandında, Suppl Tab2) → oran ≈ 1 kat, fizyolojik aralık içinde
- **İlgili katman(lar):** L1 (organizma-düzeyi ağırlık/enerji akışı) + L4 (glisemik/insülin sinyali; GI/GL tanımı gereği)
- **İlgili hipotez kartı/kartları:** H05 (rafine karbonhidrat/glisemik yük → insülin) · Ç-61 (sürücü mü, mediatör mü — pozitif kol)
- **Rakip model bağlantısı:** M-CIM (lehte steelman) / M-EBM (enerji-aracılıklı alternatif; total-enerji ayarlı analizde atenuasyon) / M-UPF (H01-örtüşme tavanı; UPF/ED ayarı yok)

## TASARIM
- **Model sistemi:** insan popülasyonu; 3 ABD sağlık-çalışanı kohortu: Nurses' Health Study (kadın), Nurses' Health Study II (kadın), Health Professionals Follow-up Study (erkek); ortalama yaş ~50.2; %83.5 kadın; baseline'da ≤65 yaş + diyabet/kanser/KVH/solunum/nörodejeneratif/gastrik/KBH/lupus yok
- **n:** toplam 136 432 (NHS 46 722 + NHSII 67 186 + HPFS 22 524); analiz birimi = kişi-4y-aralığı (her katılımcıdan ~6 tekrarlı 4y aralığı, unstructured correlation + robust variance ile); **biyolojik replikat** 136 432 kişi / teknik replikat yok (FFQ tekrarlı ölçüm, validasyon ayrı)
- **Süre:** 4-yıllık değişim aralıkları; toplam 24 yıl (NHS 1986–2010; NHSII 1991–2015) + 28 yıl (HPFS 1986–2014)
- **Maruziyet / müdahale:** FFQ (>130 madde) ile 4y karbonhidrat-değişimi: total karbonhidrat, GI, GL, form (lif/nişasta/ilave-şeker/doğal-şeker/glukoz-ekivalanı/fruktoz-ekivalanı), kaynak (tam-tahıl/rafine-tahıl/meyve/nişastalı-sebze/nişastasız-sebze) + major gıdalar (tam-tahıl/rafine-tahıl/meyve/sebze/şekerli-içecek). GI hesabı = Σ(karb-içerik × porsiyon × GI)/total-karb; GL = aynı pay/total-karb'a bölmeden (uluslararası GI tablosu referanslı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** gözlemsel — kontrol yok; referans = Fig1'deki referans katılımcı (NHS kadını, 55y, hiç-sigara, BMI 25, TV 0–1sa, uyku 7–8sa, 2006–10 aralığında aktivite/alkol/diyet-değişimi sıfır) + beşli-analizde en-düşük-değişim dilimi; substitüsyon-modelde izo-servis/izokalorik yer-değiştirme
- **Randomizasyon:** yok (gözlemsel kohort) · **Körleme:** katılımcı — / uygulayıcı — / analiz — (körleme yok)
- **Birincil sonlanım (önceden belirlenmiş):** 4-yıllık kilo değişimi (kg; negatif değer = daha-az-kilo-alımı, kısmen kilo-kaybı)
- **Ölçüm yöntemi:** kilo = öz-bildirim tartı (bienal; validasyon: personel-ölçümüyle Spearman 0.96); GI/FFQ validasyonu = 7-günlük-diyet-kaydına karşı Pearson 0.69 (total-karb), 0.66 (lif), 0.74 (şeker)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması var mı?) registry yok (gözlemsel kohort; ClinicalTrials kaydı yok); sonlanım-kayması değerlendirilemez; alt-grup analizleri (BMI/cinsiyet/yaş) hipotez-üretici sayılır

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — N/A (insan kohortu)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — N/A
- [ ] Sükroz/nişasta eşlenmiş — N/A
- [ ] Termonötralite belirtilmiş (___ °C) — N/A
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — N/A
- [ ] Barındırma (tekli/çoklu) belirtilmiş — N/A
- [ ] Her iki cinsiyet — N/A (insan: kadın+erkek var, %83.5 kadın)

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — N/A
- [ ] Serum tipi/konsantrasyonu ___ — N/A
- [ ] O₂ gerilimi ___ % — N/A
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — N/A
- [ ] Hücre hattı + pasaj no ___ — N/A
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — N/A

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| 4y kilo değişimi, kohort-ortalaması (tüm kohort) | NHS 69.1 kg (SD 13.6), BMI 25.7 (SD 4.8) → 4y +1.2 kg (5–95c −6.8/+9.1) | NHSII 69.9 kg (SD 15.8), BMI 25.7 (SD 5.5) → 4y +1.8 kg (−6.8/+11.3); HPFS 82.7 kg (SD 12.1), BMI 25.8 (SD 3.3) → 4y +0.8 kg (−5.4/+6.8); havuzlu +1.5 kg/4y (5–95c −6.8/+10.0), 24y toplam +8.8 kg | — (baz mutlak ölçek) | — | — | Tab1 |
| GI +10 birim → 4y kilo değişimi (multivariable) | referans değişimsiz GI | +10 GI birim artışı | +1.2 kg daha-fazla-kilo-alımı | baz +1.5 kg/4y'a göre ~%80 ek | %95 CI 1.2–1.3, p<0.001 | Tab2 |
| GL +100 birim → 4y kilo değişimi | referans | +100 GL birim artışı | +0.7 kg | ~%47 ek | 0.6–0.7, p<0.001 | Tab2 |
| Nişasta +100 g/gün → 4y kilo | referans | +100 g/gün nişasta artışı | +1.5 kg | ~%100 ek (4y ortalamasını ikiye katlar) | 1.4–1.5, p<0.001 | Tab2 |
| İlave-şeker +100 g/gün → 4y kilo | referans | +100 g/gün ilave-şeker | +0.9 kg | ~%60 ek | 0.8–1.0, p<0.001 | Tab2 |
| Lif +10 g/gün → 4y kilo | referans | +10 g/gün lif | −0.8 kg (daha-az-alım) | ~%53 azaltım | −0.8/−0.8, p<0.001 | Tab2 |
| Rafine-tahıl-karbı +100 g/gün → 4y kilo | referans | +100 g/gün rafine-tahıl-karbı | +0.8 kg | ~%53 ek | 0.7–0.9, p<0.001 | Tab2 |
| Nişastalı-sebze-karbı +100 g/gün → 4y kilo | referans | +100 g/gün (bezelye/mısır/patates) | +2.6 kg | ~%173 ek | 2.4–2.8, p<0.001 | Tab2 |
| Tam-tahıl-karbı +100 g/gün → 4y kilo | referans | +100 g/gün tam-tahıl | −0.4 kg | ~%27 azaltım | −0.5/−0.3, p<0.001 | Tab2 |
| Meyve-karbı +100 g/gün → 4y kilo | referans | +100 g/gün meyve | −1.6 kg | ~%107 azaltım (ortalama alımı aşar, kısmen kayıp) | −1.7/−1.5, p<0.001 | Tab2 |
| Nişastasız-sebze-karbı +100 g/gün → 4y kilo | referans | +100 g/gün | −3.0 kg | ~%200 (net-kayıp yönü) | −3.3/−2.7, p<0.001 | Tab2 |
| Total-karb +100 g/gün → 4y kilo | referans | +100 g/gün total-karb | +0.2 kg | ~%13 ek | 0.2–0.2, p<0.001 | Tab2 |
| Glukoz-ekivalanı +100 g/gün → 4y kilo | referans | +100 g/gün | +1.5 kg | ~%100 ek | 1.4–1.5, p<0.001 | Tab2 |
| BMI-tabakalı GI-etkisi (Normal BMI<25 / Fazla 25–29 / Obez ≥30) | normal +0.6 kg (0.5–0.6) | fazla +1.7 kg (1.6–1.7); obez +2.8 kg (2.6–2.9) | obez−normal fark +2.2 kg /10-GI-birimi | ~4.7 kat güçlenme | P-interaction <0.001 (tümü) | Tab3 |
| BMI-tabakalı nişasta-etkisi | normal +0.8 kg (0.7–0.8) | fazla +2.1 kg (2.0–2.2); obez +4.0 kg (3.8–4.3) | obez−normal +3.2 kg /100g | ~5 kat | P-int <0.001 | Tab3 |
| BMI-tabakalı rafine-tahıl-etkisi | normal +0.5 kg (0.5–0.6) | fazla +1.5 kg (1.3–1.6); obez +2.7 kg (2.5–3.0) | obez−normal +2.2 kg /100g | ~5.4 kat | P-int <0.001 | Tab3 |
| BMI-tabakalı nişastalı-sebze-etkisi | normal +1.3 kg (1.1–1.5) | fazla +3.7 kg (3.4–4.0); obez +5.8 kg (5.3–6.4) | obez−normal +4.5 kg /100g | ~4.5 kat | P-int <0.001 | Tab3 |
| Çapraz-tabakalı lif×nişasta/ilave-şeker (beşliler) | referans katılımcı (Fig1: NHS 55y, hiç-sigara, BMI 25, TV 0–1sa, uyku 7–8sa, değişim-sıfır) | lif-artırıp nişasta/ilave-şekeri-azaltanlar net-kilo-kaybı yönüne geçer (Fig1 ısı-haritasi; değerler Fig1'de) | yön-tersinmesi (kazanç→kayıp) | — | Fig1 (multivariable) | Fig1 |
| Substitüsyon: rafine-tahıl/nişastalı-sebze/şekerli-içecek → tam-tahıl/meyve/nişastasız-sebze (eşit-servis, izokalorik modelde) | referans diyet | yer-değiştirme | daha-az-kilo-alımı yönü (katsayı-farkı β1−β2, %95 CI Fig2'de; örn. metinde rafine→tam-tahıl/meyve/sebze negatif) | — | multivariable + total-enerji-kontrollü model | Fig2 + Suppl Fig3 + Suppl Tab14 (servis-gramları) |

- **Dağılım ölçüsü:** SD (Tab1 baz) / %95 CI (Tab2-3 etki); SEM değil → çeviri gerekmedi. 4y kilo-değişim dağılımı 5–95 centil ile verildi (−6.8/+10.0 havuzlu).
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Tab1: NHS 69.1 kg/BMI 25.7; NHSII 69.9 kg/BMI 25.7; HPFS 82.7 kg/BMI 25.8; havuzlu 4y +1.5 kg, 24y +8.8 kg. GI baz 52.5/52.5/53.1 (SD 3.7/4.1/3.5); GL baz 116.3/118.1/130.1 (SD 41.8/44.9/47.9). % farklar bu +1.5 kg/4y bazına oranlandı (negatif = daha-az-alım).
- **Doz–yanıt (K4):** kaç doz seviyesi 5 (beşli-değişim dilimleri) ; monotonik mi evet (Suppl Fig2: azalış-dilimleri artış-dilimlerinin tersi, genel-lineer) ; eğrinin şekli lineer (Tab2 sürekli-model + Suppl Fig2 beşli-trendi uyumlu; 3 kohortta yön+büyüklük benzeri, Suppl Fig1).
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü 4-yıllık eşzamanlı-değişim penceresi (aralıklı-tekrarlı; akut-gün/saat verisi yok — kohort tavanı).
- **Etki büyüklüğü (standardize):** yazar SMD vermedi; ham β/CI yukarıda (K5 steelman ham-etkiyle kuruldu; standardize edilmedi).
- **Dropout / kayıp veri:** % — (kişi-aralık dışlamaları: >65y sansür + tanı-öncesi-6y sansür + gebelik-aralık-dışlama (NHSII) + implausible-enerji-dışlama + eksik-diyet/kilo-dışlama); kayıp-kovaryet %6.1 uyku / %4.3 TV / %0.3 sigara (missing-indicator) + fiziksel-aktivite %5.6 (last-value-carried) + 10×multiple-imputation duyarlılık benzeri (metin) → ITT/per-protocol yok (gözlemsel).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig1 çapraz-beşli mutlak-kg değerleri (referans-katılımcı-ankrajlı; tablo-dışı, figürden); Fig2 servis-substitüsyon β-farkları + CI (ana-metinde yön, sayıda Fig2/Suppl Tab14); Suppl Fig1 kohort-ayrı β'lar (yön+büyüklük tutarlı); Suppl Fig2 beşli-lineerlik eğrileri; Suppl Tab2 maruziyet-aralıkları (E1-gerekçesi); Suppl Tab3 enerji-korelasyonu (multikolinearite-gerekçesi).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aynı-kişide 4y GI/GL/nişasta/rafine-tahıl-artışı eşzamanlı daha-fazla-kilo-alımıyla lineer-ilişkili; lif/tam-tahıl/meyve/nişastasız-sebze-artışı ters-yönlü; etki obez/fazla-kiloluda 4–5 kat güçlü (Tab3, P-int<0.001); 3 kohortta tekrarlanabilir yön (Suppl Fig1); izo-servis/izokalorik yer-değiştirmede rafine→tam/meyve/sebze daha-az-alım yönünde (Fig2). K5 steelman-iskeyi: prospektif-değişim + doz-lineerlik + substitüsyon + duyarlılık (BMI-tabakası) dörtlüsü GI-tezinin eldeki en-güçlü-gözlemsel-ayağıdır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** GI-özgüllüğü göstermiyor (total-enerji primer-modelde YOK; enerji-ayarlı duyarlılıkta atenuasyon → enerji-aracılılığı dışlanmadı); UPF/ED/protein-oranı-ayarlı bağımsız-GI-etkisi göstermiyor (H01-tavanı); akut-günlük nedensellik/zaman-önceliği göstermiyor (eşzamanlı 4y-değişim, lag-yok); popülasyon-atfedilebilir-pay / eklemli-trend göstermiyor (VA-187-eklemli-seri bu makalede yok); RKÇ-sert-sonlanım göstermiyor (gözlemsel).
- **Nedensellik etiketi (K6):** KATKILI (contributory) · **Gerekçe:** değişim-üzerine-değişim prospektif-tasarım + lineer-doz (beşli) + kohort-içi-tutarlılık + substitüsyon + BMI-etkileşimi KORELE'den güçlü; ama randomizasyon/biyobelirteç/lag/MR yok + enerji-aracılılığı + FFQ-tavanı + H01-ayar-yokluğu → GEREKLİ/YETERLİ kurulamaz; KATKILI steelman-tavanıdır.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi evet ; ayrıştırıcı veri var mı kısmi — artı: >65y-dışlama + tanı-öncesi-6y-sansür + gebelik-aralık-dışlama + tekrarlı-değişim (tek-bazal-değil); eksi: maruziyet+sonlanım AYNI-4y-penceresinde eşzamanlı (öncelik kurulamaz; kilo-artışı→diyet-değişimi simultanitesi dışlanmadı), lagged/MR-yok → K7-kısmi, tam-değil.
- **İnsana çeviri mesafesi:** ABD sağlık-çalışanları (hemşire/doktor; %83.5 kadın, ağırlıklı-beyaz, sağlık-okuryazarlığı-yüksek) → genel-popülasyon/SES/ülke-genellenebilirliği sınırlı; FFQ-GI hesaplamalı-maruziyet (ölçülen-GI-değil); 4y-pencere (günlük-postprandiyal-mekanizmaya uzak); erkek-verisi HPFS-tek-kohortla sınırlı (toplam-etki kadın-ağırlıklı).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Bulgular karbonhidrat-kalite/kaynağının uzun-dönem-kilo-yönetiminde potansiyel-önemini vurguluyor; özellikle fazla-kilolu/obezlerde; ilave-şeker/şekerli-içecek/rafine-tahıl/nişastalı-sebze sınırlandırılıp tam-tahıl/meyve/nişastasız-sebzeye yönelinmesi kilo-kontrolünü destekleyebilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yön/lineerlik/substitüsyon Tab2-Tab3-Fig1-Fig2 ile uyumlu; ama "kalite/kaynak-önemi" cümlesi H01-bağımsız-GI-özgüllüğü gibi okunabilir — oysa enerji-ayarlı-atenuasyon + UPF/ED-ayarsızlığı yazar-metninde de notlu (tartışmada mekanizma olarak insülin/depolanma hipotezi + enerji-aracılılığı kabulü var); bağımsız-sürücü-okuması veriyi aşar.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** FFQ-D3z-tavanı (öz-bildirim-GI; porsiyon/bellek-hatası; GI-tablosu-atama-hatası; diyet-değişimi-korelasyonlu-hata); kilo öz-bildirimi (r=0.96'ya rağmen sistematik-alt-bildirim riski); concurrent-4y-değişim (temporal-öncelik-zayıf); total-enerji primer-dışı (bilinçli-mediation-gerekçeli ama GI-özgüllük-tavanı); H01/UPF/ED-ayarı-YOK (en-ağır-tavan: rafine-tahıl-etkisi UPF-matriksinden ayrışmadı); kohort-seçiciliği (sağlık-çalışanı, kadın-ağırlık, ABD-beyaz-ağırlık); rezidüel-konfounder (uyku/TV/aktivite kaba-kategorik; SES-change yalnızca-duyarlılıkta).
- **İstatistik sorunları:** çoklu-karşılaştırma (çoklu-karb-formu/kaynağı; α<0.005 ile kısmi-kontrol); alt-grup (BMI/cinsiyet/yaş/aktivite/alkol/ırk — Tab3 + Suppl Tab8-13 hipotez-üretici); outlier-trunkasyon (0.5/99.5 centil) + mutual-adjustment (nişasta/şeker/lif-birlikte; yüksek-korelasyon Suppl Tab3 → multikolinearite-riski metinde notlu); BMI-analizi Fig-değil Tab3 (etkileşim-gücü büyük ama baz-BMI-tabakası kondisyonlu).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH-fonlu; yazar-kadrosunda M-CIM-yanınıyla-bilinen isim (Ludwig) var → tasarım-seçimi (GI/GL-vurgusu, enerji-ayarını-primer-dışı-bırakma) dikkat-sinyali; ama Tab2-3/Fig1-2 ham-β'ları geçersiz-kılmaz.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar kısmi — iç-tekrar güçlü (3-kohort Suppl Fig1 yön+büyüklük-tutarlı); dış-tekrar bu-kayıtta-yok (Lim-2021 beyaz-pirinç-pozitifi yön-uyumlu ama farklı-popülasyon/maruziyet; Avrupa-Du-2009 GI-kilo-null'u ile gerilim → K10-kısmi/çelişkili-literatür).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** Ç-61-pozitif-kol + iddia-1087-prospektif-pozitif (GI/GL/nişasta/rafine-tahıl → 4y-kilo; KATKILI-tavanlı)
- **Bu çalışmanın zayıflattığı iddia(lar):** H05-bağımsız-sürücü-okuması (H01/UPF-ayar-yokluğu + enerji-atenuasyonu → bağımsız-sürücü-olarak-taşınamaz; 1091-mediatör-hükmüyle-uyumlu)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Lim CGY ve ark. 2021 J Nutr 151:2372–2382 (PMID 33978192; n=3 064 Singapore-Multi-Ethnic-Cohort, 21–65y, 6y; beyaz-pirinç +0.25 kg/servis/gün, soft-drink +0.69 kg; beyaz-pirinci tam-tahılla-değiştirme −0.68 kg, sebzeyle −0.33 kg, derisiz-tavukla −0.79 kg, yumurtayla −0.87 kg; DASH +5-puan −0.34 kg; AHEI +10-puan −0.35 kg; K5a-ikinciaday — bu-kayıtta-Fig-açılmadı, iddia-üretmedi) · Du H ve ark. 2009 Int J Obes GI/GL-null (K10-gerilim-adayı) · Wu-2026/Ni-2022 düşük-GI-RKÇ (K5a-RKÇ-ayağı, ayrı-kayıt) · uluslararası-GI-tablosu (Atkinson-2008; GI-atama-kaynağı, K12-zinciri)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı) VA-187: prospektif-biyobelirteç-GI + H01/UPF-ayarlı-joint-model + lagged-değişim + eklemli-GI-trend-serisi (bu-makalede-yok)

---
*K5a-hüküm-notu: Fig-düzeyi (TASLAK-değil; tam-metin-açık). Neden-en-güçlü-pro: 136 432-kişi + 24/28y-tekrarlı-4y-değişim + GI/GL-doğrudan + rafine-tahıl-özgül-β (+0.8 kg/100g) + nişasta-β (+1.5 kg/100g) + lineer-beşli + izokalorik-substitüsyon + BMI-etkileşimi (obezde-4–5kat) + 3-kohort-tutarlılık — Lim-2021'den (n=3 064, tek-popülasyon, GI-yok, +0.25 kg/servis) her-ölçütte-üstün. Tavan: D3z + H01-ayarsız + concurrent-pencere → KATKILI-steelman, bağımsız-sürücü-değil.*
