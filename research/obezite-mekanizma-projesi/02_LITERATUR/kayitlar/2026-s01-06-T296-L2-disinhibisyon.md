# S01.6 · Tur T296 (VA-194) · L2 DALGASI — trait-disinhibisyon → plato-öncülü / tekrar-kilo kanıtı

> **Sorgu (Europe PMC REST, TEK arama-dizesi, tarih damgası 2026-11-04):**
> `TITLE_ABS:(disinhibition) AND TITLE_ABS:(weight OR plateau OR regain)`
> **Çağrı:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<yukarıdaki>+AND+FIRST_PDATE:[2000-01-01+TO+2026-12-31]&format=json&pageSize=100&resultType=core`
> **Tarama sonucu:** hitCount **546** (resultType=core; pageSize=100 ilk dilim çekildi, relevance-varsayılan sıralama; 101–546. dilimler bu turda taranmadı).
> **Plato-alt-sorgusu:** `TITLE_ABS:(disinhibition) AND TITLE_ABS:(plateau)` hitCount **5** verir; beşi de nörobilim "plateau potentials / dendritik plato" kaydıdır (örn PMID 33619110) — **kilo-platosu kesişimi YOK.** Yani bu dizeyle yakalanmış hiçbir çalışma "plato-öncesi disinhibisyon yükseldi" fenotipini ölçmemiştir.
> **Yöntem notu:** TITLE_ABS başlık + özeti birlikte tarar; bu yüzden başlığında "disinhibition" geçmeyen ama özetinde geçen kayıtlar da (örn Smith 2021, Aukan 2024) ızgaraya takılır — aşağıda her adayda başlık/özet konumu belirtildi.
> **Filtre:** `FIRST_PDATE:[2000-01-01 TO 2026-12-31]` (2000–2026).
> **Odak:** trait-disinhibisyonun plato-öncülü / tekrar-kilo kanıtları; her adayda tasarım notu (prospektif mi kesitsel mi); aleyhte-bulgular `## ALEYHTE-BULGULAR` başlığında ayrı toplandı.
> **Kural uyumu:** Sayılar yalnızca Fig/Tablo/Results-metninden alındı; abstract'tan kayıt üretilmedi (abstract-düzeyi kayıtlar TASLAK işaretli, iddia üretmez). Tam-metnine ulaşılamayan adaylar Fig-borcuna yazıldı, sayı UYDURULMADI.
> **Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu; aşağıdaki her KAYIT aynen o formata uyar ("VERİ sayılarla dolmadan kayıt tamamlanmaz" ilkesi uygulandı).
> **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.6-T296-L2, VA-194)

---

# KAYIT 1 — İçsel-disinhibisyon 5-yıllık tekrar-kiloyu öngörür (Lillis vd. 2016, NWCR) [ÇEKİRDEK KANIT]

## KÜNYE
- **Başlık:** Internal disinhibition predicts 5-year weight regain in the National Weight Control Registry (NWCR)
- **Yazarlar / yıl / dergi:** Lillis J, Thomas JG, Niemeier H, Wing RR / 2016 / Obes Sci Pract (Obesity Science & Practice)
- **DOI / PMID:** 10.1002/osp4.22 / PMID: 27812382 (PMCID: PMC5066638)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Results + Table 1 + § katsayıları okundu; Fig 1 etkileşim-figürü metinden doğrulandı, hücre-değerleri figürden okunmadı)
- **Supplement okundu mu:** hayır (yok)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.6-T296-L2, VA-194)
- **Arama kapsamı (VA-194):** TEK-dize ızgarasında ilk-100 dilimde yakalandı (hit #078); "disinhibition" başlıkta + "weight regain" başlıkta. Tam-metin Fig/Tab doğrulaması YAPILDI.

## SINIFLANDIRMA
- **D kodu:** D3z — **TAVAN.** Gerekçe: maruziyet (ID/ED) öz-bildirim anketi (Eating Inventory); kilo-sonlanımı öz-bildirim tartı (geçerliği NWCR'de gösterilmiş ama objektif ölçüm değil). Tek başına mekanizma kurmaz.
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = yok (özellik skoru, doz kavramı uygulanamaz) ; insanda ölçülen aralık = uygulanamaz ; oran = hesaplanamaz
- **İlgili katman(lar):** L2 (kilo-koruma / tekrar-kilo seyri)
- **İlgili hipotez kartı/kartları:** VA-194
- **Rakip model bağlantısı:** M-EBM (davranışsal yeme-kontrolü ekseni; enerji-biyobelirteci yok)

## TASARIM
- **Tasarım notu:** PROSPEKTİF kohort (kayıt-kohortu izlemi) + 1-yıl gecikmeli (lagged) prospektif öngörücü analizi. Nedensellik kurmaz ama zaman-sırası taşır.
- **Model sistemi:** insan; NWCR üyeleri (≥13.6 kg kayıp, ≥1 yıl korumuş), cerrahisiz kilo-kaybedenler; %75 kadın, %95 Kafkas, yaş 47.0 ± 12.2, giriş BKİ 25.07 ± 4.5
- **n:** toplam 5320 (5-yıl analizine giren); "baseline predictors" n=5320 ; "prospective predictors" n=4853 (%91.2) ; 5-yıl tamamlayan 2574 (%48.4)
- **Süre:** 5 yıl yıllık izlem (EI: başlangıç, 1/3/5. yıl; kilo: yıllık)
- **Maruziyet / müdahale:** yok (gözlemsel); maruziyet-vektörü = ID skoru (8 madde, içsel ipuçlarına yeme) + ED skoru (6 madde, dışsal ipuçlarına yeme)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kohort-içi sürekli karşılaştırma; kovaryatlar: yaş, cinsiyet, etnisite, kayıt-sırası kilo-kaybı, kayıt-öncesi koruma-süresi
- **Randomizasyon:** yok (kayıt-kohortu) · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __ (belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** 1–5. yıllarda korunan-kilo-yüzdesi (% weight loss maintained; lifetime-maksimuma göre)
- **Ölçüm yöntemi:** öz-bildirim tartı + boy (NWCR geçerlik çalışmasına atıf) ; Eating Inventory 51-madde (ID/ED alt-skorları, Niemeier 2007 faktör yapısı)
- **Kayıt (registry) no ve protokol uyumu:** NWCR kayıt-kohortu; ön-kayıt yok (K9 — sonlanım kayması değerlendirilemedi)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil → §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Korunan-kilo % (başlangıç, n=5320) | — | 30.2 ± 9.2 (% ; kg karşılığı 32.7 ± 16.8) | — | — | — | Tablo 1 |
| Korunan-kilo % (5. yıl, n=2577) | — | 23.6 ± 11.5 | −6.6 puan (başlangıca göre) | — | — | Tablo 1 |
| Yıllık geri-alım hızı (tahmin) | — | ~1.6 kg/yıl | — | — | p<0.001 | Results-metni |
| ID skoru (başlangıç → 5. yıl) | 2.7 ± 2.2 | 3.1 ± 2.4 (1.yıl 2.8±2.4; 3.yıl 2.9±2.5) | +0.4 puan | — | p<0.001 (artış) | Tablo 1 |
| ED skoru (başlangıç → 5. yıl) | 2.4 ± 1.7 | 2.6 ± 1.7 | +0.2 puan | — | p<0.001 (artış) | Tablo 1 |
| Başlangıç-ID → 5-yıl korunan-% düzeyi | — | katsayı −0.36 (SE 0.05) | — | — | t=7.132, p<0.001 | Baseline-analiz |
| Başlangıç-ID → 5-yıl kötüleşme EĞİMİ | — | katsayı −0.10 (SE 0.02) | — | — | t=4.781, p<0.001 | Baseline-analiz |
| Başlangıç-ED → 5-yıl kötüleşme EĞİMİ | — | katsayı +0.02 (SE 0.03) | — | — | t=0.676, p=0.499 (null) | Baseline-analiz |
| ID×ED etkileşimi (baseline) | — | katsayı −0.02 (SE 0.01) | — | — | t=1.882, p=0.060 (null) | Baseline-analiz |
| Lagged-ID (0/1/3.yıl) → sonraki-yıl kilo-değişimi | — | katsayı −0.27 (SE 0.06) | — | — | t=2.963, p=0.003 | Prospektif-analiz |
| Lagged-ED → sonraki-yıl kilo-değişimi | — | katsayı −0.03 (SE 0.05) | — | — | t=0.741, p=0.459 (null) | Prospektif-analiz |
| Lagged ID×ED etkileşimi | — | katsayı −0.05 (SE 0.01) | — | — | t=3.842, p<0.001 | Prospektif-analiz + Fig 1 |
| İzlem tamamlanma | yıl-1 %84; yıl-2 %77; yıl-3 %68; yıl-4 %50; yıl-5 %48 (5 değerlendirmelerin %65'i) | — | — | — | — | Results-metni |

- **Dağılım ölçüsü:** SD (Tablo 1); model katsayıları SE + t + p (Results-metni)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) giriş kilo-kaybı %30.2 ± 9.2 (32.7 ± 16.8 kg); giriş-öncesi koruma-süresi 5.2 ± 6.9 yıl
- **Doz–yanıt (K4):** doz basamağı yok (sürekli skor; K4 karşılanmadı)
- **Zaman seyri:** ID/ED yalnızca 0/1/3/5. yıllarda; kilo yıllık; lagged-analiz 1-yıl gecikmeli
- **Etki büyüklüğü (standardize):** raporlanmadı (ham katsayılar yukarıda; örn ID'de 1-puan ≈ ek geri-alım yönü)
- **Dropout / kayıp veri:** 5-yıl değerlendirmesi %48.4 tamamladı; MLE karma-model (en-az-1-izlemi olan dahil) — ITT/per-protocol belirtilmemiş; tamamlayanlar daha yaşlı/daha düşük-BKİ'li (seçim-yanlılığı notu)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 (ID×ED etkileşim-figürü) hücre-değerleri okunmadı — Fig-borcu DEĞİL (etkileşim katsayısı metinde var), ama figür-hücreleri Stage-3'e borç

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Başlangıç-ID'si yüksek olanlar 5 yılda daha hızlı geri-alıyor (eğim-katsayısı anlamlı); 1-yıl gecikmeli analizde ID-artışı sonraki-yıl kilo-artışını öngörüyor; ED tek-başına öngörmüyor ama yüksek-ID varlığında geri-alımı büyütüyor (etkileşim yalnızca lagged-analizde anlamlı).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "ID geri-alımın NEDENİDİR" göstermez — kohort-içi öngörü, deneysel manipülasyon yok; plato-öncülü göstermez (plato fenotipi ölçülmedi, alım-kaydı yok); ED'nin etkisizliği mutlak değil (etkileşimde rol var).
- **Nedensellik etiketi (K6):** KORELE (prospektif-lag ile güçlendirilmiş, manipülasyon yok) · **Gerekçe:** zaman-sırası var (lagged), ama karıştırıcı-kontrol gözlemsel; ters-nedensellik (kilo-artışı → moral-bozulma → ID-artışı) dışlanamadı
- **Ters nedensellik kontrolü (K7):** kısmen uygulanabilir — lagged-tasarım zaman-sırası kurar ama ID ve kilo aynı-yıl da birlikte hareket edebilir; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** örneklem aşırı-seçilmiş (NWCR: başarılı-koruyucular, %95 Kafkas, eğitimli, %75 kadın) — genel popülasyona genelleme tavanlı

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "ID skoru tekrar-kilo riski için kullanışlı tarama-ölçütü olabilir; kabul/mindfulness-temelli güçlendirici müdahaleler hedeflenebilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** tarama-ölçütü önerisi veriyle uyumlu (kısa, öngörücü), ama "müdahale hedefi" çıkarımı deneysel-kanıt içermez (bu çalışmada müdahale yok)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** öz-bildirim kilo + öz-bildirim maruziyet (D3z tavanı); %51.6 beş-yıl-kaybı; seçim-yanlılığı (tamamlayanlar farklı); alım/harcama-kaydı yok (plato-mekaniğine bağlanamaz)
- **İstatistik sorunları:** çoklu-model (baseline + lagged + etkileşim) düzeltmesiz α=0.05; standart-etki-büyüklüğü raporlanmamış
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** çıkar çatışması bildirilmedi
- **Tekrarlanabilirlik (K10):** Niemeier 2007'nin 1-yıllık NWCR bulgusunun 5-yıllık uzantısı (kısmi bağımsız-tekrar sayılmaz — aynı kayıt-kohortu)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satırı Stage-3'te — bu dosya iddia YAZMAZ)
- **Bu çalışmanın zayıflattığı iddia(lar):** "ED tek-başına tekrar-kiloyu öngörür" (eğim-null)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Niemeier 2007 (PMID 17925475, KAYIT 6-taslak); Butryn 2009 (ID-azalması → koruma); Forman/ACT-IPD meta-analizleri (PMID 40211060, 40451242 — VA ızgarasında hit #022/#029)
- **Açtığı veri açığı:** alım-sabit plato-fenotipli ID-seyri (plato-öncesi ID-yükselişi ölçülmedi) → `veri-aciklari.md` satırı Stage-3'e borç

---

# KAYIT 2 — Diyet-sonrası disinhibisyon 1-yıllık geri-alımı öngörür (Bajerska vd. 2020, postmenopozal kadınlar) [ÇEKİRDEK KANIT]

## KÜNYE
- **Başlık:** Determinants favoring weight regain after weight-loss therapy among postmenopausal women
- **Yazarlar / yıl / dergi:** Bajerska J, Chmurzynska A, Muzsik-Kazimierska A, Mądry E, Pięta B, Sobkowski M, Walkowiak J / 2020 / Sci Rep
- **DOI / PMID:** 10.1038/s41598-020-74302-7 / PMID: 33077809 (PMCID: PMC7572409)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Table 1 + Table 2 + Fig 3-metni + Results okundu)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.6-T296-L2, VA-194)
- **Arama kapsamı (VA-194):** TEK-dize ızgarasında ilk-100 dilimde yakalandı (hit #070); "disinhibition" özet + tam-metinde, "weight regain" başlıkta. Tam-metin Fig/Tab doğrulaması YAPILDI.

## SINIFLANDIRMA
- **D kodu:** D3z — **TAVAN.** Gerekçe: maruziyet (TFEQ disinhibisyon) öz-bildirim; kilo DXA/tartı ile objektif ölçülmüş olsa da iddia-ekseni anket-maruziyetine dayanır
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = yok (özellik skoru) ; insanda ölçülen aralık = uygulanamaz ; oran = hesaplanamaz
- **İlgili katman(lar):** L2 (kilo-koruma / tekrar-kilo seyri)
- **İlgili hipotez kartı/kartları:** VA-194
- **Rakip model bağlantısı:** M-EBM

## TASARIM
- **Tasarım notu:** PROSPEKTİF izlem (16-haftalık diyet RKÇ'sinin 52-haftalık müdahalesiz takibi; DRKS00012958). Randomizasyon diyet-koluna idi, disinhibisyon-analizi gözlemsel.
- **Model sistemi:** insan; postmenopozal, santral-obez Kafkas kadınlar; BKİ 33.7 ± 0.4 kg/m²; yaş 60.5 ± 0.5
- **n:** toplam 64 (izleme yanıt verenler; diyet-tamamlayan 130'dan alt-örnek) ; grup başına koruyan 31 / geri-alan 33 ; **biyolojik replikat** 64 / teknik replikat yok
- **Süre:** 16 hafta diyet (MED vs CED) + 52 hafta müdahalesiz izlem (toplam 68 hafta)
- **Maruziyet / müdahale:** hipokalorik Akdeniz vs Orta-Avrupa diyeti (16 hf); izlemde yalnızca genel koruma-önerisi
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** koruyanlar-vs-geri-alanlar (post-hoc gruplama); GLM'de PA + diyet-tipi düzeltmesi
- **Randomizasyon:** var (diyet-kolu) / disinhibisyon-analizi gözlemsel · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __ (belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** 1-yıllık izlemde kilo-değişimi (geri-alım miktarı); başarılı/başarısız-koruma ikiliği
- **Ölçüm yöntemi:** tartı (Bod Pod terazisi) + DXA (yağ) + indirekt kalorimetri (RMR) + TFEQ-51 + 3-günlük besin-tüketimi + IPAQ-SF
- **Kayıt (registry) no ve protokol uyumu:** DRKS00012958; izlem-analizi ön-kayıtsız görünüyor (K9)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil → §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| İzlemde geri-alım (kg) — koruyan (n=31) vs geri-alan (n=33) | 1.5 ± 0.5 | 4.9 ± 0.5 | +3.4 kg | — | p<0.001 | Tablo 1 |
| Diyet-sırası kayıp (kg) — koruyan vs geri-alan | −10.7 ± 0.6 | −6.5 ± 0.5 | +4.2 kg (daha az kayıp) | — | p<0.001 | Tablo 1 |
| Eğitim (yıl) — koruyan vs geri-alan | 15.0 ± 0.5 | 13.0 ± 1.0 | −2.0 yıl | — | p=0.032 | Tablo 1 |
| Diyet-bağlılığı skoru (düşük=iyi?) — koruyan vs geri-alan | 1.89 ± 0.08 | 2.19 ± 0.09 | +0.30 (daha kötü) | — | p=0.017 | Tablo 1 |
| Disinhibisyon seyri (grup×zaman) | koruyanlarda düşük seyir | geri-alanlarda yüksek seyir (diyet-sonrası p=0.002; 1-yıl p<0.001) | — | — | p<0.001 | Results + Fig 3 |
| Lojistik: başlangıç-kilo-kaybı (kg) | — | β=0.609, SE=0.164 | OR=1.839 (%95 CI 1.335–2.157) | — | Wald 13.881, p<0.001 | Tablo 2 |
| Lojistik: diyet-sonrası disinhibe-yeme | — | β=0.439, SE=0.168 | OR=1.551 (%95 CI 1.335–2.535) | — | Wald 6.811, p=0.009 | Tablo 2 |
| Lojistik: diyet-öncesi kahvaltı-atlama | — | β=1.848, SE=0.854 | OR=6.345 (%95 CI 1.919–33.809) | — | Wald 4.685, p=0.030 | Tablo 2 |
| RMR-değişimi diyet-sonrası (kcal/gün) | −131.6 ± 9.7 | −123.5 ± 12.0 | +8.1 | — | p=0.599 (null) | Tablo 1 |
| Tatlı/bisküvi/kek alımı seyri | düşük seyir | yüksek seyir | — | — | p=0.021 | Tablo 1 |

- **Dağılım ölçüsü:** belirtilmemiş (ort ± değerler SE-benzeri; SEM/SD ayrımı metinde yok — SEM varsayılamaz, aynen aktarıldı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) diyet-öncesi kilo 83.9 ± 2.0 vs 83.8 ± 2.1 kg (eşit); RMR 1489.5 ± 24.0 vs 1550.6 ± 27.7 kcal/gün (p=0.102)
- **Doz–yanıt (K4):** doz basamağı yok
- **Zaman seyri:** disinhibisyon diyet-öncesi/sonrası/1-yıl; grup-ayrışması diyet-sonrasında beliriyor (öncesinde fark raporlanmadı)
- **Etki büyüklüğü (standardize):** raporlanmadı
- **Dropout / kayıp veri:** 130 tamamlayandan 64 izlem-yanıtı (%49); yanıt-verenler ~1.9 kg daha fazla kaybetmişti (seçim-yanlılığı); ITT yok
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 3 (restraint/disinhibisyon/hunger seyir-figürü) hücre-değerleri okunmadı — grup×zaman p'leri metinde var, figür-hücreleri Stage-3'e borç

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Diyet-sonrası yüksek-disinhibisyon, 1-yıllık geri-alımın bağımsız öngörücüsü (OR 1.551); daha-az başlangıç-kaybı daha güçlü öngörücü (OR 1.839); RMR-değişimi grupları ayırmıyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** disinhibisyonun geri-alıma NEDEN olduğunu göstermez (n=64, post-hoc gruplama, geriye-dönük lojistik); kahvaltı-atlama OR'si (6.345) geniş-CI'lı ve kırılgan — tek-başına öneri üretmez.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** küçük-n post-hoc grup + gözlemsel lojistik; ters-nedensellik (az-kayıp → moral-bozulma → disinhibisyon) dışlanmadı
- **Ters nedensellik kontrolü (K7):** uygulanabilir ama yapılmamış; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** yalnızca postmenopozal kadın, tek-merkez (Poznań), n=64 — genelleme tavanı düşük

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Erken-tanı + 1-yıl düzenli izlem + psikolojik/diyet desteği (uyaran-kontrolü, mindful-eating) geri-alımı önleyebilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** risk-belirteci önerisi veriyle uyumlu; müdahale-önerisi bu çalışmada test edilmedi

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** n=64 post-hoc ikili-grup; %51 izlem-kaybı + yanıt-yanlılığı; dağılım-ölçüsü (SD/SE) belirtilmemiş; TFEQ disinhibisyon ID/ED'ye ayrılmamış (toplam-skor)
- **İstatistik sorunları:** geriye-dönük stepwise lojistik (backward elimination) — aşırı-uyum riski; küçük-n'de 3-değişkenli model; çoklu-karşılaştırma düzeltmesi (GLM post-hoc Bonferroni hariç) yok
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Polonya NCN + bölgesel-mükemmeliyet fonu; çıkar çatışması bildirilmedi
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok (bu dosyada)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (Stage-3)
- **Bu çalışmanın zayıflattığı iddia(lar):** "RMR-düşüşü 1-yıllık geri-alımı ayırır" (p=0.599 null); "PA-örüntüsü ayırır" (p=0.720–0.877 null)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Franz 2007 meta-analizi (karşı-argüman); Vogels 2005 (uzun-süre-koruma öngörücüleri)
- **Açtığı veri açığı:** ID/ED-ayrımlı tekrar (toplam-TFEQ kullanıldı)

---

# KAYIT 3 — 9-yıllık izlemde disinhibisyon-değişimi kilo-seyrini AÇIKLAMAZ (Salmela vd. 2023, Finlandiya DPS Kuopio alt-çalışması) [ÇEKİRDEK — ALEYHTE]

## KÜNYE
- **Başlık:** Eating behavior dimensions and 9-year weight loss maintenance: a sub-study of the Finnish Diabetes prevention study
- **Yazarlar / yıl / dergi:** Salmela J, Konttinen H, Lappalainen R, Muotka J, Antikainen A, Lindström J, Tuomilehto J, Uusitupa M, Karhunen L / 2023 / Int J Obes
- **DOI / PMID:** 10.1038/s41366-023-01300-w / PMID: 37149709 (PMCID: PMC10299913)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Table 1/2/3 + Fig 2/3-metni + Suppl Fig atıfları okundu; Suppl Fig 1/2 açılmadı)
- **Supplement okundu mu:** hayır (Suppl Tab 1/2, Suppl Fig 1 bireysel-dağılım + Fig 2 saçılım — AÇILMADI, Fig-borcu)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Kilo (S01.6-T296-L2, VA-194)
- **Arama kapsamı (VA-194):** TEK-dize ızgarasında ilk-100 dilimde yakalandı (hit #092); "disinhibition" özette + tam-metinde, "weight loss maintenance" başlıkta. Tam-metin Fig/Tab doğrulaması YAPILDI (supplement hariç).

## SINIFLANDIRMA
- **D kodu:** D3z — **TAVAN** (iddia-ekseni için). Gerekçe: maruziyet (TFEQ) öz-bildirim; çalışma RKÇ-alt-çalışması olsa da disinhibisyon→kilo iddiası gözlemsel-aracılık analizine dayanır
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = yok (özellik skoru) ; insanda ölçülen aralık = uygulanamaz ; oran = hesaplanamaz
- **İlgili katman(lar):** L2
- **İlgili hipotez kartı/kartları:** VA-194 (aleyhte-kolu)
- **Rakip model bağlantısı:** M-EBM

## TASARIM
- **Tasarım notu:** PROSPEKTİF — RKÇ alt-çalışması (yoğun-yaşam-tarzı müdahalesi n=51 vs kontrol n=47), 9-yıllık yıllık-ölçüm + aracılık (mediation) modellemesi. Disinhibisyon-açısından aleyhte-sonuç taşır.
- **Model sistemi:** insan; IGT'li, fazla-kilolu orta-yaşlılar (Kuopio); yaş 53.6 ± 7.4; BKİ 31.3 ± 4.6; 38 erkek / 60 kadın
- **n:** toplam 98 (51 müdahale / 47 kontrol) ; 9-yılda beslenme-davranışı verisi 39 (%76) / 32 (%70) ; kilo verisi 39 / 34 ; **biyolojik replikat** 98 / teknik replikat yok
- **Süre:** 1-yıl aktif-müdahale + 8-yıl izlem (yıllık hemşire-ziyareti, detaylı danışmanlık yok)
- **Maruziyet / müdahale:** yoğun-bireyselleştirilmiş yaşam-tarzı danışmanlığı (diyet+PA hedefleri) vs genel-sağlıklı-yaşam bilgisi
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kontrol grubu (genel öneri); aracılık-modelinde yaş/cinsiyet/bazal kovaryatları
- **Randomizasyon:** var (merkez/cinsiyet/2-saat-glukoz tabakalı) · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __ (belirtilmemiş; davranışsal-müdahale körlenemez)
- **Birincil sonlanım (önceden belirlenmiş):** 9-yıllık kilo-değişimi + TFEQ-alt-ölçek değişimleri (alt-çalışma; ana-DPS sonlanımı T2DM)
- **Ölçüm yöntemi:** tartı (100 g hassasiyet, hafif-giysi) + TFEQ-51 Fince (restraint-21/flexible-7/rigid-7/disinhibisyon-16/açlık-14; α: disinhibisyon 0.75)
- **Kayıt (registry) no ve protokol uyumu:** NCT00518167 (DPS); alt-çalışma ön-kaydı belirtilmemiş (K9)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil → §3.3/§3.4 uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Kilo 1-yıl Δ (kg) | −1.2 | −5.2 | −4.0 | — | p<0.001 | Results + Tablo 2 |
| Kilo 9-yıl Δ (kg) | +0.1 (kilo: 87.8±17.96) | −3.0 (kilo: 83.2±15.88) | −3.1 | — | p=0.046 (etkileşim p=0.046) | Results + Tablo 2 |
| ≥%5 kayıp (9-yıl, %) | 23.5 | 43.6 | +20.1 puan | — | p=0.07 | Results-metni |
| Disinhibisyon bazal | 6.17 ± 3.42 (n=46) | 5.55 ± 2.60 (n=51) | — | — | p=0.543 | Tablo 1 |
| Disinhibisyon 1-yıl | 5.31 ± 3.27 | 4.71 ± 2.87 | — | — | grup×zaman p=0.949 | Tablo 2 |
| Disinhibisyon 9-yıl | 4.47 ± 3.65 | 3.64 ± 2.32 | — | — | Wald (9-yıl) p=0.482 (null) | Tablo 2 |
| Toplam-restraint 1-yıl Δ | +1.7 | +4.6 | +2.9 | — | p<0.001 | Results-metni |
| Açlık 9-yıl seyri | 3.38 ± 2.67 | 2.90 ± 2.54 | — | — | Wald p=0.051 (sınırda) | Tablo 2 |
| Aracılık: restraint-toplam dolaylı-etki (a×b) | — | 1.406 kg | — | — | %95 CI 0.380–3.194 | Tablo 3 |
| Aracılık: rigid dolaylı-etki | — | 1.025 kg | — | — | %95 CI 0.317–2.298 | Tablo 3 |
| Aracılık: flexible dolaylı-etki | — | 0.590 kg | — | — | %95 CI 0.002–2.064 (sınırda) | Tablo 3 |
| 1-yıl restraint-Δ ↔ 9-yıl kilo-Δ korelasyonu | toplam r=−0.34 p=0.004; rigid r=−0.32 p=0.007; flexible r=−0.23 p=0.058 | — | — | — | — | Results-metni |

- **Dağılım ölçüsü:** SD (Tablo 1/2); aracılık CI bootstrap (Tablo 3)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) kilo 86.2±15.4 vs 87.7±15.4 kg; disinhibisyon 5.55 vs 6.17 (aralık 1–15)
- **Doz–yanıt (K4):** doz basamağı yok
- **Zaman seyri:** yıllık-ölçüm; restraint-ayrışması 1-yılda belirip 9-yıla taşınıyor; disinhibisyon İKİ grupta da paralel düşüyor
- **Etki büyüklüğü (standardize):** restraint-toplam gruplar-arası d=0.64 (1-yıl), d=0.61 (9-yıl); disinhibisyon d=0.04/0.06 (null)
- **Dropout / kayıp veri:** 9-yılda ~%24–30 kayıp; FIML (kayıp-rastgele varsayımı) — duyarlılık-analizi belirtilmemiş
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Suppl Fig 1 (bireysel-%-değişim) + Suppl Fig 2 (restraint-Δ ↔ kilo-Δ saçılımı) AÇILMADI — Fig-borcu (dağılım-hükmü kurulamaz)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 9-yıllık kilo-korumayı taşıyan davranış-ekseni RESTRAINT-artışıdır (aracılık-anlamlı, 3 alt-ölçekte de); disinhibisyon İKİ grupta da benzer düşer ve grup-farkı/a
...[truncated 15820 chars]