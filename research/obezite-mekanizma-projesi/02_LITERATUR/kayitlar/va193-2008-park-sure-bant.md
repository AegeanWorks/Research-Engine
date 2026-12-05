# ÇALIŞMA KAYDI — VA-193 göç gradyanı (süre-bantları × nativity, ölçümlü)

## KÜNYE
- **Başlık:** Place of birth, duration of residence, neighborhood immigrant composition and body mass index in New York City
- **Yazarlar / yıl / dergi:** Park Y, Neckerman KM, Quinn J, Weiss C, Rundle A / 2008 / Int J Behav Nutr Phys Act 5:19
- **DOI / PMID:** DOI 10.1186/1479-5868-5-19 / PMID 18394171 / PMCID PMC2373307
- **Tam metne erişildi mi:** evet (PMC açık erişim; Tablo 1–4 sayıları alındı; 2026-11-04 doğrulandı)
- **Supplement okundu mu:** yok (supplement yok; "sonuçlar istek üzerine verilir" notu Tablo 3-altı mahalle-etkileşim analizleri için)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-193 tarama

## ARAMA KANITI (VA-193 protokolü)
- **Arama dizesi:** TITLE_ABS:(immigrant OR migrant) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(generation OR duration OR "age at arrival")
- **Kaynak:** Europe PMC REST (`resultType=core`), tarih damgası 2026-11-04
- **Dönen sonuç sayısı:** hitCount = **179**
- **Seçim gerekçesi:** 179 sonuç içinden kalış-SÜRESİNİ 5 bantta (<5 / 5–9 / 10–14 / 15–24 / 25+) ölçümlü BMI ile kesen TEK tasarımdır (süre-dozu ≥5 kat). Omurga-dışı; Creighton 2012'nin 2-kademeli süresini 5 kademeye + etnik-tabakaya genişletir; mahalle dil-izolasyonu tampon-testi ekler.

## SINIFLANDIRMA
- **D kodu:** D3 (öneri) · **Gerekçe:** kesitsel insan epidemiyolojisi; sonlanım klinik ölçüm (kayıt-merkezlerinde klinik terazi + rijit stadiometre; öz-bildirim yok). NOT: gönüllü-örneklem (temsiliyet uyarısı — yazar Census/DOHMH ile karşılaştırıp temsilî bulduğunu raporluyor).
- **E kodu:** E1 (öneri) · **Gerekçe:** kullanılan doz = gerçek göç maruziyeti — kalış-süresi 5 bandı (<5 ref-alt, 5–9, 10–14, 15–24, 25+ yıl; en-düşük vs en-yüksek bant ≈ ≥5 kat süre dozu) ; insanda ölçülen aralık = aynı örneklem-içi süre gradyanı ; oran = ≈5–10 kat.
- **İlgili katman(lar):** L1 (fenotip: sürekli BMI) + L10 (fiziksel/çevresel bağlam — mahalle yabancı-oranı + dilsel izolasyon, ½-mil tampon + Census 2000)
- **İlgili hipotez kartı/kartları:** T277 göçmen obezite geçişi (S00.10: süreye göre yakınsama hızı + etnik-tabaka farkı)
- **Rakip model bağlantısı:** M-DEV (birincil — süre doğal deneyi; kohort-karışımı uyarısıyla) + M-EBM (mahalle gıda-çevresi yolu, ölçülmedi)

## TASARIM
- **Model sistemi:** insan popülasyonu; New York City 5 ilçe yetişkin gönüllüleri (Ocak 2000–Aralık 2002 taraması); 6 ırk/etnik tabaka (Asyalı, siyah-Afrikalı-Amerikalı, siyah-Karayipli, beyaz, Hispanik, diğer)
- **n:** toplam 13.011 (doğum-yeri bilgili); yabancı-doğumlu %33 (n=4.306) / yerli 8.705. Tabaka: Hispanik 2.616 (yerli 1.200 / yabancı 1.416); Asyalı 1.530; siyah-Karayipli 638; beyaz 6.144.
- **Süre:** kesitsel; nativity × süre-bantları + mahalle-bağlamı karşılaştırması
- **Maruziyet / müdahale:** doğum-yeri (Porto Riko-doğumlular yabancı sayıldı) × kalış-süresi bantları (<5 / 5–9 / 10–14 / 15–24 / 25+ yıl; yerlilerin %99'u "25+ yıl" kutusunda) + mahalle yabancı-oranı / dilsel-izolasyonlu-hane-oranı (yüksek = >%75. persentil: yabancı ≥%44, izolasyon ≥%25). KUŞAK (G1/G2) YOK; VARIŞ-YAŞI BANDI YOK.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ABD-doğumlular (süre-tablo referansı) + düşük-izolasyon mahalleleri (etkileşim karşılaştırması)
- **Randomizasyon:** yok · **Körleme:** yok
- **Birincil sonlanım (önceden belirlenmiş):** sürekli BMI farkı (multilevel lineer, SAS Proc Mixed; Community District kümeleme; yaş + cinsiyet + eğitim + mahalle-yoksulluğu + etnisite ayarlı)
- **Ölçüm yöntemi:** klinik terazi + rijit stadiometre (kayıt-merkezlerinde ölçüm; öz-bildirim yok)
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel; K9 yok)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ABD-doğumlu) | Maruziyet (ayarlı BMI farkı β vs yerli) | Mutlak fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|
| BMI, TÜM örneklem (Model 1) | ref | yabancı −1,09 | Tab 1 ham ort.: yerli/yabancı yaş ≈46/47; mahalle-yabancı-ort. 0,29/0,41 | %95 GA −1,37,−0,81; p<0,0001 | Tab 2 |
| BMI, HİSPANİK (Model 1) | ref | yabancı −1,17 | — | %95 GA −1,67,−0,67; p<0,0001 | Tab 2 |
| BMI, ASYALI / siyah-Karayipli / beyaz | ref | −0,66 / −1,41 / −0,95 | etnik-tabaka: en zayıf Asyalı, en güçlü siyah-Karayipli | Asyalı p=0,08 (eşik-altı); Karayipli p=0,07; beyaz p<0,0001 | Tab 2 |
| BMI süre-trendi, TÜM (ref yerli) | ref (0) | 25+y −0,78; 15–24 −1,15; 10–14 −1,42; 5–9 −1,27; <5 −1,59; trend −0,34 | bant-farkı <5 ile 25+ arası ≈0,8 BMI-birimi | tüm bantlar p<0,0001; trend p<0,0001 | Tab 3 |
| BMI süre-trendi, HİSPANİK (ref yerli) | ref | 25+y −0,88; 15–24 −1,01; 10–14 −1,97; 5–9 −2,44; <5 −2,21; trend −0,54 | en-yeni − en-eski ≈1,3 BMI-birimi | 25+y p=,002; 15–24 p=,02; 10–14 p=,0002; 5–9 p=,0003; <5 p=,003; trend p<,0001 | Tab 3 |
| BMI süre-trendi, ASYALI | ref | −0,63 / −0,50 / −0,78 / −0,84 / −0,79; trend −0,11 | — | trend p=0,07 (eşik-altı); Asyalı-Hispanik trend-farkı p<0,0001 | Tab 3 |
| Mahalle dil-izolasyonu (Hispanik, Model 3) | — | β −2,97 (1-birim izolasyon-farkı başına BMI-farkı) | — | %95 GA −5,67,−0,28; p=0,03 (yalnızca Hispanikte anlamlı) | Tab 2 |
| Hispanik ayarlı-ortalama BMI: düşük-izolasyon mahalle | yerli 29,64 (30,11–29,18; n=974) | yabancı 28,28 (28,67–27,89; n=986) | −1,36 BMI-birimi | p<0,0001 | Tab 4 |
| Hispanik ayarlı-ortalama BMI: yüksek-izolasyon mahalle | yerli 28,64 (29,56–27,72; n=226) | yabancı 28,22 (28,86–27,59; n=430) | −0,42 BMI-birimi | p=0,79 (ns); nativity × izolasyon etkileşimi p=0,27 (ns) | Tab 4 |

- **Eksen kapsamı (3 eksenden):** KUŞAK ✗ (yok; nativity ikili) + SÜRE (5 bant) ✓ + VARIŞ-YAŞI ✗ (yok) + MAHALLE-bağlamı ✓ (tasarımın derin ekseni)
- **Ölçüm türü:** ÖLÇÜLMÜŞ (klinik; öz-bildirim yok)
- **Dağılım ölçüsü:** lineer β + %95 GA (Tab 2/Tab 4); Tab 3'te GA YOK (yalnızca p-değeri) ← kısmi zayıflık
- **Baz değer (baseline) ve mutlak ölçek:** Hispanik düşük-izolasyon yerli-ortalaması 29,64 (obezite eşiğinde); yabancı-doğum farkı −1,1 ila −2,4 BMI-birimi bandında
- **Doz–yanıt (K4):** 5 kademe; YAKLAŞIK monoton (yerliye-yakınsama) ama tam değil — Hispanikte dip 5–9 bandında (−2,44), <5 bandı daha yüksek (−2,21); tüm-örneklemde dip <5 bandında (−1,59)
- **Zaman seyri:** kesitsel — süre = kohort-karışımlı (yazar Discussion'da açıkça tartışır: Çin 1992–2002 %50 obezite-artışı örneği)
- **Etki büyüklüğü (standardize):** süre-trendi Hispanik −0,54/bant-adımı; mutlak ≈1,3 BMI-birimi (klinik anlamlı)
- **Dropout / kayıp veri:** kesitsel gönüllü-taraması; 13.102 → 13.011 (91 doğum-yeri-eksik); kayıp-yönetimi belirtilmemiş
- **Raporlanan ama tabloda olmayan:** Figür yok; Tab 3-altı mahalle × süre etkileşimleri "etkileşim yok" diye metinle geçilmiş (sayı yok — istek-üzerine)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (i) En temiz SÜRE-gradyanı bu turda burada: 5 bant + GA'lı trend (Hispanik −0,54, p<,0001). (ii) Etnik-tabaka: süre-eğrisi Hispanikte en güçlü/tutarlı, Asyalıda eşik-altı — "tek göç-eğrisi" yok. (iii) Mahalle tamponu SADECE Hispanikte ve SADECE dil-izolasyonunda (yabancı-oranı hiçbir tabakada anlamlı değil); yüksek-izolasyonda nativity-farkı silinir (−0,42, p=,79) ama etkileşim-terimi ns (p=,27) — tampon-kanıtı TANIMSAL, etkileşimsel değil.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Tab 4'teki "yüksek-izolasyonda fark yok" etkileşim ns olduğu için mahalle-nedenselliği kurmaz; ekolojik-mahalle atfı yapılamaz. Süre-monotonluğu tam değil (Hispanik <5 vs 5–9 tersliği) — "her yıl +X" okunamaz.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** kesitsel; süre-kohort karışımı (yazarın kendisi modelliyor); gönüllü-seçilimi.
- **Ters nedensellik (K7):** uygulanabilir değil; ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** NYC 2000–02 gönüllü-taraması; Porto Riko-sınıflaması NYC'ye özgü; güncel kohortlara taşınamaz.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Akültürasyon kilo-alımla ilişkili; mahalle özellikleri yalnızca Hispanikte BMI ile ilişkili"; ileri iddia: bugün "göç-sonrası akültürasyon" diye okunan şey aslında köken-ülkelerdeki KÜRESEL norm değişiminin yansıması olabilir (Univision-örneği, Çin-obezite-artışı).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** süre/nativity ilişkisi veriyle uyumlu; "küresel-norm" iddiası veri-dışı yorumdur (test edilmedi); mahalle-tamponu etkileşim-ns olduğu için iddia düzeyinde kalır.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** gönüllü-örneklem (sağlık-merkezi + kan-bağışı kayıtları — seçim yanlılığı; temsiliyet yazar-beyanı); kesitsel süre = kohort-karışımı; Porto Riko-doğumluların yabancı sayılması (sınıflama-kararı); süre-bantları geniş (25+ açık-uçlu); Tab 3'te GA yok.
- **İstatistik sorunlar:** Tab 4 etkileşimi ns (p=,27) ama metin tampon-dili kullanıyor; Tab 3 bant-karşılaştırmalarında çoklu-test düzeltmesi yok; siyah-Afrikalı-Amerikalı tabakası yabancı-azlığından analiz-dışı.
- **Finansman / çıkar çatışması (K11):** Columbia IRB onayı; fon-beyanı makalede yok (veriyi geçersiz kılmaz).
- **Tekrarlanabilirlik (K10):** veri-kümesi kamusal değil (AMDeC taraması); örüntü (süre-yakınsaması + Hispanik-gücü) Goel 2004/Lauderdale ile yön-tutarlı (her ikisi de öz-bildirimli — bu kayıt ölçümlü üstünlük taşır).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum işler) T277-S00.10 süre-yakınsaması (GA'lı en güçlü bant-kanıtı) + etnik-tabaka koşulluluğu
- **Bu çalışmanın zayıflattığı iddia(lar):** "süre-etkisi tüm kökenlerde aynıdır" (Asyalı-trend ns, Hispanik-güçlü) + "mahalle-yabancı-yoğunluğu tampondur" (yabancı-oranı hiçbir tabakada anlamlı değil; yalnızca dil-izolasyonu, yalnızca Hispanik)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Goel 2004 (süre ≥15y-yakınsaması, JAMA; PMID 15598917 — NHIS öz-bildirimi → D3z); Ro & Bostean 2015 (süre × BMI yolları, Latino/Asyalı; PMID 26387078); Toselli 2019 (kalış-süresi × obezite, Kuzey-Afrikalı kadınlar İtalya; PMID 30928330 — ölçüm-durumu teyitsiz, aday)
- **Açtığı veri açığı:** KUŞAK (G1/G2) YOK + VARIŞ-YAŞI YOK — Creighton (kuşak × süre) ile birleşince eksen-kapsama tamamlanır ama üçlü kesişim (kuşak × varış-yaşı × süre) + varış-yaşı hâlâ boş; Roshania 2008 varış-yaşı taslağı (öz-bildirim, tam-metinsiz) doldurmuyor.
