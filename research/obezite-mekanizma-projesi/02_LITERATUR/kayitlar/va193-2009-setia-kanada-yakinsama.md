# ÇALIŞMA KAYDI — Setia 2009, Kanada NPHS 12-yıllık BMI yörüngeleri (beyaz yakınsar / beyaz-olmayan yakınsamaz)

> Arama: Europe PMC REST, `TITLE_ABS:(acculturation OR "length of stay") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(longitudinal OR cohort)`, `resultType=core`, damga 2026-11-04, dönen sonuç: **hitCount = 1685** (hastane "length of stay" gürültüsü elendi; bu makale göç-odaklı web tamamlayıcısıyla seçildi).
> Seçim: atama hedefinin BOYUNA ayağının en güçlüsü — aynı bireyde 7 dalga, 12 yıl, random-slope ile yakınsama testi + time-since-immigration ayarlı göçmen-alt-modeli (düzeltilmiş-ham kontrastı içerir).
> **Kural K1:** Sayılar Tablo 1–2–4, Fig 2 ve sonuç metnindendir; yazar cümlesi yalnızca "YAZAR İDDİASI"ndadır.

---

## KÜNYE
- **Başlık:** Convergence of body mass index of immigrants to the Canadian-born population: evidence from the National Population Health Survey (1994–2006)
- **Yazarlar / yıl / dergi:** Setia MS, Quesnel-Vallée A, Abrahamowicz M, Tousignant P, Lynch J / 2009 / Eur J Epidemiol 24(10):611–623
- **DOI / PMID:** DOI 10.1007/s10654-009-9373-4 / PMID 19642002 / PMCID PMC3833856 (Europe PMC ile doğrulandı, 2026-11-04; `isOpenAccess=Y`)
- **Tam metne erişildi mi:** evet (PMC yazar nüshası; Tablo 1, 2, 4 + Fig 2 + yöntem/sonuç/tartışma okundu)
- **Supplement okundu mu:** hayır (Europe PMC `hasSuppl=N`; "Appendix II / Appendix V (web based)" metinde atıflı ama erişilmedi — sayı alınmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-193

## SINIFLANDIRMA
- **D kodu:** D3z (tavan). **Gerekçe:** 7 dalgada da boy/kilo ÖZ-BİLDİRİMİDİR (yazar-itiraflı; erkeklerde fazla-bildirim/kadınlarda eksik-bildirim eğilimi tartışıldı) → ölçümlü kohort (D3) eşiği sağlanamadı; ama birey-içi 12-yıllık tekrar ölçümü pace-illüzyonu değildir.
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = 12-yıllık birey-içi zaman + göçmen-alt-modelde time-since-immigration (sürekli, yıl) ; insanda ölçülen aralık = aynı bireyde 7 tekrar + göçmen içi süre eğimi ; oran = 12-yıllık pencere (ham süre eğimi ayarlıda ~4 kat söner — düzeltilmiş-ham kontrastı)
- **İlgili katman(lar):** L1 (fenotip — BMI yörüngesi), L9 (göç/maruziyet)
- **İlgili hipotez kartı/kartları:** S00.10 (hız sorusu — yakınsama HIZI ayağı; Ullmann 2013'ün kesitsel-olmayan tamamlayıcısı)
- **Rakip model bağlantısı:** M-DEV (göç doğal deneyi: beyaz / beyaz-olmayan / Kanada-doğumlu üçlü karşılaştırma + zaman-etkileşimi)

## TASARIM
- **Model sistemi:** insan popülasyonu; Kanada NPHS boyuna paneli (Statistics Canada), 10 eyalet hanehalkı örneklemi; baseline'da 18–54 yaş; erkek/kadın ayrı modellendi
- **n:** toplam **2.504 erkek** (Kanada-doğumlu 2.225 / beyaz göçmen 174 / beyaz-olmayan göçmen 105) + **2.960 kadın** (2.652 / 201 / 107); göçmen alt-örneklemi **587** (beyaz 375, beyaz-olmayan 212: %31 G.Asya, %27 Çin, %21 Siyah) ; gözlem: erkek 15.860 (ort. 6.3/kişi), kadın 18.349 (ort. 6.2/kişi) ; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** 7 dalga, 1994/95 → 2006/07 (12 yıl, iki-yıllık aralıklar); takvim-zaman değişkeni (1994'ten yıl) + göçmen-alt-modelde time-since-immigration
- **Maruziyet / müdahale:** göçmen statüsü (Kanada-doğumlu referans; beyaz / beyaz-olmayan göçmen) × zaman etkileşimi; göçmen-alt-modelde time-since-immigration (sürekli); kovaryatlar: yaş, yaş², gelir, eğitim, medeni durum, yaşam koşulu, eyalet, dilsel azınlık, alkol, sigara, fiziksel aktivite
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ÇİFT referans: (i) tam kohort = Kanada-doğumlular; (ii) göçmen-alt-model = beyaz göçmenler; diyet ölçülmedi (aktivite/sigara/alkol ayarlandı)
- **Randomizasyon:** yok · **Körleme:** yok (gözlemsel)
- **Birincil sonlanım (önceden belirlenmiş):** 12-yıllık BMI değişimi (sürekli, kg/m²); ön-kayıt yok (K9 — sonlanım kayması değerlendirilemez; model sırası AIC ile raporlandı)
- **Ölçüm yöntemi:** her dalgada öz-bildirim boy/kilo → BMI; tartı/DXA yok
- **Kayıt (registry) no ve protokol uyumu:** (K9) registry yok; NPHS standart panel protokolü; ölüm rekabet eden risk olarak modellenmedi (ölenler dışlandı, %5 erkek / %3 kadın öldü)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi — uygulanamaz (insan)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — yok (diyet ölçülmedi)
- [ ] Sükroz/nişasta eşlenmiş — yok
- [ ] Termonötralite belirtilmiş — uygulanamaz
- [ ] Işık döngüsü / beslenme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — EVET (ayrı modellendi; cinsiyet × statü heterojenliği raporlandı)

Hücre çalışması ise (§3.4):
- uygulanamaz (insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bazal (1994) BMI, erkek | Kanada: 26.2 (SD 3.9), n=2.225 | beyaz-göç: 26.3 (4.0), n=174 ; bo-göç: 24.3 (3.4), n=105 | beyaz −Kanada +0.1 ; bo −Kanada −1.9 | — | tanımlayıcı | Tablo 4 |
| Bazal (1994) BMI, kadın | Kanada: 24.9 (5.2), n=2.652 | beyaz-göç: 24.3 (4.7), n=201 ; bo-göç: 23.2 (4.1), n=107 | beyaz −Kanada −0.6 ; bo −Kanada −1.7 | — | tanımlayıcı | Tablo 4 |
| Yıllık BMI eğimi, tüm kohort (ayarlı) | — (zaman etkisi) | erkek +0.09 ; kadın +0.09 kg/m²/yıl | 12 yılda ≈ +1.1 kg/m² | — | erkek %95 CI 0.07–0.11 ; kadın 0.06–0.11 | Tablo 1 (Time satırı) |
| Ayarlı ortalama fark, bo-göç vs Kanada (erkek) | Kanada referans | −2.28 kg/m² | — | — | %95 CI −3.02, −1.53 (metin −2.27 yazar; 0.01 yuvarlama farkı) | Tablo 1 + metin |
| Ayarlı ortalama fark, bo-göç vs Kanada (kadın) | Kanada referans | −1.84 kg/m² | — | — | %95 CI −2.79, −0.90 | Tablo 1 |
| Ayarlı ortalama fark, beyaz-göç vs Kanada (erkek) | Kanada referans | −0.32 kg/m² | — | — | %95 CI −0.91, 0.27, ANLAMSIZ (Tablo 1'de "(−91" basım hatası; abstract −0.91 doğrular) | Tablo 1 + abstract |
| Ayarlı ortalama fark, beyaz-göç vs Kanada (kadın) | Kanada referans | −1.05 kg/m² | — | — | %95 CI −1.74, −0.35, anlamlı | Tablo 1 |
| Eğim etkileşimi, beyaz×zaman (erkek) | Kanada eğimi referans | +0.03 kg/m²/yıl ek | 12 yılda ≈ +0.36 ek | — | %95 CI 0.00–0.07 | Tablo 1 |
| Eğim etkileşimi, bo×zaman (erkek) | Kanada eğimi referans | −0.05 kg/m²/yıl | 12 yılda ≈ −0.6 (uzaklaşma) | — | %95 CI −0.09–0.00 | Tablo 1 |
| Eğim etkileşimi (kadın) | — | — | — | — | iki etkileşim de ANLAMSIZ (kadında hız farkı yok) | Tablo 1 + metin |
| Göçmen-alt-model: time-since-immigration (HAM) | — | +0.11 kg/m²/yıl-göç | — | — | %95 CI 0.09–0.12 | Tablo 2 |
| Göçmen-alt-model: time-since-immigration (AYARLI) | — | +0.03 kg/m²/yıl-göç | hamın ~1/4'ü | −73 % sönüm | %95 CI −0.01–0.06, ANLAMSIZ | Tablo 2 |
| Göçmen-alt-model: bo vs beyaz (ayarlı) | beyaz referans | −1.21 kg/m² | — | — | %95 CI −1.96, −0.46 (time-since-immigration ayarına RAĞMEN korunur) | Tablo 2 |
| Fig 2 yörünge | Kanada + beyaz erkek üst bant | bo-göçmen alt bant (12 yıl boyunca) | ~2 birim açıklık korunur | — | görsel (sayılar Tablo 4'ten) | Fig 2a/2b |

- **Dağılım ölçüsü:** SD (bazal ortalamalarda) + %95 CI (model katsayılarında); SEM yok ← çeviri gerekmedi
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Erkek Kanada 26.2 (fazla-kilo bandı), bo-göç 24.3 (normal üstü); kadın Kanada 24.9, bo-göç 23.2. 12-yıllık ortak sürüklenme +0.09/yıl ≈ +1.1 kg/m² — grup farkları (~2 birim) sürüklenmeden BÜYÜK.
- **Doz–yanıt (K4):** süre dozu sürekli (time-since-immigration) + 12-yıllık pencere; ham eğim +0.11 → ayarlı +0.03 (yaş ayarıyla sönüm) — kesitsel süre-okumalarının şişme uyarısı.
- **Zaman seyri:** 7 noktalı yörünge (Fig 2): bo-göç eğrisi 12 yıl boyunca altta paralel/sapmalı; beyaz erkek Kanada'ya yaklaşır (etkileşim +0.03/yıl).
- **Etki büyüklüğü (standardize):** bo-göç farkı −2.28 / SD~3.9 ≈ 0.6 SD (orta-büyük, seviye farkı); eğim farkları ±0.03–0.05/yıl (küçük, ama 12 yılda birikir).
- **Dropout / kayıp veri:** 207 kişi (7 dalganın tamamında verisiz) dışlandı; ölüm %5 erkek / %3 kadın (dışlandı, rekabet eden risk modellenmedi); yaşayanlarda %93 erkek / %90 kadın gözlem eksiksiz; eksik MICE (20 imputasyon) — raporlanan sonuçlar tam-vaka (fark <0.5×SE olduğu için).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 sayısal eğri-değeri vermez (Tablo 4 dalga-ortalamalarından okunur); Appendix II (bazal demografi) ve Appendix V (dalga-bazlı ortalamalar) web-ekleri okunmadı.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 12-yıllık birey-içi izlemde YAKINSAMA YOK (beyaz-olmayan göçmen ~2 birim altta sabit; erkek eğim etkileşimi −0.05/yıl ile hatta uzaklaşır). YALNIZCA beyaz erkek Kanada seviyesine yakınsar (seviye farkı −0.32 ns + eğim +0.03/yıl). Time-since-immigration etkisi ham +0.11 iken yaş-ayarlı +0.03'e söner (ns) → **düzeltilmiş-ham kontrastı**: kesitsel süre gradyanları yaş-kompozisyonuyla ŞİŞER; boyuna ayar şart. Beyaz-olmayan/beyaz farkı (−1.21) süre ayarına rağmen korunur → fark süreyle açıklanmaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Göçmenler ev-sahibine yakınsar" genellemesini göstermiyor (etnik-grup × cinsiyet heterojen; kadınlarda hız farkı yok). Neden yakınsamadıklarını göstermiyor (diyet ölçülmedi; göç sınıfı — ekonomik/aile/mülteci — yok; bo-grup içi alt-etnisite analizi n=212 ile yapılamadı). Asyalılarda düşük BMI = düşük yağ demek değil (yazar-itiraflı ölçüm sınırı).
- **Nedensellik etiketi (K6):** KATKILI (birey-içi zaman sırası + random-slope + etkileşim testi; seçim ve ölçüm artığı açık) · **Gerekçe:** aynı bireyin 12-yıllık eğimi modellendi; ama randomizasyon yok, öz-bildirim var, geri-dönüş seçilimi modellenmedi.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — KISMEN işaretlendi: yazar düşük-BMI'nın hastalık-kaynaklı olabileceğini (sağlık-seçilimi) tartışır ve 18–54 + 12y pencereyle sınırlar; AMA varışta sağlıklı-seçilim ve salmon bias ayrıştırılmadı; Heckman/kardeş-kuzen düzeltmesi YOK (VA-193'ün aradığı tasarım bu turda bulunamadı).
- **İnsana çeviri mesafesi:** Doğrudan insan; evren Kanada NPHS (uzak-bölge/rezerv/Yurt-dışı-üs hariç); öz-bildirim yanlılığının etnik-grup-farklı olabileceği bilinmiyor.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "'Sağlıklı göçmen etkisi'nin BMI yakınsaması olarak kaybı tüm göçmenlerde eşit yaşanmaz; yalnızca beyaz erkek göçmenler Kanada seviyesine yakınsadı; beyaz-olmayan göçmenler ~2 birim altta kaldı."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** küçük — metindeki erkek bo-farkı −2.27 vs Tablo 1 −2.28 (yuvarlama); beyaz-erkek CI'sinin Tablo 1 basımı "(−91" hatalı, abstract −0.91 ile düzelir. "12 yıl kısa olabilir" itirafı hız-yorumunu sınırlar (yazarın kendi notu).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) ÖZ-BİLDİRİM 7 dalgada (D3z tavanı; boya fazla/kiloya eksik eğilimi cinsiyet×etnisite-farklı olabilir). (2) Bo-göçmen heterojen torba (G.Asya/Çin/Siyah tek grupta; n=212 alt-ayrım yetersiz). (3) Göç sınıfı yok (ekonomik/aile/mülteci sağlık-seçilimi farklıdır). (4) Asyalılarda BMI yağ-dağılımını küçümser (bel çevresi/deri-kıvrımı yok). (5) Web ekleri (Appendix II/V) okunmadı. (6) 12y yakınsama için kısa olabilir (yazar itirafı).
- **İstatistik sorunları:** Tablo 1 basım hataları ("−0.32 (−91, 0.27)", "−−0.18"); çoklu etkileşim testi (cinsiyet×statü×zaman) düzeltmesiz; ölüm dışlanması (rekabet eden risk yok); MICE detayı yöntemde var ama duyarlılık tablosu eklerde (okunmadı).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** makalede fon beyanı bu kayda alınmadı → **kontrol edilmedi, açık bırakıldı**; tasarım-yönlü bozulma belirtisi yok.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayıt değil; yön, Menigoz 2018 9-dalga HILDA bulgusuyla kısmen zıt (Avustralya'da 10–19y daha hızlı artış; abonelik — doğrulanamadı) ve Roshania 2008 NIS varış-yaşı×süre etkileşimiyle uyumlu-yönde (kesitsel, abonelik).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no yazılmadı — deftere dokunma yasağı) Boyuna yakınsama-testi: beyaz-olmayan göçmende yakınsama yok; beyaz erkekte var (cinsiyet×etnisite koşullu).
- **Bu çalışmanın zayıflattığı iddia(lar):** "Süre uzadıkça tüm göçmenler ev-sahibi BMI'ına yakınsar" öncülü (bo-göç 12y sabit ~2 birim altta; süre-ayarlı fark −1.21 korunur) + "ham süre-eğimi nedenseldir" okuması (ham +0.11 → ayarlı +0.03 ns).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (1) Menigoz K et al. 2018, Ann Epidemiol 28:160–168, DOI 10.1016/j.annepidem.2018.01.006, PMID 29395665 — HILDA 9 dalga (n=20.934, 101.717 kişi-yıl) + göçmen-alt-kohortu (n=4.583): 10–19y kalış ≥30y'ye göre daha hızlı YILLIK artış; ABONELİK → tam metin kapalı, VA-193'ün doğal 4. adayı. (2) McDonald JT, Kennedy S. 2005, Soc Sci Med 61:2469–2481 — 20–30y projeksiyonu. (3) Cairney J, Ostbye T. 1999, Can J Public Health 90:120–124 — Asyalı-düşük gradyanın erken kanıtı. (4) Roshania 2008 (PMID 18846044) — varış-yaşı×süre.
- **Açtığı veri açığı:** ölçümlü (klinik) + göç-sınıflı + kardeş/kuzen-içi tasarımlı boyuna göç kohortu; Heckman-seçim düzeltmeli varış-hızı tahmini (VA-193 hedefi; bu turda bulunamadı).
