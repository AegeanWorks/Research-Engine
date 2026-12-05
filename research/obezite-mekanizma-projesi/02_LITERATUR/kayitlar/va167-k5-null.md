# VA-167 K5 — ARZ-OBEZİTE-NULL-KARŞITI + EV-DIŞI-PAY-NULL (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı (iki kayıt tek dosyada; her kayıt şablon bölümlerini taşır).
> **Brifing (T412 VA-167 K5):** Tek görev — arz-obezite-null-karşıtı + ev-dışı-pay-null Figür düzeyinde tara, kayıt yaz.
> **Kurallar:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Fig/Tab hücrelerinden (Kayıt 1: T288-L1/K5b tam-metinleri Fig1–2/Fig5–7/Tablo1/metin; Kayıt 2: PMC13599368 fullTextXML Tablo 2–3 + Fig 3 + Results-metin). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu tur adversarial-null kaydıdır; pozitif arz/porsiyon kanıtı (Rolls/Zlatevska/Young-Nestle) bu dosyaya taşınmadı. En güçlü Fig-düzeyli null bu dosyadadır (Kayıt 2 üst-kuyruk + Kayıt 1 ters-yön).
> **Kural K1:** VERİ bölümleri Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo/Fig hücreli).

---

## ARAMA KÜNYESİ (T412 VA-167 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + yayıncı/PMC tam-metin XML, 2011–2026
- **S_K5a (arz-obezite-null-karşıtı avı):** `TITLE_ABS:("food supply" OR "energy supply") AND TITLE_ABS:(obesity OR "body weight") AND TITLE_ABS:(null OR "no association" OR paradox OR decoupling)` → **hitCount 73** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra preprint-atlas + Grasgruber-FAOSTAT-derlemesi; bu turun Fig-kaynağı bu sorguda DEĞİL — T288'de Fig-düzeyinde okunmuş Barclay/Vandevijvere/Rehkamp bu kayda taşındı, sayılar tam-metin Fig/Tab hücreleri)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22food%20supply%22%20OR%20%22energy%20supply%22)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22%20OR%20paradox%20OR%20decoupling)&format=json&pageSize=5&resultType=core`
- **S_K5b (ev-dışı-pay-null avı):** `TITLE_ABS:("away from home" OR "food away from home" OR FAFH) AND TITLE_ABS:(obesity OR BMI OR "body weight")` → **hitCount 185** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra: Budhathoki 2026 PMID 42775672 / PMCID PMC13599368 — açık-erişim, bu kaydın Fig-kaynağı; doğrulanmış `inPMC=Y`, `isOpenAccess=Y`)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22away%20from%20home%22%20OR%20%22food%20away%20from%20home%22%20OR%20FAFH)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20%22body%20weight%22)&format=json&pageSize=5&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** `EXT_ID:42775672` → 1 (Budhathoki 2026, `inPMC=Y`, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`) · `EXT_ID:22254107` → 1 (Barclay 2011, `inPMC=Y`) · `EXT_ID:26170502` → 1 (Vandevijvere 2015, `inPMC=Y`) — üçü de Europe PMC ile doğrulandı
- **Tam-metin erişimi:** `PMC13599368/fullTextXML` OKUNDU (bu tur, Tablo 2–3 + Fig 2–3 + Results-metin §3.1–3.2; sayıların tamamı buradan; abstracttan sayı YOK) · Barclay/Vandevijvere/Rehkamp tam-metinleri T288 dalgasında OKUNDU (Fig1–2/Fig5–7/Tablo1/metin; bu turda yeniden çekilmedi, hücreler taşındı — T288-L1/K5b kayıtları kaynak)
- **Defter/kart/tur/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

# KAYIT 1 — Arz-obezite-null-karşıtı (Avustralya-paradoksu + ABD-2000→2010-plato + 69-ülke-uyumsuz-azınlık)

## KÜNYE

- **Başlık:** The Australian Paradox: a substantial decline in sugars intake over the same timeframe that overweight and obesity have increased (+ tamamlayıcı: Rehkamp 2016 Amber Waves + Vandevijvere 2015 Bull WHO — aynı VERİ bloğunda Fig-hücreleri)
- **Yazarlar / yıl / dergi:** Barclay AW, Brand-Miller J / 2011 / Nutrients 3(4):491–504 [birincil]; Rehkamp S / 2016 / Amber Waves (USDA-ERS) [tamamlayıcı Fig-hücresi]; Vandevijvere S, Chow CC, Hall KD vd. / 2015 / Bull World Health Organ 93(7):446–456 [tamamlayıcı Fig-hücresi]
- **DOI / PMID:** 10.3390/nu3040491 / PMID 22254107 (PMCID PMC3257688, açık) · Rehkamp: 10.22004/ag.econ.252647 / PMID yok (gri-literatür ERS) · Vandevijvere: 10.2471/blt.14.150565 / PMID 26170502 (PMCID PMC4490816, açık) — üçü de Europe PMC ile doğrulandı (T288 damgası 2026-11-04)
- **Tam metne erişildi mi:** evet (Barclay PMC açık tam-metin Fig1–7 + §3 metin; Rehkamp ERS sayfa + metin; Vandevijvere PMC açık tam-metin Tablo1 + Fig1–5 + metin — T288-L1/K5b dalgasında okundu)
- **Supplement okundu mu:** hayır (Barclay düzeltme/corrigendum içerikleri okunmadı; Rehkamp tek-sayfa özet ek-tablosuz; Vandevijvere ek-dosyasız)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T412 VA-167 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D9 (ekolojik zaman serisi / idari arz muhasebesi; üç kaynak da ülke-düzeyi seri, bireysel alım/sonlanım yok)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = kişi-başı görünür/kayıp-düzeltmeli arz (kg/kapita/yıl, kJ/gün, kcal/kişi/gün) ; insanda ölçülen aralık = uygulanamaz (bireysel alım aralığı ile eşleştirme yok; tabak-israfı/ithal-işlenmiş kör nokta) ; oran = hesaplanamaz
- **İlgili katman(lar):** L1 (popülasyon enerji arzı) + L10 (gıda çevresi/arz bağlamı)
- **İlgili hipotez kartı/kartları:** H06/H01 arz-tarihleme bacağı (VA-167; kart yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-EBM'in arz-koluna ALEHTE (arz ↓/plato iken obezite ↑ deseni); toplam-enerji değil şeker/net-arz alt-kolunda

## TASARIM

- **Model sistemi:** insan popülasyonu, ekolojik seri: (a) Avustralya 1980–2003 FAO arz + 1980–2008 obezite anketleri + 1994–2006 satış; (b) ABD 2000 vs 2010 LAFA net-arz (215 emtia → 10 kategori); (c) 69 ülke çift-anket (1971–2010, ort. 12 yıl aray) + FAO arz + IOM/Hall-model
- **n:** ülke-düzeyi seriler; Avustralya FAO 1980–2003 + obezite 1980–2008; ABD 215 emtia iki-yıl; 69 ülke çifti (83→69: 8 kısa-aralık + 8 temsil-uyumsuz + 3 FAO-yok dışlandı) ; **biyolojik replikat** n/a / teknik replikat n/a
- **Süre:** (a) 1980–2003 arz + 1980–2008 obezite; (b) 10-yıl aralığı 2000→2010; (c) anket-arası 4–37 yıl
- **Maruziyet / müdahale:** yok (gözlemsel); izlenen: rafine sükroz/total tatlandırıcı arzı, SSB satış, net kcal/kişi/gün, Δarz vs Δağırlık
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ülke-içi zaman + UK/USA dış karşılaştırma (Barclay); yıllar-arası karşılaştırma (Rehkamp); ülke-içi zaman + model-çizgisi (Vandevijvere) — randomize değil
- **Randomizasyon:** yok · **Körleme:** n/a
- **Birincil sonlanım (önceden belirlenmiş):** yok (K9: ekolojik tarama, ön-kayıt yok; çoklu alt-seri — sonlanım kayması riski var)
- **Ölçüm yöntemi:** FAO apparent consumption (kg/kapita/yıl) + AIHW/NNS/NHS + AC Nielsen + endüstri satış (Barclay); LAFA kayıp-katsayılı arz eksi perakende/tüketici kaybı (Rehkamp); ölçülmüş ağırlık + FAO kJ/gün/kapita + Hall enerji-denge modeli (Vandevijvere)
- **Kayıt (registry) no ve protokol uyumu:** (K9) yok; ekolojik, ön-kayıtsız

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan ekolojik seri — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı tam-metin Fig/Tab/metin; abstracttan sayı YOK*

### V1. Avustralya ters-yön (Barclay Fig1–2/Fig5–7 + §3 — Fig-düzeyi; **en-güçlü-arz-null ★**)

| Sonlanım | Değer | Mutlak fark | % fark | Kaynak |
|---|---|---|---|---|
| Yetişkin fazla-kilolu/obez prevalansı 1980 → 2007-08 | %62 (15 milyon); çocuk %23 (5 milyon) | ~3 kat artış | ~+%200 | Fig1A-B + §3.1 |
| Rafine sükroz arzı (kg/kapita/yıl) 1980 → 2003 — AUS | 1980 baz | −11 kg | −%23 | Fig2A + §3.2 |
| Rafine sükroz — UK / USA | 1980 baz | UK −4 kg / USA −7 kg | −%10 / −%20 | Fig2B-C + §3.2 |
| Toplam nutritif tatlandırıcı — AUS / UK / USA | 1980 baz | AUS −9 kg (−25 g/gün); UK −2 kg (−6 g/gün); USA +13 kg (+37 g/gün, HFCS +22 kg/+%138) | −%16 / −%5 / +%23 | Fig2 + §3.2 |
| SSB satış (L/kapita) 2002 → 2006 AUS | 2002 baz | −64 milyon L (toplam); 129→125 mL/gün/kişi (2004→2006; 1994: 96) | ~−%10 (içecek payı) | Fig5A-B + §3.3 |
| Gazlı-içecekten gelen şeker 2002 → 2006 | 2002 baz | −12.402 ton (~600 g/kişi/yıl) | — | Fig6 + §3.3 |
| Diyet/düşük-joule içecek 1994 → 2006 | 41 mL/gün/kişi | 82 mL/gün/kişi (1997–2006 +%34) | ~2 kat | §3.3 |
| Çocuk SSB tüketici % + ort. alım 1995 → 2007 | 1995 baz (Fig7) | 16–18y: −%33 (278 g); 2–3y: −%55 (26 g); tüm yaşlarda düşüş (8–11y medyan hariç sabit) | −%6…−%55 | Fig7A-C + §3.4 |

### V2. ABD net-arz platosu (Rehkamp metin — Fig-düzeyi; obezite artarken arz düşer)

| Sonlanım | 2000 | 2010 | Mutlak fark | % fark | Kaynak |
|---|---|---|---|---|---|
| Toplam kayıp-düzeltmeli kcal/kişi/gün | 2.545 | 2.481 | −64 | −%2 | Makale metni |
| Tahıl | 596 | 581 | −15 | −%2.5 | Makale metni |
| İlave bitkisel yağlar | 480 | 518 | +38 | +%8 | Makale metni |
| Et + kümes + balık | 438 | 416 | −22 | −%5 | Makale metni |
| Kuruyemiş | ~58 (türetilmiş: 72/1.25) | 72 | — | +%25 (raporlanan) | Makale metni |
| Sebze / İlave şeker + tatlandırıcı | mutlak verilmedi | mutlak verilmedi | — | −%11 / −%11 (yalnızca %) | Makale metni |
| Hayvansal / bitkisel pay | %30 / %70 | %30 / %70 | 0 | — | Makale metni |
| Brüt-vs-net fark (tamamlayıcı, Buzby/Bentley 2010) | 430 mlr lbs arz | 133 mlr lbs kayıp (%31) = 1.249 kcal/kişi/gün | — | — | EIB-121 özeti + LAFA dok. 2010 tablosu |

### V3. Global uyumsuz-azınlık (Vandevijvere Tablo1 + Fig1–5 + metin — Fig-düzeyi)

| Sonlanım | Sayı | Kaynak |
|---|---|---|
| Ortak-artış ülkeleri | 56/69 ülke (%81) arz↑ + ağırlık↑; korelasyon overall P=0.011; HIC P<0.001; diğer gruplar n.s. | Fig1 + metin |
| Arz-artışı model-gereğini aşanlar | 45/56 ülkede Δarz > gerekli Δalım (%80) | Fig1–5 + metin |
| ★ Uyumsuz-a (arz↓ + ağırlık↑) 5 ülke | Eritre −63; İzlanda −343; Malezya −481; **Türkiye −602 kJ/gün (1993→2003)**; Özbekistan −2615 kJ/gün | Tablo1 + Fig1 sol-üst + metin |
| Uyumsuz-b (arz↑ + ağırlık↓) 3 ülke | İran −5 g; G. Afrika −100 g; Ruanda −800 g (+674 kJ/gün arz) | Metin + Tablo1 |
| Yetersiz-artış (sağ-üst ama çizgi-altı) 11 ülke | Benin, Şili, Dominik, Gabon, Hindistan, Endonezya, İrlanda, İtalya, Lübnan, Moritanya, Y. Zelanda | Metin |
| İkili-düşüş 5 ülke | Barbados, Burkina Faso, Kazakistan (−3778 kJ/gün, −0.9 kg/4y), Nijerya, İsviçre | Tablo1 + metin |

- **Dağılım ölçüsü:** belirtilmedi/CI-SE yok (ekolojik/idari seri noktaları; SEM değil; çeviri yok) ← *Rehkamp/Barclay/Vandevijvere üçünde de belirsizlik bandı raporlanmıyor*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Barclay 1980 seri-başı + kg/kapita/yıl ve mL/gün/kişi mutlakları tabloda; Rehkamp toplam + üç büyük kategoride mutlak baz mevcut (sebze/şeker yalnızca %); Vandevijvere Tablo1 ilk-anket arzı (örn. Türkiye 15.531 kJ/gün; ABD 12.770 +3.213 kJ/gün)
- **Doz–yanıt (K4):** doz seviyesi yok (gözlemsel); Avustralya'da yön TERS (arz ↓, obezite ↑, 23-yıllık monoton ayrışma); Vandevijvere Fig1'de Δarz–Δağırlık monoton-eğilimli saçılım ama 8/69 ters-yön
- **Zaman seyri:** Avustralya arz-düşüşü 1980–2003 monoton + obezite-artışı aynı pencerede monoton → 23-yıllık ters-yön ayrışma; ABD 2000→2010 iki-nokta (ara-yıl yok); global ülke-bağımlı 4–37 yıl (kırılma-yılı analizi YOK)
- **Etki büyüklüğü (standardize):** n/a (ekolojik)
- **Dropout / kayıp veri:** Avustralya yetişkin bireysel alım verisi 1995 sonrası yok (en güncel ulusal veri 15 yıl eski — yazar beyanı); global 83→69 ülke dışlaması (yukarıda); Rehkamp iki-nokta (ara-yıl yok) + 2000 yağ-bazı raporlama-artefaktlı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig1 panel eğrileri sayısal tablo değil ("3 kat" metin beyanı); Fig2 1970/1980/2000 ara-yıl çubukları sayısal çıkarılmadı; Fig2–5 gelir-grubu panelleri sayısal tablo değil

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V1) Avustralya'da 1980–2003 penceresinde şeker-arz eğrisi (rafine −%23, toplam −%16) ile obezite eğrisi (~3×) ters-yönlüdür; 2002–2006 SSB-satış düşüşü de obezite artışıyla çakışır. Arz-artışı-önceledi/sürükledi öngörüsüyle Avustralya verisi uyumsuzdur.
  - (V2) ABD'de 2000→2010 net enerji arzı −%2 düşerken (2.545→2.481) obezite prevalansı aynı on-yılda yükselmeye devam etti; brüt-vs-net farkı ~1.250 kcal/kişi/gün (2010) brüt-arz okumasını yukarı-yanlı kılar.
  - (V3) Globalde eş-artış baskın (56/69, HIC P<0.001) AMA 8/69 (%12) ters-yön + 11/69 yetersiz-artış; arz-artışı GEREKLİ-öncül iddiasını sınırlar. Türkiye −602 kJ/gün (1993→2003) uyumsuz-a grubundadır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Şeker-azaltmanın obeziteyi *artırdığını* göstermez (ekolojik ters-ilişki nedensel okunamaz).
  - Toplam-enerji/yağ arzını dışlamaz (WHO analizi: AUS enerji-arz artışı neredeyse tamamen yağdan — Discussion).
  - Kırılma-ÖNCELİĞİ göstermez (iki-nokta/joinpoint-yok tasarım; hangi eğrinin önce kırıldığı bilinemez — T288 çekirdek sorusuna doğrudan cevap vermez).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** üç kaynak da D9 ekolojik; karşı-olgusal tanımlama, kontrol grubu ve bireysel maruziyet yok; ancak Z1-zamanlama sorusunda K5b aleyhine kayıt değeri taşır
- **Ters nedensellik kontrolü (K7):** uygulanabilir — kısmen ayrıştırıcı · obezitenin geçmiş FAO arz muhasebesini (üretim+stok+ithalat−ihracat−yem/tohum/israf) aynı pencerede ters etkilemesi beklenmez (bireysel ters-yol yok, arz serisi antropometriden bağımsız ölçülüyor); uzun-vadede talep→arz çekişi mümkün, AMA arz DÜŞERKEN obezite YÜKSELDİĞİNDEN talep-çekişi bile uyumsuzluğu açıklayamaz → K5b aleyhine yorum güçlenir
- **İnsana çeviri mesafesi:** doğrudan insan popülasyon verisi; ancak apparent-consumption ↔ gerçek alım mesafesi var (israf/ithal-işlenmiş kör nokta; LAFA tüketimi yaklaştırır ama ölçmez)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** [Abstract KULLANILMADI.] Discussion tam-metinden: Barclay — "Australian Paradox … efforts to reduce sugar intake may reduce consumption but may not reduce the prevalence of obesity"; Vandevijvere — "increases in food energy supply are sufficient to explain increases in average population body weight, especially in high-income countries"; Rehkamp — tahıl 2000 ve 2010'da da birinci kalori kaynağı, kategori-payları durağan.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** ekolojik ters-ilişki Fig2+Fig5 ile uyumlu, ama "şeker-azaltma obeziteyi düşürmez" politika-önermesi bireysel-nedensel sıçrama (yazarlar ekolojik-yanılgı uyarısını kendileri yazar); "sufficient" dili 8 uyumsuz + 11 yetersiz ülke + aktivite-karıştırıcı kabulüyle aşınır (yazarlar RCT-olmazlığını not eder)

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** ekolojik yanılgı (grup↔birey); Rikkers vd. 2013 itirazı (ithal işlenmiş gıdadaki şeker + düşük-yanıtlı anketler → arz küçümsenmiş olabilir); FAO tabak-israfını düşmez; endüstri satış verisi bağımsız denetimsiz; yetişkin alım verisi 1995'te donuk; Rehkamp iki-nokta + 2000-bazı artefaktlı; Vandevijvere 36/69 çift yalnızca kadın, boy-verisi 13 ülkede komşu-ülke ikamesi, PAL varsayımlı
- **İstatistik sorunları:** CI/p yok (Barclay/Rehkamp); Vandevijvere gelir-grubu alt-analizlerinde güç düşüklüğü (HIC-dışı n.s.); çoklu alt-seri ön-kayıtsız (K9); Fig1 sayısal tablo değil
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Barclay: AWB GI-kitap serisi + GI-programı danışmanlığı (beyanlı); Rehkamp/Vandevijvere: USDA-ERS kurumsal / COI cümlesi yok (tam-metinde bulunamadı)
- **Tekrarlanabilirlik (K10):** kısmen var — Barclay & Brand-Miller 2013 güncellemesi paradoksun sürdüğünü raporladı; bağımsız grup (Rikkers) yönteme kısmen itiraz etti

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial null — tek-başına pozitif iddia üretmez; hüküm ana oturumun)
- **Bu çalışmanın zayıflattığı iddia(lar):** "şeker/enerji-arz artışı obezite kırılmasını önceledi/sürükledi; arz düşerse obezite düşer" formu — Avustralya −%23 ∥ ~3× ters-yönü + ABD 2000→2010 −%2 ∥ obezite-artışı + Türkiye −602 kJ/gün ∥ ağırlık-artışı bu formu tutmaz. [K5-adversarial: bu "zayıflatma", arz-sürücü-değil hükmü için LEHTE aleyhte-veridir — alan boş bırakılmadı.]
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "enerji arzı obeziteyle ilişkisizdir" (global 56/69 eş-artış + HIC P<0.001 LEHTE-çapa durur; yağ-arz kolu dışlanmadı); "şeker arzı korur" (ters-yön nedensel okunamaz); "kırılma-önceliği çözüldü" (joinpoint-yok tasarım kırılma-yılı vermez)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Rikkers vd. 2013 (PMID 23866719); Barclay & Brand-Miller 2013 update (PMID 24079329); Hall enerji-denge modeli (Vandevijvere ref 9); Bentley EIB-166 ara-yıl tabloları; 2016 shrink-güncelleme raporu
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) Avustralya 1995-sonrası bireysel yetişkin alım serisi + ithal-işlenmiş düzeltmeli arz serisi ile teyit; ülke-serilerinde joinpoint kırılma-yılı karşılaştırması (arz-kırılma vs obezite-kırılma; VA-167 çekirdeği)

---

# KAYIT 2 — Ev-dışı-pay-null (FAFH → BMI üst-kuyrukta sönümü; NHANES 2011–2020 kantil-regresyon)

## KÜNYE

- **Başlık:** Food Away From Home and Body Mass Index: Insights From a Quantile Regression Analysis of NHANES 2011-2020
- **Yazarlar / yıl / dergi:** Budhathoki N, Dahal KR, Bhusal UP / 2026 / BioMed Research International 2026:e6298673
- **DOI / PMID:** 10.1155/bmri/6298673 / PMID 42775672 (PMCID PMC13599368, Europe PMC ile doğrulandı 2026-11-06; `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`)
- **Tam metne erişildi mi:** evet (PMC13599368 fullTextXML; Methods + Tablo 1–2 + Tablo 3 + Fig 2–3 + Results-metin §3.1–3.2 okundu; Fig-yok-değil Tablo+Fig-düzeyi kanıt)
- **Supplement okundu mu:** hayır (File S1 VIF/diyagnostik + Table S1 dağılım-parçaları + Table S2 tam-sonuçlar açılmadı — yalnızca ana-metin atıfları alındı; ana Tablo/Fig yeterli)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T412 VA-167 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D3 (insan, ulusal-temsili kesitsel havuz + kantil-regresyon; CDC NHANES 4-döngü havuzu, survey-ağırlıklı; STROBE-uyumlu)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = son-7-günde ev-dışı hazırlanmış öğün sıklığı (ikili: <3 vs ≥3/hafta; medyan-kesimi, gerçek maruziyet) ; insanda ölçülen aralık = ABD yetişkin NHANES pratiği (2011–2020) ; oran = n/a (gözlemsel gerçek-doz, supra-fizyolojik yok)
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: sürekli BMI kg/m²) + L10 (gıda çevresi: ev-dışı-pay)
- **İlgili hipotez kartı/kartları:** VA-167 ev-dışı-pay kolu (H01/H06 gıda-ortamı bacağı; kart yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-EBM (ev-dışı-pay → BMI) + M-UPF/M-OBS (gıda-ortamı açıklaması) — üst-kuyruk-null ile ALEHTE

## TASARIM

- **Model sistemi:** insan popülasyonu; NHANES 2011–12 (n=4.778) + 2013–14 (5.083) + 2015–16 (4.829) + 2017–Mart-2020 (7.188) havuzu; ≥20 yaş; analitik n=21.878 (tam-vaka)
- **n:** toplam 21.878 ; grup başına ikili-maruziyet (≥3 FAFH %51.5 / <3 %48.5) ; **biyolojik replikat** n/a (gözlemsel) / teknik replikat n/a
- **Süre:** kesitsel havuz (9.2-yıllık dönem; 2019–20 COVID-yarım-döngüsü 2017–18 ile birleştirildi); tek-sonlanım BMI
- **Maruziyet / müdahale:** son-7-gün ev-dışı hazırlanmış öğün sayısı (restoran/fast-food/büfe/market/vending; soru-kelimesi Methods'ta birebir); medyan-kesim <3 vs ≥3 (önceki-literatüre dayalı); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** <3 FAFH/hafta referans (kesitsel); diyet-kalite kovaryatı (poor/fair/healthy) + PIR/gıda-güvencesi ayarlı
- **Randomizasyon:** yok (gözlemsel; survey-ağırlıklı QR + OLS-benchmark) · **Körleme:** katılımcı n/a / uygulayıcı n/a / analiz n/a (ölçüm: MEC boy-kilo; maruziyet öz-bildirim — körleme bildirilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** sürekli BMI (kg/m²; kantiller: 0.05/0.30/0.50/0.60/0.90 + ek 0.70/0.80/0.95 üst-kuyruk); OLS ortalama-benchmark
- **Ölçüm yöntemi:** MEC-ölçümü boy-kilo → BMI; FAFH anket-sorusu (0 / 1–21 / >21 → ikili); kovaryatlar: survey-yılı, cinsiyet, yaş, ırk, eğitim, medeni-durum, PIR, gıda-güvencesi, diyet-örüntüsü, sigara, vigor-iş-aktivitesi, diyabet, hipertansiyon
- **Kayıt (registry) no ve protokol uyumu:** (K9) kayıt yok (kesitsel ikincil analiz); ön-kayıt yok; R `quantreg` + `car` (VIF<2), CDC-ağırlık düzeltmesi (2/9.2 ve 3.2/9.2), iki-yönlü p<0.05

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan NHANES + QR — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Tablo 2–3 + Fig 3 + Results-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Tablo 2 + Fig 2 + Results-metin §3.1 — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / %) | Kaynak |
|---|---|---|
| Analitik kohort | 21.878 (tam-vaka; kayıp: BMI %1.5, gıda-güvencesi %3.2, PIR %10.6) | Methods + Tab 2 başlığı |
| Medyan BMI | 28.2 kg/m² (Q1 24.4, Q3 33.0) | Tab 2 |
| Obez (≥30) / Fazla-kilolu / Sağlıklı / Zayıf | %39.5 (8.727) / %32.2 (6.935) / %26.9 (5.874) / %1.4 (342) | Tab 2 |
| FAFH ≥3/hafta vs <3/hafta | %51.5 (9.957) vs %48.5 (11.921) | Tab 2 |
| Fig 2 BMI dağılımı | sağa-çarpık + az-outlier; mavi-kesikli medyan çizgisi | Fig 2 |
| Table S1 gradıyanı (metin-özeti) | ≥3 FAFH %51.0 (≤5p) → %55.3 (>90p); sağlıklı-diyet %76.6 → %48.4; diyabet %2.4 → %21.7; hipertansiyon %15.1 → %49.6 | §3.1 metin (S1-atfı) |

### V2. Kantil sönümü — ayarlı katsayılar (Tablo 3 + Fig 3 — Fig-düzeyi; **en-güçlü-null ★**)

| Kestirici (≥3 vs <3 FAFH) | Ayarlı β (kg/m²) | %95 CI | p / hüküm | Kaynak |
|---|---|---|---|---|
| OLS (ortalama-benchmark) | +0.30 | 0.12–0.49 | ** (anlamlı) | Tab 3 |
| 0.05 kantil (zayıf-kuyruk) | +0.29 | 0.00–0.58 | * (sınırda) | Tab 3 |
| 0.30 kantil | +0.35 | 0.12–0.58 | ** | Tab 3 |
| 0.50 kantil (medyan) | +0.29 | 0.03–0.56 | * | Tab 3 |
| 0.60 kantil (en-dik; fazla-kilolu) | +0.41 | 0.12–0.71 | ** | Tab 3 |
| 0.70 kantil | +0.39 | 0.07–0.71 | * (son anlamlı) | Tab 3 + metin |
| 0.80 kantil | +0.33 | −0.04–0.70 | ns (sıfırı kapsar) | Tab 3 |
| ★ **0.90 kantil (obez-kuyruk)** | **+0.32** | **−0.18–0.81** | **ns** | **Tab 3 + Fig 3** |
| ★ **0.95 kantil (aşırı-obez-kuyruk)** | **+0.25** | **−0.38–0.87** | **ns** | **Tab 3** |
| Ham (kovaryatsız) 0.90 / 0.95 | +1.00 (0.30–1.70) ** / +0.80 (−0.03–1.63) ns | — | kovaryat-öncesi anlamlı → ayarlıda söner (0.90) | Tab 3 ham-sütunu |
| Fig 3 eğrisi | alt-orta-kantillerde pozitif-bant; üst-kuyrukta CI genişler, sıfır-çizgisini keser | — | görsel-null | Fig 3 + metin |

### V3. Tanı-testleri + konfounder-yapısı (Methods/Results-metin + Tablo 3 dipnotu — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| OLS homoscedasticity (Breusch-Pagan + rezidü-vs-tahmin) | ihlal (QR gerekçesi) | §3.2 metin + File S1 atfı |
| VIF (genelleştirilmiş) | <2 (eşik 10; multikolinearite YOK) | Methods + File S1 atfı |
| Kovaryat-seti | survey-yılı + cinsiyet + yaş + ırk + eğitim + medeni-durum + PIR + gıda-güvencesi + diyet-örüntüsü + sigara + vigor-iş + diyabet + hipertansiyon | Tab 3 dipnotu |
| OLS ham → ayarlı atenüasyonu | 0.52 (0.33–0.71) → 0.30 (0.12–0.49) | Tab 3 |
| 0.90 ham → ayarlı atenüasyonu | 1.00 (0.30–1.70) → 0.32 (−0.18–0.81) | Tab 3 |

- **Dağılım ölçüsü:** %95 GA (QR + OLS regresyon; Fig 3 bantları); Tablo 2'de medyan (Q1,Q3) + survey-ağırlıklı % ← *SEM değil; çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) medyan BMI 28.2 (24.4–33.0); obez %39.5; FAFH-maruziyet %51.5; ayarlı β'lar +0.29–0.41 aralığında küçük-mutlak-etki (BMI ~28'e göre ~%1–1.5); üst-kuyrukta 0.25–0.33 null-bandında
- **Doz–yanıt (K4):** 1 doz seviyesi (ikili <3 vs ≥3; medyan-kesimi); monotoniklik TEST-EDİLEMEZ; doz-etki YOK-hükmü kurulamaz — VA-167 doz-borcu açık kalır
- **Zaman seyri:** tek-pencere kesitsel havuz (9.2 yıl); hız yok; dönem-karıştırıcısı survey-yılı kovaryatıyla tutuldu
- **Etki büyüklüğü (standardize):** ayarlı β +0.29–0.41 ≈ d 0.05–0.08 (SD~6 varsayımıyla çok-küçük); üst-kuyruk β 0.25–0.33 GA genişliği ~1.0–1.25 (belirsizlik-etki-büyüklüğünü aşar)
- **Dropout / kayıp veri:** eksik-veri dışlaması (BMI %1.5 + gıda-güvencesi %3.2 + PIR %10.6); tam-vaka 21.878; survey-ağırlığı CDC-kurallı (2/9.2 ve 3.2/9.2)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 3 kantil-katsayı eğrisi (Tablo 3 sayılarıyla birebir; üst-kuyruk CI-genişlemesi görsel); Fig 2 BMI-histogramı (sağa-çarpıklık gerekçesi); Table S1–S2 ham-parçalar (ana-metin atfı, sayı taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2) OLS-ortalama anlamlıdır (+0.30 [0.12–0.49]) AMA kantil-açılımı etkiyi dağıtır: alt-orta kantillerde +0.29–0.41 anlamlı iken obez-kuyrukta (0.80/0.90/0.95) üç tahmin de null'a düşer (0.33 [−0.04–0.70]; 0.32 [−0.18–0.81]; 0.25 [−0.38–0.87]). Ham-0.90 +1.00 anlamlı → ayarlı-0.90 +0.32 null sönümü, sinyalin kovaryat-yapıyla şiştiğini gösterir.
  - (V1+V3) FAFH-prevalansı kuyruk-boyu neredeyse düzdür (%51.0 → %55.3) AMA diyet/diyabet/hipertansiyon dik-gradyanlıdır (sağlıklı-diyet %76.6→%48.4) → between-pozitifin SES/diyet-konfounderiyle şişme deseni; OLS-homoscedasticity ihlali ortalama-modelin kuyruğu temsil etmediğini doğrular.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "Ev-dışı yemek kilo için etkisizdir, nokta" kanıtı değil — (a) maruziyet yalnızca sıklık-ikilisi (porsiyon/ED/menu-içeriği YOK), (b) üst-kuyruk CI geniş (0.90'da +0.81 üst-sınır %2.9 BMI-artışı da dışlanamıyor; güç-kaybı gerçek), (c) kesitsel (nedensellik kurulamaz; ters-yol: yüksek-BMI'lilerin ev-dışı-sıklığı değiştirmesi dışlanamaz).
  - "FAFH obeziteyi artırır" da göstermez — obez-aralıkta (≥30; örneklemin %39.5'i) etki sıfır-çevresindedir; ortalama-OLS obez-kuyruğa taşınamaz.
  - 0.05-kantil +0.29 (0.00–0.58) sınırda-anlamlılığı "zayıflarda etkilidir" hükmü vermez (alt-sınır 0.00).
- **Nedensellik etiketi (K6):** KORELE (OLS/alt-kantil) → ÜST-KUYRUKTA NULL · **Gerekçe:** aynı maruziyet-ölçümü, aynı sonlanım; yalnızca BMI-dağılımının obez-kuyruğunda tahmin null'a iner + CI sıfırı kapsar; kovaryat-atenüasyonu (ham→ayarlı) konfounding-yapısını doğrular
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (kesitsel; obezitenin FAFH-sıklığını ters etkilemesi + diyet-kısıtlaması-yolu bu tasarımda ayrıştırılmadı; yazarlar nedensel dil kullanmıyor)
- **İnsana çeviri mesafesi:** doğrudan insan verisi; ancak ABD NHANES-klinik+kayıt karması (2011–2020, ≥20 yaş), bugünkü teslimat/fast-casual karmasına + bugünkü porsiyon/ED'ye genelleme sınırlı; sıklık-ikilisi doz-taşımaz

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** [Abstract KULLANILMADI.] Results/Discussion tam-metinden: "QR revealed a broadly positive FAFH-BMI association … with statistically significant associations through the 70th percentile and less precise estimates in the upper tail" + "wider CI at 0.90 likely reflects greater variability and reduced precision in the tails" + homoscedasticity-ihlali QR-gerekçesi (Results §3.2 + Fig 3 metni).
- **Veriyle uyumlu mu:** evet (Tablo 3 sayılarıyla birebir: 0.70'e kadar anlamlı, 0.80/0.90/0.95 null; beta'lar + Fig 3 bandı) · **Fark nerede:** yok — yazarlar üst-kuyruk-null'u "güç/belirsizlik" uyarısıyla birlikte sunuyor; bu kayıt nokta-sönümü (%69'luk 0.90-atenüasyon: 1.00→0.32) + FAFH-düzlüğü/diyet-gradyanı birlikte okuyarak konfounding-yorumunu güçlendiriyor, ama CI-genişliğini zayıflıkta tutuyor

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** maruziyet öz-bildirim 7-gün-sıklık (hatırlama + sosyal-istenirlik; porsiyon/ED/içecek-ayrımı YOK); kesitsel (nedensellik kurulamaz — yazar-notlu); medyan-kesimi ikili-doz (doz-yanıt kurulamaz); teslimat-vs-restoran ayrımı yok
- **İstatistik sorunlar:** üst-kuyrukta güç/belirsizlik (0.90 GA-genişliği ~0.99; 0.95 ~1.25); çoklu-kantil (8 kantil) düzeltmesiz; 0.05-kantil alt-sınırı 0.00 (sınırda-anlamlılık); supplement (S1–S2/File-S1) açılmadı
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Henry Ford/MSU/SUNY-Cortland/UNSW kurumsal; sanayi fonu yok; COI beyanı makalede yok (tam-metinde bulunamadı)
- **Tekrarlanabilirlik (K10):** yön-tutarlı tekrarlar: Nagao-Sato 2022 NHANES 2011–18 (PMID 36014892, >2/hafta diyet-kalite + kadın-BMI eğilimi) + Tate 2026 HEI-2020 (≥5/hafta −4.78-puan) — ikisi de diyet-kalite kolunda, BMI-kantil-null bu kayıtla ilk (Fig-borcu değil)

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial null — tek-başına pozitif iddia üretmez; hüküm ana oturumun)
- **Bu çalışmanın zayıflattığı iddia(lar):** "Ev-dışı öğün sıklığı (≥3/hafta) obez-aralıkta da BMI'yı anlamlı yükseltir; ortalama-OLS obez-kuyruğa taşınır" iddiası — ayarlı-OLS +0.30 anlamlı iken ayarlı-0.90 +0.32 ns + ayarlı-0.95 +0.25 ns'e sönmesi + 0.80'de de null (0.33 [−0.04–0.70]) + FAFH-kuyruk-düzlüğü (%51.0→%55.3) bu iddiayı zayıflatır. [K5-adversarial: bu "zayıflatma", ev-dışı-sürücü-değil hükmü için LEHTE aleyhte-veridir — alan boş bırakılmadı.]
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Ev-dışı yemek kilo-yapmaz" (porsiyon/ED ölçülmedi; üst-kuyruk CI +0.81 üst-sınırı etkiyi dışlamaz; kesitsel ters-yol açık); "FAFH-diyet-kalite-boşluğu yoktur" (aynı örneklemde HEI-kolu negatiftir — Nagao-Sato/Tate yönü durur); "ortalama-etki yoktur" (OLS +0.30 durur — kuyruk-null ortalamayı silmez)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Nagao-Sato & Reicks 2022 tam-metin (PMCID PMC9414510, >2/hafta HEI + kadın-BMI; açık); Tate & Petersen 2026 tam-metin (PMCID PMC13355201, HEI-2020 −4.78; açık); File S1 + Table S1–S2 (VIF/diyagnostik + tam-kovaryat sayıları — bu kayda açılmadı)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) porsiyon/ED-ayarlı FAFH-sıklık × BMI-kantil tekrarı + FAFH-içerik (fast-food vs full-service) ayrımlı üst-kuyruk tekrarı + boylamsal FAFH→ΔBMI (kesitsel-köprü VA-167'de açık kalır)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(%22food%20supply%22%20OR%20%22energy%20supply%22)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22%20OR%20paradox%20OR%20decoupling)&format=json&pageSize=5&resultType=core
# hitCount=73 (2026-11-06) · ilk-sıra preprint-atlas + Grasgruber-FAOSTAT (bu kaydın Fig-kaynağı DEĞİL; Fig-kaynağı T288-Barclay/Vandevijvere/Rehkamp)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(%22away%20from%20home%22%20OR%20%22food%20away%20from%20home%22%20OR%20FAFH)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20%22body%20weight%22)&format=json&pageSize=5&resultType=core
# hitCount=185 (2026-11-06) · ilk-sıra 42775672 (Budhathoki, bu kaydın Fig-kaynağı)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A42775672&format=json&resultType=core
# hitCount=1 (2026-11-06) · Budhathoki, DOI 10.1155/bmri/6298673, PMCID PMC13599368, inPMC=Y, isOpenAccess=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13599368/fullTextXML
# Budhathoki tam-metin (bu turda okundu)
# Tab 2: n=21878; medyan-BMI 28.2 (24.4,33.0); obez %39.5; FAFH-≥3 %51.5
# Tab 3 ayarlı: OLS +0.30 (0.12-0.49); 0.05 +0.29 (0.00-0.58); 0.30 +0.35 (0.12-0.58); 0.50 +0.29 (0.03-0.56); 0.60 +0.41 (0.12-0.71); 0.70 +0.39 (0.07-0.71); 0.80 +0.33 (-0.04-0.70) ns; 0.90 +0.32 (-0.18-0.81) ns; 0.95 +0.25 (-0.38-0.87) ns
# Fig 3: kantil-katsayı eğrisi + üst-kuyruk CI-genişlemesi (sıfır-çizgisini keser); Fig 2: sağa-çarpık BMI
```

(End of file — T412 VA-167 K5, 2026-11-06)
