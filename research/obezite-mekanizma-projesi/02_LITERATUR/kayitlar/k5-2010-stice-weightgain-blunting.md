# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Weight gain is associated with reduced striatal response to palatable food.
- **Yazarlar / yıl / dergi:** Stice E, Yokum S, Blum K, Bohon C / 2010 / J Neurosci 30(39):13105–13109.
- **DOI / PMID:** 10.1523/JNEUROSCI.2105-10.2010 / **PMID 20881128** · PMCID PMC2967483 (açık erişim).
- **Tam metne erişildi mi:** evet (PMC tam-metin HTML + Fig 1–4 okundu; 2026-11-04 doğrulandı).
- **Supplement okundu mu:** hayır (yok — Europe PMC `hasSuppl:N`; makalede ek dosya sunulmamış).
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5-aleyhte ajanı.
- **Europe PMC doğrulama:** `search?query=EXT_ID:20881128&format=json&resultType=core` → hitCount 1, PMID/DOI/PMCID birebir. Sorgu bağlamı: `TITLE_ABS:("food reward" OR dopamine OR "neural response") AND TITLE_ABS:(obesity) AND TITLE_ABS:(predisposition OR reverse OR bidirectional OR Mendelian)` (2026-11-04 damgası, hitCount 60); bu makale sorgunun reverse/bidirectional kolunu Fig-düzeyinde tutan birincil-challenge'dır (doğrudan başlık-eşleşmesi aranmaz, Fig-kanıt aranır).

## SINIFLANDIRMA
- **D kodu:** D3 (insan, prospektif tekrarlı-ölçüm kohortu, objektif maruziyet = tartımlı BKİ değişimi; randomizasyon yok).
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = 6 ayda BKİ'de ortalama **+%4.41** artış (kilo-alan grup; aralık +%2.6–8.2) ; insanda ölçülen aralık = olağan erişkin kilo-alım bandı ; oran ≈ 1 kat (fizyolojik kilo-alımının kendisi).
- **İlgili katman(lar):** L3 (ödül ve davranış: dorsal striatum/kaudat BOLD yanıtı) + L1 (BKİ değişimi).
- **İlgili hipotez kartı/kartları:** Food-reward ileri-ok hipotezi (kart yok — aleyhte veri olarak kart açılmasını bekler; en yakın: H31).
- **Rakip model bağlantısı:** M-EBM lehine dolaylı (alım/kilo-artışı önce, ödül-körelmesi sonra).

## TASARIM
- **Model sistemi:** insan; fazla-kilolu/obez genç kadınlar (yaş 21.0 ± 1.11; BKİ 27.8 ± 2.45).
- **n:** toplam 26 ; grup başına kilo-alan 8 / stabil 12 / veren 6 ; **biyolojik replikat** 26 / teknik replikat yok (fMRI within-subject).
- **Süre:** 6 ay (başlangıç + 6-ay takip taraması).
- **Maruziyet / müdahale:** doğal kilo-değişimi (müdahale yok; gruplar >%2.5 BKİ artışı / <%2 değişim / >%2.5 BKİ azalışı ile tanımlandı).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kilo-stabil grup (n=12) iç kontrol; tat-kontrolü = tatsız çözelti (25 mM KCl + 2.5 mM NaHCO₃); analizde bazal BKİ + tarama-saat-farkı kovaryat.
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (belirtilmemiş; SPM5 standart boru-hattı).
- **Birincil sonlanım (önceden belirlenmiş):** milkshake-alımı vs tatsız-çözelti BOLD kontrastında grup × zaman etkileşimi (apriori ROI: dorsal striatum/kaudat, Stice 2008a zirvelerinden 10 mm küre).
- **Ölçüm yöntemi:** Siemens Allegro 3T fMRI (milkshake-paradigması: 5 run × 20 milkshake + 20 tatsız olay; 0.5 mL/5 sn) + dijital tartı/stadiometre ile BKİ.
- **Kayıt (registry) no ve protokol uyumu:** yok (K9 — gözlemsel prospektif; sonlanım kayması değerlendirilemez).

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan).
Hücre çalışması ise (§3.4): uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Sağ kaudat aktivasyonu (milkshake–tatsız), takip–bazal değişimi: kilo-alan vs stabil | stabil (n=12): BKİ değişimi ort +%0.05 (aralık −0.64–1.7; +0.5 libre) | kilo-alan (n=8): BKİ değişimi ort +%4.41 (aralık +2.6–8.2; +6.4 libre) | — (parametre-estimati farkı, Fig 3 saçılım) | — | zirve (12,−6,24): Z=3.44, FDR-düzeltmeli p=0.03, r=−0.35; ikinci zirve (9,0,15): Z=2.96, FDR p=0.03, r=−0.26 | Results-metin + **Fig 3** (koronal kesit + grup saçılımı) |
| Sağ kaudat değişimi ~ BKİ-değişim (sürekli, tüm n=26) | — | — | — | — | negatif ilişki (Fig 4 saçılım; yukarıdaki r değerleri grup-karşılaştırmasından) | **Fig 4** (ΔBKİ-% vs Δkaudat saçılımı) |
| Lateralizasyon kontrolü (sağ vs sol kaudat, yarıküre × zaman × grup) | — | — | — | — | F(1,18)=0.91, p=0.35 (etkileşim yok — sağ-yanlılık kanıtlanamaz) | Results-metin |
| Kilo-veren grup (n=6, BKİ ort −%4.7, aralık −3.1–−6.8; −6.8 libre) vs stabil/kilo-alan | — | — | — | — | kaudatta anlamlı değişim YOK | Results-metin + Fig 3 |

- **Dağılım ölçüsü:** grup BKİ-ortalamaları aralık ile raporlu; fMRI parametre-estimatları Fig 3 saçılımında (SD/SEM başlığı yok — dağılım çubuğu figürden okunur).
- **Baz değer (baseline) ve mutlak ölçek (K8):** gruplar bazal BKİ'de farklı değil (kovaryatla kontrol edildi); ham kilo: +6.4 / +0.5 / −6.8 libre.
- **Doz–yanıt (K4):** 3 seviye (alan/stabil/veren) ama monotonik gradyan testi yok; veren-kolda etki yok (asimetri).
- **Zaman seyri:** etki 6. ayda görüldü (tek takip noktası; ara-tarama yok).
- **Etki büyüklüğü (standardize):** r=−0.35 ve r=−0.26 (orta-küçük).
- **Dropout / kayıp veri:** — (belirtilmemiş; 26/26 iki tarama tamamlamış görünüyor).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 3 sağ panel grup-parametre-estimat saçılımı; Fig 4 sürekli-Δ saçılımı (eğim-sayısı metinde yok).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 6 ayda kilo ALAN kadınlarda lezzetli-gıda alımına sağ-kaudat yanıtı, stabil kadınlara göre AZALDI (iki apriori zirvede FDR-p=0.03). Zamansal sıra: kilo-artışı → striatal-körelme. Bu, food-reward ileri-okunun ("ödül-duyarsızlığı obeziteyi başlatır") tek-yönlü okumasını kırar: körelme, kilo-alımının SONUCU olarak da üretilebiliyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Başlangıçta körelmiş-ödülün riski artırdığını göstermez (bu makalede ileriye-dönük risk testi yok; o, Stice 2008a'nın işi). Doğrudan dopamin ölçümü YOK (BOLD proxy; yazarlar da spekülasyon diyor). Kilo-veren kolda toparlanma YOK (n=6, güçsüz).
- **Nedensellik etiketi (K6):** KATKILI (ters yönde: kilo-alımı → striatal-yanıt azalmasına katkıda bulunur) · **Gerekçe:** prospektif tekrarlı-ölçüm + zaman-sırası + apriori-ROI + FDR; ama n küçük, DA doğrudan ölçülmedi, lateralizasyon kanıtlanamadı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET; **ayrıştırıcı veri VAR — bu kaydın merkezi:** within-subject tasarımda *değişim*, kilo-değişimini takip ediyor (alan-kolda azalma, stabil-kolda yok). İleri-ok hipotezi ("ödül yanıtı önsel bir özelliktir, kilo aldırır") bu deseni öngörmez; ters-ok ("kilo alımı yanıtı köreltir") öngörür. Kilo-veren kolda anlamlı geri-dönüş bulunamaması etkinin asimetrik/doz-eşikli olabileceğini düşündürür, ters-oku çürütmez (güç yetersizliği daha olası).
- **İnsana çeviri mesafesi:** çeviri yok — doğrudan insan verisi; ama örneklem dar (genç, kadın, zaten fazla-kilolu/obez; n=26), 6-ay tek-pencere, tarama-saati standardizasyonu bozuk (%62'si 3-saatten fazla kayık; kovaryatla düzeltildi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Düşük ödül-duyarlılığı fazla-yemeyi artırır, fazla-yeme de ödül-duyarlılığını daha da köreltir" — çift-yönlü *feedforward* modeli; ayrıca Steele 2010 (cerrahi-sonrası D2-artışı) ve Yamamoto (fare gen-regülasyonu) ile uyum iddiası.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** Bu makalenin YENİ verisi yalnızca GERİ bacaktır (kilo-alımı → körelme). İLERİ bacak (düşük-yanıt → kilo-alımı) bu makalede test edilmedi, Stice 2008a atfıyla taşındı. Feedforward-sentez yazar çıkarımıdır, bu makalenin Fig-kanıtı değildir.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** n küçük (alan n=8); örneklem zaten fazla-kilolu (kilo-ÖNCESİ körelme dışlanamaz — yazarların kendi itirafı Discussion'da); DA doğrudan ölçülmedi (BOLD→DA çıkarımı Hakyemez/Schott atıflarıyla köprüleniyor, ölçülmüyor); tarama-saati kayması; tokluk-öncesi açlık standardizasyonu doğrulanmadı (beyan-ası).
- **İstatistik sorunları:** ROI-apriori + FDR düzeltmeli (usulüne uygun); ama sağ-sol lateralizasyon testi negatifken (p=0.35) "sağ kaudat" vurgusu raporlama-asimetrisi riski taşır; veren-kol (n=6) güçsüz-null.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH R1MH64560A + DK080760 (kamu).
- **Tekrarlanabilirlik (K10):** Yön-bağımsız tekrar bu kayıtta yok; Burger-Stice 2014 (habitüasyon eğimi ~ BMI-artışı) aynı laboratuvarın tamamlayıcı prospektif kanıtıdır — bağımsız laboratuvar tekrarı borç.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — K5 aleyhte kaydı; ledger'a yazılmaz).
- **Bu çalışmanın zayıflattığı iddia(lar):** food-reward ileri-ok hipotezi ("yüksek/belirgin ödül-yanıtı obeziteyi başlatır ve tek-yönlüdür"); ödül-körelmesinin yalnızca önsel/genetik bir özellik olduğu iddiası.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Johnson-Kenny 2010 Nat Neurosci (deneysel geri-ok; BU TURUN 2. kaydı); Steele vd. 2010 Obes Surg (cerrahi-sonrası D2-artışı; bu makalenin Discussion-atıfı, Fig-teyidi BORÇ); Stice 2008a Science (ileri-bacak orijinali, PMID 18927395).
- **Açtığı veri açığı:** normal-kilolu yüksek-risk kohortunda kilo-ÖNCESİ striatal-yanıt + kilo-sonrası tekrar (yazarların kendi önerisi); kilo-verme kolunda yeterli-güçlü toparlanma testi.
