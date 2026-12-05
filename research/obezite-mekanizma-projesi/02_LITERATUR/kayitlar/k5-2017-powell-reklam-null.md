# ÇALIŞMA KAYDI — Powell 2017, TV reklam-maruziyeti ve BMI longitudinal null (ECLS-K + NHANES)

> Arama künyesi (tek dize, aynen): TITLE_ABS:(advertising OR marketing) AND TITLE_ABS:(obesity OR weight) AND TITLE_ABS:(null OR longitudinal OR "no effect" OR compensation) · Endpoint: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<yukarıdaki>&format=json&pageSize=100&resultType=core · Tarih damgası: 2026-11-04 · hitCount: 504 (2026-11-04 çekildi)
> Akut-lab değildir: serbest-yaşam TV-maruziyeti (Nielsen TRP) + longitudinal kohort; akut-etiket gerekmez.

---

## KÜNYE
- **Başlık:** Food and beverage television advertising exposure and youth consumption, body mass index and adiposity outcomes.
- **Yazarlar / yıl / dergi:** Powell LM, Wada R, Khan T, Emery SL / 2017 / Can J Econ 50(2):345–364
- **DOI / PMID:** 10.1111/caje.12261 / PMID 28947838 · PMCID PMC5609717 (Europe PMC 2026-11-04 doğrulandı; SRC:MED, EXT_ID:28947838)
- **Tam metne erişildi mi:** evet (PMC yazar-sürümü tam-metin; Tablo 1A/1B/2/3/4/5/6 okundu)
- **Supplement okundu mu:** hayır (Europe PMC hasSuppl:N; ayrı supplement yok)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5-aleyhte ajanı

## SINIFLANDIRMA
- **D kodu:** D3 (gözlemsel longitudinal kohort + DMA reklam-maruziyeti; ECLS-K panel 2004/2007 + NHANES 2003–2004 kesitsel adipozite kolu)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = gerçek TV reklam ortamı (haftada fast-food ~25.0, SSB ~9.3, mısır-gevreği ~12.0 reklam; Tab 1A) ; insanda ölçülen aralık = kendisi ; oran = 1.0 kat
- **İlgili katman(lar):** L1 (tüketim sıklığı + BMI-persentili + DXA-vücut/trunk-yağ-%si)
- **İlgili hipotez kartı/kartları:** H01-adjacent (maruziyet → tüketim → ağırlık zinciri)
- **Rakip model bağlantısı:** M-OBS (maruziyet-atfı; fast-food/SSB → BMI basamağını test eder)

## TASARIM
- **Model sistemi:** insan gençler; ECLS-K Kindergarten Kohortu 5. sınıf (2004) → 8. sınıf (2007) + NHANES 8–11 yaş (2003–2004) DXA alt-örneklemi
- **n:** toplam ECLS-K 8340 gözlem (2004'te 4320 + 2007'de 4020; aynı bireyler panel); NHANES DXA 414 çocuk (666 DXA'dan 414 eşleşmiş) ; **biyolojik replikat** 8340/414 / teknik replikat yok
- **Süre:** ECLS-K 3 yıl arayla iki dalga (2004→2007); reklam-maruziyeti görüşme-ayı dahil önceki 3-aylık (ECLS-K) / 2-aylık (NHANES) Nielsen TRP ortalaması
- **Maruziyet / müdahale:** DMA-düzeyi Nielsen TV reklam TRP'si (ulusal + yerel-spot, kablo-penetrasyon düzeltmeli; 88 DMA, ABD nüfusunun ~%80'i): fast-food, soft-drink/SSB/regular-soda, mısır-gevreği; zip/county + görüşme-ayıyla bireye bağlandı
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (gözlemsel); istatistiksel kontrol: bireysel TV-izleme-saati + hane-SES + ebeveyn-medemi + ay/mevsim + DMA-sabit-etkisi + birey-sabit/rastgele-etkisi (5 model)
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (a) haftalık fast-food / soft-drink tüketim sıklığı, (b) yaş-cinsiyete-özgü BMI-persentili, (c) DXA %vücut-yağı + %trunk-yağı (keşifsel)
- **Ölçüm yöntemi:** tüketim: 7-gün sıklık anketi (midpoint-lineer); BMI: ölçülmüş boy/kilo persentili; adipozite: DXA; maruziyet: Nielsen TRP (2–11 + 12–17 yaş hedef-kitle)
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel; K9 yok)

### Tasarım kontrol listesi
Hayvan/hücre değil — uygulanamaz. İnsan-gözlem notu: panel + DMA-sabit-etkisi gözlenmeyen-sabit heterojenliği temizler; zamana-bağlı karıştırıcı kalır.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (düşük-maruziyet / model) | Müdahale-etkisi (maruziyet katsayısı, SE) [elastisite] | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Fast-food reklamı → fast-food tüketimi (kesitsel) | — | +0.044 (0.020) [0.423] | — | %10 maruziyet-azalımı → %4.2 tüketim-azalımı (kesitsel ima) | p<0.05 | Tab 3 |
| Fast-food reklamı → fast-food tüketimi (RE) | — | +0.036 (0.023) [0.344] | ~0 | — | AD (NS) | Tab 3 |
| Fast-food reklamı → fast-food tüketimi (FE birey) | — | −0.000 (0.063) [−0.003] | 0 | — | AD | Tab 3 |
| Fast-food reklamı → fast-food tüketimi (DMA-FE) | — | −0.014 (0.041) [−0.137] | ~0 | — | AD | Tab 3 |
| Fast-food reklamı → fast-food tüketimi (RE+DMA-FE) | — | −0.013 (0.046) [−0.120] | ~0 | — | AD | Tab 3 |
| Soft-drink reklamı → soft-drink tüketimi (RE+DMA-FE) | — | +0.294 (0.094) [0.523] | +1 reklam/hf → +0.29 kez/hf | elastisite 0.4–0.5 (5 modelde anlamlı) | p<0.01 | Tab 2 |
| Fast-food reklamı → SSB tüketimi (DMA-FE) | — | +0.072 (0.049) [0.320] | — | — | AD (yalnızca FE'de marjinal) | Tab 2 metni |
| Mısır-gevreği reklamı → BMI-persentili (RE+DMA-FE) | — | +0.410 (0.164) [0.078] | +1 reklam/hf → +0.41 persentil-puanı | küçük | p<0.05 | Tab 4 |
| Fast-food reklamı → BMI-persentili (RE+DMA-FE) | — | −0.103 (0.100) [−0.039] | ~0 | — | AD (5 modelin 5'inde AD) | Tab 4 |
| SSB reklamı → BMI-persentili (RE+DMA-FE) | — | −0.059 (0.278) [−0.009] | ~0 | — | AD (5 modelin 5'inde AD) | Tab 4 |
| Fast-food reklamı → %trunk-yağ (NHANES, n=414, DMA-FE kesitsel) | — | +2.496 (1.178) | — | — | p<0.05 (kesitsel-keşifsel) | Tab 6 |
| Fast-food reklamı → %vücut-yağı (NHANES) | — | +1.709 (0.946) | — | — | marjinal (p<0.10) | Tab 6 |
| SSB reklamı → %vücut/trunk-yağ (NHANES) | — | +3.590 (1.909) / +4.041 (2.302) | — | — | marjinal (p<0.10) | Tab 6 |
| Mısır-gevreği reklamı → %vücut/trunk-yağ | — | +2.368 (0.571) / +3.114 (0.664) | — | — | p<0.01 (kesitsel) | Tab 6 |

- **Dağılım ölçüsü:** katsayı (SE); elastisite köşeli; SE'ler DMA-kümeli robust
- **Baz değer (baseline) ve mutlak ölçek:** Tab 1A: fast-food tüketim 2.7/hf (2004: 3.0 → 2007: 2.4), soft-drink 5.6/hf (6.1→5.1), BMI-persentili 65.7 (66.2→65.4); maruziyet/hf: fast-food 25.0 (20.7→28.6), soft-drink 9.7 (11.4→8.2), SSB 9.3, gevrek 12.0 (15.0→9.1)
- **Doz–yanıt (K4):** TRP-sürekli doz; fast-food→tüketim gradyanı kesitselde var, FE/DMA-FE'de sıfırlanır (doz-yanıt gözlenmeyene bağlı)
- **Zaman seyri:** 2004→2007 maruziyet fast-food'da artarken tüketim düştü (3.0→2.4); ters-yön ham-örüntü
- **Etki büyüklüğü (standardize):** BMI-persentilde fast-food/SSB ~0 (SE'ler katsayılardan büyük); gevrek-BMI elastisitesi 0.078 (küçük)
- **Dropout / kayıp veri:** ECLS-K kısıtlı-coğrafi + eksik-kovaryat dışlaması (8340 analitik); NHANES DXA 666→414 (%38 kayıp, küçük-örneklem uyarısı yazar beyanlı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig yok; Tab 1B kovaryatlar; non-SSB + full-service reklamlar BMI/yağda AD (metin-şerhi)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** En-güçlü longitudinal spesifikasyonda (birey-FE + DMA-FE, N=8340) fast-food reklamı fast-food tüketimini ÖNGÖRMÜYOR (katsayı −0.013, SE 0.046) ve fast-food/SSB reklamı BMI-persentilini ÖNGÖRMÜYOR (−0.103 / −0.059, ikisi de AD, 5 modelde tutarlı). Kesitsel fast-food→tüketim ilişkisi (+0.044, p<0.05) gözlenmeyen-sabitler kontrol edilince buharlaşır. Zincir tüketimde (içecek) canlıyken ağırlıkta ölüdür: soft-drink reklamı içeceği artırır (+0.294, p<0.01) ama SSB reklamı BMI'ya taşınmaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Reklam etkisizdir" göstermez — içecek-tüketim elastisitesi 0.4–0.5 sağlam; gevrek→BMI küçük-pozitif (+0.41 persentil/reklam) ve NHANES-DXA kesitsel yağ-sinyalleri (trunk +2.5, p<0.05) karşı-örnek olarak dosyada tutulur. Ağırlık-null'u fast-food/SSB + BMI-persentili + longitudinal için geçerlidir; DXA kolu n=414 kesitsel-keşifseldir, hüküm taşımaz.
- **Nedensellik etiketi (K6):** KATKILI-reddi (fast-food/SSB→BMI-persentili, bu doz/aralıkta) · **Gerekçe:** 5-spesifikasyonda tutarlı NS + FE/DMA-FE ile gözlenmeyen-sabit temizliği
- **Ters nedensellik kontrolü (K7):** kısmi — birey-FE zaman-değişmez seçilimi temizler; DMA-FE yerel-pazar seçilimini temizler; zamana-bağlı karıştırıcı (ebeveyn-kuralı, akran) açık
- **İnsana çeviri mesafesi:** doğrudan ABD gençleri (ECLS-K ulusal-temsili ağırlıklı); TRP maruziyet-vekilidir (izlendi-gerçeği değil); 2003–2007 TV-ortamı (dijital-öncesi — bugüne E-mesafesi)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "SSB reklamı tüketimi artırır (elastisite 0.4–0.5); fast-food→tüketim gözlenmeyenler kontrol edilince kaybolur; fast-food/SSB reklamı BMI-persentille ilişkili değil (yalnızca gevrek ilişkili); adipozite-ilişkileri keşifseldir; reklam-izleme + politika-tartışması sürmeli."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yazar politika-lehine çerçeveyi korur ("izleme sürmeli"); bu kayıt yalnızca NS-hükümleri devralır, çerçeve-öneriyi devralmaz

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** TV-izleme-süresi kontrolü kısmi (içerik-yerine-geçme tam ayrışmaz); TRP DMA-ortalaması (bireysel-izlenme değil); tüketim 7-gün sıklık (porsiyon/enerji yok); NHANES-DXA n=414 kesitsel + %38 eşleşme-kaybı
- **İstatistik sorunları:** çoklu maruziyet×sonlanım (şişme riski; BMI-null'u 5-model tutarlılığıyla güçlenir); DXA marjinal-p'ler (p<0.10) hüküm taşımaz
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NCI R01CA138456; yazar-beyanlı çıkar yok
- **Tekrarlanabilirlik (K10):** Andreyeva 2011 kesitsel fast-food→tüketim +1.1% (bu çalışmada FE'de söner — yöntem-farkı); Chou 2008 fast-food→BMI zayıf/sıfır (yöndeş); bağımsız longitudinal tekrar yok

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine yazılmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** H01-adjacent "fast-food/SSB reklamı → BMI/kilo" basamağı (longitudinal NS); "fast-food reklamı → fast-food tüketimi" (FE/DMA-FE NS)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Andreyeva-Kelly-Harris 2011 (kesitsel karşı-örnek, PMID 21673127); Chou-Rashad-Grossman 2008 (TV-spot BMI, PMID 18572402); Dhar-Baylis Quebec doğal-deneyi (politik-karşılaştırma)
- **Açtığı veri açığı:** bireysel-izlenme + porsiyonlu-enerji + DXA'lı longitudinal reklam→ağırlık kohortu yok
