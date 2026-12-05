# VA-153 T318 K5 — PMID KARŞI KİMLİK-DOĞRULAMA (ADVERSARİAL: 627 / 888 / 889)

> **Tur:** VA-153 · **Kod:** T318-K5 · **Brief:** ADVERSARİAL — bu iddialara bağlı PMID'lerin YANLIŞ makalelere ait olduğunu kanıtlamaya çalış.
> **Hedef iddialar:** 627 (4-HNE biyofiziksel rejim) · 888 (RA / RALDH3 / PNN) · 889 (RA / ADAMTS-MMP / TIMP-3)
> **Hedef PMID'ler (5):** 12594514 (iddia 627) · 16836633 (iddia 888) · 10562534 + 11440656 + 15280384 (iddia 889)
> **Yöntem:** Europe PMC REST `EXT_ID` sorgusu, `resultType=core`, her PMID tek tek. Bu kayıt tam-metinsizdir: yalnızca Europe PMC core kaydı + abstract görüldü.
> **Kapsam dışı not:** iddia 627'nin ikinci kimliği `17728753 → 17728716` (Parton 2007) 2026-10-25 denetiminde zaten düzeltildi; VA-153'ün açık kalan ayağı yalnız `12594514` yerine geçecek kaynaktır. Bu dosya onu yeniden sorgulamaz.
> **Kural:** sayı uydurulmadı; eşleşme-varsayımı yazılmadı. Her eşleşme künye-kanıtıyla gösterildi, aksi Fig-borcu / tam-metin borcu olarak yazıldı.
> **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-153 T318-K5 adversarial turu

**Sorgu kanıtı (5 sorgu, 5 × hitCount=1):**

- `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:12594514&format=json&resultType=core` → `hitCount:1`
- `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:16836633&format=json&resultType=core` → `hitCount:1`
- `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:10562534&format=json&resultType=core` → `hitCount:1`
- `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:11440656&format=json&resultType=core` → `hitCount:1`
- `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:15280384&format=json&resultType=core` → `hitCount:1`

**Adversarial özet hüküm (detay bloklarda):**

| PMID | Bağlı iddia | Adversarial sonuç |
|---|---|---|
| 12594514 | 627 | ✅ KANITLANDI — yanlış makale (maya genomiği) |
| 10562534 | 889 | ✅ KANITLANDI — yanlış makale (sıtma ookineti) |
| 11440656 | 889 | ✅ KANITLANDI — yanlış makale (İspanyolca hipertansiyon olgu sunumu) |
| 15280384 | 889 | ✅ KANITLANDI — yanlış makale (MGP / BMP-2 / fetuin, vasküler düz kas) |
| 16836633 | 888 | ❌ ÇÜRÜTÜLEMEDİ — doğru makale (RA / RALDH3 / PNN); adversarial başarısız. 2 küçük künye pürüzü Fig-borcu olarak not edildi, kimliği bozmaz |

---

# BLOK 1 — PMID 12594514 (İddia 627'ye bağlı)

## KÜNYE
- **Başlık:** Yeast genome duplication was followed by asynchronous differentiation of duplicated genes.
- **Yazarlar / yıl / dergi:** Langkjaer RB, Cliften PF, Johnston M, Piskur J. / 2003 / Nature (medlineAbbreviation: Nature, volume 421, issue 6925, pages 848-852, dateOfPublication 2003 Feb)
- **DOI / PMID:** DOI 10.1038/nature01419 / PMID 12594514 (Europe PMC `id:12594514`, `source:MED`, `inEPMC:N`, `inPMC:N`)
- **Tam metne erişildi mi:** hayır (yalnızca Europe PMC core + abstract görüldü → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-153 T318-K5

## SINIFLANDIRMA
- **D kodu:** D0 (derleme/değil — bu blok için: obezite-mekanizma D1–D9 skalasına girmez; maya evrimsel genomiği, mekanizma verisi değildir) — GUIDELINE §3.1
- **E kodu:** E4 (insan maruziyetiyle karşılaştırılabilir doz yok) · **Gerekçe:** kullanılan doz = yok (genomik filogeni çalışması) ; insanda ölçülen aralık = yok ; oran = hesaplanamaz
- **İlgili katman(lar):** Yok (L1–L10'a girmez; maya genomu)
- **İlgili hipotez kartı/kartları:** Yok
- **Rakip model bağlantısı:** Yok

## TASARIM
- **Model sistemi:** Maya türleri (Saccharomyces cerevisiae ve akraba Kluyveromyces soyları); ortolog gen filogenisi. İnsan / kemirgen / hücre-kültürü metabolizma modeli değil.
- **n:** toplam ___ ; grup başına ___ ; **biyolojik replikat** ___ / teknik replikat ___ ← *Europe PMC core kaydında n bildirilmez; sayı uydurulmadı — Fig-borcu (tam metin gerekir, bu blok için gereksiz: kimlik zaten dışlandı)*
- **Süre:** belirtilmemiş (evrimsel zaman; deneysel maruziyet süresi yok)
- **Maruziyet / müdahale:** yok (gözlemsel filogenetik çıkarım; 4-HNE / UCP2 / K-ATP maruziyeti yok)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok
- **Randomizasyon:** yok / **Körleme:** yok
- **Birincil sonlanım (önceden belirlenmiş):** Europe PMC core kaydında registry/birincil sonlanım alanı yok
- **Ölçüm yöntemi:** gen ortolog filogenisi (abstract: "inferred phylogeny of each set of genes") — Oil Red O / qPCR / WB / Seahorse / solunum / elektrofizyoloji yok
- **Kayıt (registry) no ve protokol uyumu:** yok (K9 uygulanamaz)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (maya genomiği)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş (___ °C) — uygulanamaz
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — uygulanamaz

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — uygulanamaz
- [ ] Serum tipi/konsantrasyonu ___ — uygulanamaz
- [ ] O₂ gerilimi ___ % — uygulanamaz
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — uygulanamaz (4-HNE maruziyeti yok)
- [ ] Hücre hattı + pasaj no ___ — uygulanamaz
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (kimlik denetimi — sayısal sonlanım yok) | — | — | — | — | — | — (Fig-borcu; core kayıtta sayı yok, sayı uydurulmadı) |

- **Dağılım ölçüsü:** belirtilmemiş (core kayıtta SD/SEM/IQR yok)
- **Baz değer (baseline) ve mutlak ölçek:** yok (K8 uygulanamaz)
- **Doz–yanıt (K4):** kaç doz seviyesi ___ ; monotonik mi ___ ; eğrinin şekli ___ ← *yok; 4-HNE dozu bu makalede geçmez*
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü ___ ← *yok*
- **Etki büyüklüğü (standardize):** hesaplanamaz (veri yok)
- **Dropout / kayıp veri:** ___ % ; nasıl ele alınmış ___ ← *bildirilmedi*
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Bu PMID bir maya genom-duplikasyonu filogeni makalesidir; 4-HNE / UCP2 / POMC hakkında hiçbir şey göstermez.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** İddia 627'nin "0.1-3 µM işlevsel UCP2 sinyali vs >10 µM lizozomal hasar" rejim ayrımını desteklemez; desteklemeye aday bile değildir. MeSH terimleri: Gene Duplication, Genome Fungal, Evolution Molecular — 4-HNE / UCP2 / Hsp70 / POMC / K-ATP terimlerinden hiçbiri abstract, başlık ve MeSH'te geçmez.
- **Nedensellik etiketi (K6):** KORELE bile değil — ilgisiz alan · **Gerekçe:** organizma, molekül, yöntem, sonlanım dördü de farklı.
- **Ters nedensellik kontrolü (K7):** uygulanamaz (mekanizma çalışması değil)
- **İnsana çeviri mesafesi:** sonsuz — maya evrimsel genomiğinden hipotalamik 4-HNE biyofiziğine çeviri kurulamaz.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Gene duplications might have occurred as a single event, and [...] before the Saccharomyces and Kluyveromyces lineages diverged" (Europe PMC abstract, verbatim kısaltma). Yazarlar 4-HNE / UCP2 / POMC / Hsp70.1 hakkında hiçbir iddiada bulunmuyor.
- **Veriyle uyumlu mu:** evet (yazar iddiası kendi verisiyle uyumlu) / **ama iddia 627 metniyle uyumu:** hayır · **Fark nerede:** aşağıdaki 7 noktanın 7'si de eşleşmiyor (adversarial kanıt):
  1. Organizma: maya (S. cerevisiae / Kluyveromyces) vs iddia 627: izole mitokondri + nöronal hücre kültürü / POMC nöronu.
  2. Molekül: gen duplikasyonu vs 4-HNE / UCP2 / Hsp70.1.
  3. Yöntem: ortolog filogenisi vs mitokondriyal proton kaçağı / K-ATP elektrofizyolojisi / karbonilasyon.
  4. Yazarlar: Langkjaer RB et al. vs iddia 627'nin atıf bağlamında beklenen 4-HNE/UCP2 yazarları — çakışma yok.
  5. Dergi/yıl cilt uyuyor (Nature 2003) ama bu kimliği kurtarmaz; başlık atıf bağlamıyla tamamen ilgisiz (K12).
  6. MeSH: Fungal Genome / Gene Duplication vs iddia 627'nin gerektirdiği redoks / mitokondri / nöron terimleri — sıfır kesişim.
  7. DOI 10.1038/nature01419 bu başlığa bağlı; iddia 627 metnindeki hiçbir cümle bu başlıktan türetilemez.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Bu makale için değil, bu ATIF için: tamamen ilgisiz alandan atıf (DUZELTME-2026-10-25 §1'deki "tamamen ilgisiz alan" imzası). `pmid.ps1`'in yalnız "bulundu/bulunamadı" bakan kullanımı bunu temiz gösterir — başlık okunmadan yakalanamaz (aynı dosyada §1a uyarısı).
- **İstatistik sorunları:** yok (bu bloğun konusu kimlik; içerik istatistiği değerlendirilmedi — tam metin okunmadı).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** kayda geçirilmedi (kimlik denetiminde bakılmadı).
- **Tekrarlanabilirlik (K10):** uygulanamaz (iddia 627'yi destekleyen bağımsız tekrar bu PMID'den gelmedi).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (iddia 627'yi desteklemez)
- **Bu çalışmanın zayıflattığı iddia(lar):** iddia 627'nin mevcut `kanıtlı + D1/E2` derecesi (K12d gereği tavan D3/E3; `kanıtlı` statüsü VA-153 kapanana kadar askıda — DUZELTME §5 / veri-aciklari VA-153)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (bu makalenin referansları 4-HNE literatürü değil)
- **Açtığı veri açığı:** VA-153 (iddia 627'nin `12594514` yerine geçecek gerçek kaynağının belirlenmesi)

---

# BLOK 2 — PMID 16836633 (İddia 888'e bağlı — ADVERSARİAL BAŞARISIZ)

## KÜNYE
- **Başlık:** Retinoic acid delineates the topography of neuronal plasticity in postnatal cerebral cortex.
- **Yazarlar / yıl / dergi:** Wagner E, Luo T, Sakai Y, Parada LF, Dräger UC. / 2006 / The European journal of neuroscience (medlineAbbreviation: Eur J Neurosci, volume 24, issue 2, pages 329-340, dateOfPublication 2006 Jul)
- **DOI / PMID:** DOI 10.1111/j.1460-9568.2006.04934.x / PMID 16836633 (Europe PMC `source:MED`, `inEPMC:N`, `inPMC:N`)
- **Tam metne erişildi mi:** hayır (yalnızca Europe PMC core + abstract görüldü → kayıt **taslak**, iddia üretmez; aşağıdaki eşleşmeler abstract+düzeyindedir, Fig-borcu ayrıca not edildi)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-153 T318-K5

## SINIFLANDIRMA
- **D kodu:** D5 (in vivo hayvan, fizyolojik gözlem; NT-3 null mutant dahil) — iddia-defteri 888'deki D1/E2 etiketi bu blokta doğrulanmaz (tam metin + doz gerçekçiliği görülmedi); bu blok yalnız kimlik eşleşmesini saptar.
- **E kodu:** E4 (bu blokta doz/maruziyet oranı hesaplanmadı — core kayıtta doz yok; sayı uydurulmadı) · **Gerekçe:** kullanılan doz = ___ (bilinmiyor — Fig-borcu) ; insanda ölçülen aralık = ___ ; oran = hesaplanamaz
- **İlgili katman(lar):** L1/L2 (iddia 888'deki atıf; bu blokta bağımsız doğrulanmadı)
- **İlgili hipotez kartı/kartları:** —
- **Rakip model bağlantısı:** —

## TASARIM
- **Model sistemi:** Postnatal fare beyni (C57BL/6 arka plan çıkarımı yapılmadı — core kayıtta strain yazmaz; sayı uydurulmadı); nöronal NT-3 null mutantlar; RALDH3 immünohistokimya, WFA lektin (PNN), PSA-NCAM haritalama (abstract düzeyinde; n, kesit sayısı, antikor klonu core kayıtta yok).
- **n:** toplam ___ ; grup başına ___ ; **biyolojik replikat** ___ / teknik replikat ___ ← *core kayıtta n yok; sayı uydurulmadı — Fig-borcu*
- **Süre:** postnatal ilk hafta + yetişkinliğe uzanan topografi takibi (abstract: "first postnatal week ... up to adulthood") — gün/saat sayısı core kayıtta yok.
- **Maruziyet / müdahale:** endojen retinoik asit gradyanı (RALDH3 ekspresyon bölgesi) + NT-3 gen delesyonu (gelişimsel model); ekzojen RA dozu core kayıtta yok.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** normal korteks (RALDH3-dışı çevre korteks) + NT-3 wild-type; detay core kayıtta yok — Fig-borcu.
- **Randomizasyon:** belirtilmemiş · **Körleme:** belirtilmemiş
- **Birincil sonlanım (önceden belirlenmiş):** belirtilmemiş (registry yok)
- **Ölçüm yöntemi:** RALDH3 İHK, WFA lektin (PNN), PSA-NCAM, parvalbumin / nöroflaman / sitokrom oksidaz haritalama (abstract düzeyinde; klon/katalog core kayıtta yok)
- **Kayıt (registry) no ve protokol uyumu:** yok

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — bilinmiyor (Fig-borcu)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — bilinmiyor
- [ ] Sükroz/nişasta eşlenmiş — bilinmiyor
- [ ] Termonötralite belirtilmiş (___ °C) — bilinmiyor
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — bilinmiyor
- [ ] Barındırma (tekli/çoklu) belirtilmiş — bilinmiyor
- [ ] Her iki cinsiyet — bilinmiyor

Hücre çalışması ise (§3.4): uygulanamaz (in vivo beyin çalışması)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (kimlik denetimi — sayısal sonlanım core kayıtta yok) | — | — | — | — | — | — (Fig-borcu; sayı uydurulmadı) |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek:** yok (K8 — Fig-borcu)
- **Doz–yanıt (K4):** kaç doz seviyesi ___ ; monotonik mi ___ ; eğrinin şekli ___ ← *endojen gradyan; doz seviyesi core kayıtta yok*
- **Zaman seyri:** "ilk postnatal hafta içinde RALDH3 bölgesi medial limbik lobtan komşu neokortekse transloke olur" (abstract); gün/saat sayısı core kayıtta yok.
- **Etki büyüklüğü (standardize):** hesaplanamaz
- **Dropout / kayıp veri:** ___ % ; nasıl ele alınmış ___ ← *bildirilmedi*
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** figürler okunmadı — tamamı Fig-borcu.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor (abstract düzeyinde, Fig-borcu ile):** Yüksek RA aksiyonu bandı (RALDH3-pozitif) çevre kortekse göre gecikmiş matürasyon / artmış plastisite gösterir: parvalbumin, nöroflaman, sitokrom oksidaz ve PNN matürasyonunun baskılanması + embriyonik polisiyalize NCAM (PSA-NCAM) kalıcılığı. NT-3-nulllarda RALDH3 topografisi erken postnatal paternde takılı kalır ve belirteç topografisi de onu takip eder.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Hipotalamik arkuat PNN göstermiyor (çalışma serebral korteks + limbik sistem; iddia 888'deki "hipotalamus çıkarım" şerhi bu blokta da geçerli — abstract'ta hipotalamus/Arkuat/AgRP geçmez). Nedensellik ("RA frenler") abstract'ın dilidir; doz-yanıt ve müdahale (eksik RA / ek RA) core kayıtta yok — Fig-borcu.
- **Nedensellik etiketi (K6):** bu blokta etiketlenmedi (tam metin + sayı görülmedi) — iddia-defteri 888'deki `contributory` etiketi bu kayıtla doğrulanmadı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir (gelişimsel model) ___ ; ayrıştırıcı veri core kayıtta yok — Fig-borcu.
- **İnsana çeviri mesafesi:** fare postnatal korteksi → insan hipotalamusu; tür + bölge + gelişimsel-pencere farkı (mesafe sayısallaştırılmadı).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "The uneven retinoic acid distribution serves a role in patterning the maturation and to some extent function of the normal postnatal cerebral cortex." + RALDH3 bölgesinde PNN matürasyonunun baskılandığı ve PSA-NCAM'in korunduğu (abstract verbatim özet).
- **Veriyle uyumlu mu:** kısmen (abstract-içi tutarlılık; Fig-borcu ile) · **İddia 888 metniyle uyumu:** EVET — adversarial çürütme BAŞARISIZ. Eşleşme-kanıtları (her biri künye-kanıtlı):
  1. Başlık eşleşmesi: "Retinoic acid delineates the topography of neuronal plasticity in postnatal cerebral cortex" — iddia 888'in "RETİNOİK ASİT ... YAPISAL PLASTİSİTE KORİDORLARI" başlığıyla aynı mekanizma.
  2. Dergi/yıl: Eur J Neurosci 2006 (core: volume 24, 2006 Jul) — iddia 888'deki "Eur J Neurosci 2006;24" ile uyumlu.
  3. RALDH3 (Aldh1a3) + PNN matürasyon baskısı + PSA-NCAM kalıcılığı üçlüsü abstract'ta kelimesi kelimesine var; iddia 888 metni abstract'ın neredeyse çevirisidir.
  4. NT-3 null'da RALDH3 topografisinin yetişkinliğe kadar bozuk kalması — iddia 888'deki "Nöronal NT-3 eksikliğinde ... yetişkinliğe kadar bozulur" cümlesiyle birebir.
  5. Parvalbumin + nöroflaman + sitokrom oksidaz üçlüsü abstract'ta geçer; iddia 888 aynı üçlüyü sayar.
- **Künye pürüzleri (kimliği bozmayan, Fig-borcu olarak düşülen 2 nokta — eşleşme-varsayımı yazılmadı):**
  - (a) Sayfa aralığı: iddia 888 "329-338" yazar; Europe PMC core "329-340" verir. 2 sayfa fark — tam-metin sayfa borcu; hangisi doğru bu kayıtla hükme bağlanmadı.
  - (b) Yazar dizesi: iddia 888 "Wagner E, Maden M, McCaffery P et al." yazar; Europe PMC core authorString "Wagner E, Luo T, Sakai Y, Parada LF, Dräger UC." verir — Maden / McCaffery core authorString'de YOK. Kıdemli-yazar / atıf-kısaltması olasılığı tam-metin yazar listesi görülmeden hükme bağlanmadı — tam-metin yazar-borcu. Bu pürüz içerik eşleşmesini bozmaz, ama "Maden/McCaffery bu makalede var" hükmü bu kayıtla VERİLEMEDİ.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Gelişimsel NT-3 delesyon modeli (iddia 888'de zaten şerhli); bölge korteks/limbik, hipotalamus değil (iddia 888'de zaten şerhli). Bu blokta tam-metin kontrolü yapılmadığı için antikor klonu, körleme, n, cinsiyet bilinmiyor — Fig-borcu.
- **İstatistik sorunları:** core kayıtta test/p/n yok; değerlendirilmedi.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı.
- **Tekrarlanabilirlik (K10):** bu blokta aranmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** iddia 888'in çekirdek mekanizması (RA–RALDH3 / PNN baskısı / PSA-NCAM, kortekste) — abstract düzeyinde; Fig-borcu ile. NOT: destek "kimlik doğru" demektir, "sayılar doğru okunmuş" demek değildir (K12 uyarısı: pmid.ps1 başlık uyuyor diye içerik doğrulanmış sayılmaz).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (adversarial zayıflatma bulamadı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** tam-metin yazar listesi (Maden/McCaffery pürüzü) + sayfa-aralığı doğrulaması; WFA/PSA-NCAM figürleri (Fig-borcu)
- **Açtığı veri açığı:** yok (VA-153 bu PMID için kapanabilir; ancak sayfa/yazar pürüzleri tam-metinde kapatılmalı)

---

# BLOK 3 — PMID 10562534 (İddia 889'a bağlı, 3 yanlıştan 1.si)

## KÜNYE
- **Başlık:** CTRP is essential for mosquito infection by malaria ookinetes.
- **Yazarlar / yıl / dergi:** Dessens JT, Beetsma AL, Dimopoulos G, Wengelnik K, Crisanti A, Kafatos FC, Sinden RE. / 1999 / The EMBO journal (medlineAbbreviation: EMBO J, volume 18, issue 22, pages 6221-6227, dateOfPublication 1999 Nov)
- **DOI / PMID:** DOI 10.1093/emboj/18.22.6221 / PMID 10562534 (Europe PMC `source:MED`, `PMCID:PMC1171685`, `inEPMC:Y`)
- **Tam metne erişildi mi:** hayır (yalnızca Europe PMC core + abstract görüldü → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-153 T318-K5

## SINIFLANDIRMA
- **D kodu:** D0 (bu blok için: Plasmodium–sivrisinek enfeksiyon biyolojisi; obezite-mekanizma D1–D9 skalasına girmez) — GUIDELINE §3.1
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = yok (gen delesyonu, ookinet motilitesi) ; insanda ölçülen aralık = yok ; oran = hesaplanamaz
- **İlgili katman(lar):** Yok (L1–L10'a girmez; parazit-vektör etkileşimi)
- **İlgili hipotez kartı/kartları:** Yok
- **Rakip model bağlantısı:** Yok

## TASARIM
- **Model sistemi:** Kemirgen sıtma paraziti Plasmodium berghei ookineti + Anopheles sivrisineği orta-bağırsağı; transgenik CTRP-delesyon parazitleri.
- **n:** toplam ___ ; grup başına ___ ; **biyolojik replikat** ___ / teknik replikat ___ ← *core kayıtta n yok; sayı uydurulmadı — Fig-borcu (gerekmez: kimlik dışlandı)*
- **Süre:** belirtilmemiş (core kayıtta yok)
- **Maruziyet / müdahale:** CTRP geni delesyonu (mikronem proteini); retinoik asit / ADAMTS / MMP / TIMP-3 maruziyeti yok.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** wild-type ookinet (çıkarım; core kayıtta detay yok)
- **Randomizasyon:** belirtilmemiş · **Körleme:** belirtilmemiş
- **Birincil sonlanım (önceden belirlenmiş):** ookinet enfektivitesi / oosist gelişimi (abstract); registry yok.
- **Ölçüm yöntemi:** ookinet motilitesi, orta-bağırsak epiteli invazyonu, oosist gelişimi, sivrisinek immün yanıtı (abstract); neoepitop antikoru / zimmografi / rekombinant TIMP-3 bağlanma deneyi yok.
- **Kayıt (registry) no ve protokol uyumu:** yok

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (parazit-vektör sistemi; diyet/termonötralite soruları geçersiz)
Hücre çalışması ise (§3.4): uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (kimlik denetimi — sayısal sonlanım yok) | — | — | — | — | — | — (Fig-borcu; sayı uydurulmadı) |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek:** yok
- **Doz–yanıt (K4):** kaç doz seviyesi ___ ; monotonik mi ___ ; eğrinin şekli ___ ← *yok*
- **Zaman seyri:** ___ ← *yok*
- **Etki büyüklüğü (standardize):** hesaplanamaz
- **Dropout / kayıp veri:** ___ ← *bildirilmedi*
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** CTRP-delesyonlu ookinetler orta-bağırsak epiteline invaze olamaz, sivrisinek immün yanıtını tetiklemez ve oosiste gelişemez (abstract).
- **Ne göstermiyor:** Retinoik asit, ADAMTS-4/5/9, MMP-13/2/9, agrekan kesimi (Glu373-Ala374 / Asn341-Phe342), kondroitin sülfat, TIMP-3, kıkırdak/kondrosit hakkında hiçbir şey göstermiyor. Başlık, abstract, MeSH (Plasmodium berghei, Anopheles, Protozoan Proteins) ve kimyasal listesinde bu terimlerden hiçbiri geçmez.
- **Nedensellik etiketi (K6):** ilgisiz alan — etiketlenemez · **Gerekçe:** iddia 889'un gerektirdiği molekül/hücre/doku üçlüsüyle kesişim sıfır.
- **Ters nedensellik kontrolü (K7):** uygulanamaz
- **İnsana çeviri mesafesi:** kurulamaz (vektör-parazit sistemi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "CTRP is the first molecule shown to be essential for ookinete infectivity and, consequently, mosquito transmission of malaria." Yazarlar RA / matriks / agrekan hakkında iddiada bulunmuyor.
- **Veriyle uyumlu mu:** evet (kendi alanı içinde) / **ama iddia 889 metniyle uyumu:** hayır · **Fark nerede (6 nokta):**
  1. Patojen-vektör (Plasmodium / Anopheles) vs bağ dokusu/kıkırdak matriksi.
  2. Molekül CTRP (sirkumsporozoit- ve TRAP-ilişkili protein) vs ADAMTS / MMP / TIMP-3 — çakışma yok.
  3. Yazarlar Dessens JT et al. vs iddia 889'un beklediği Flannery / Bluteau / Kashiwagi ekseni — çakışma yok.
  4. Dergi EMBO J 1999 vs kıkırdak/matris dergileri — bağlam uyumsuz.
  5. Yöntem ookinet motilite/invazyon vs neoepitop antikoru / zimmografi / GAG-bağlanma — iddia 889'un kanıt hücresindeki hiçbir yöntem bu makalede yok.
  6. Yıl 1999, Flannery 1999 ile yıl çakışır ama bu kimliği kurtarmaz (yıl eşleşmesi içerik eşleşmesi değildir).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Atıf düzeyinde: tamamen ilgisiz alan ("sıtma ookineti" imzası, DUZELTME §1).
- **İstatistik sorunları:** değerlendirilmedi (tam metin okunmadı).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı.
- **Tekrarlanabilirlik (K10):** uygulanamaz.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (iddia 889'u desteklemez)
- **Bu çalışmanın zayıflattığı iddia(lar):** iddia 889'un `kanıtlı + D1/E2` derecesi (üç yanlıştan biri; K12d tavan D3/E3)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok
- **Açtığı veri açığı:** VA-153 (Flannery 1999'un gerçek kimliği)

---

# BLOK 4 — PMID 11440656 (İddia 889'a bağlı, 3 yanlıştan 2.si)

## KÜNYE
- **Başlık:** [Secondary arterial hypertension in asymptomatic young man].
- **Yazarlar / yıl / dergi:** Ayuso Jiménez P, Fouz López C, Panadero Carlavilla F, Villa Poza C. / 2001 / Atencion primaria (medlineAbbreviation: Aten Primaria, volume 28, issue 2, pages 144-145, dateOfPublication 2001 Jun)
- **DOI / PMID:** DOI 10.1016/s0212-6567(01)78918-4 / PMID 11440656 (Europe PMC `source:MED`, `PMCID:PMC7677947`, `language:spa`, `pubType: Letter + Case Reports`)
- **Tam metne erişildi mi:** hayır (yalnızca Europe PMC core görüldü; abstract alanı core kayıtta yok → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-153 T318-K5

## SINIFLANDIRMA
- **D kodu:** D0 (olgu sunumu / mektup; mekanizma verisi değil; üstelik konu hipertansiyon) — GUIDELINE §3.1
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = yok ; insanda ölçülen aralık = yok ; oran = hesaplanamaz
- **İlgili katman(lar):** Yok
- **İlgili hipotez kartı/kartları:** Yok
- **Rakip model bağlantısı:** Yok

## TASARIM
- **Model sistemi:** Adölesan erkek, sekonder arteriyel hipertansiyon olgu sunumu (MeSH: Humans, Hypertension/diagnosis/etiology, Adolescent, Male). Kıkırdak / kondrosit / fibroblast / matriks modeli değil.
- **n:** toplam ___ (olgu sunumu; n=1 çıkarımı core kayıtta doğrulanmadı — sayı uydurulmadı, Fig-borcu) ; grup başına ___ ; **biyolojik replikat** ___ / teknik replikat ___
- **Süre:** belirtilmemiş
- **Maruziyet / müdahale:** yok (retinoik asit maruziyeti core kayıtta geçmez)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok
- **Randomizasyon:** yok · **Körleme:** yok
- **Birincil sonlanım (önceden belirlenmiş):** yok (registry yok)
- **Ölçüm yöntemi:** core kayıtta yöntem yok; zimmografi / neoepitop / rekombinant bağlanma yok.
- **Kayıt (registry) no ve protokol uyumu:** yok

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz
Hücre çalışması ise (§3.4): uygulanamaz (insan olgu sunumu; besiyeri/serum/O₂ soruları geçersiz)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (kimlik denetimi — sayısal sonlanım yok; core kayıtta abstract bile yok) | — | — | — | — | — | — (Fig-borcu; sayı uydurulmadı) |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek:** yok
- **Doz–yanıt (K4):** ___ ← *yok*
- **Zaman seyri:** ___ ← *yok*
- **Etki büyüklüğü (standardize):** hesaplanamaz
- **Dropout / kayıp veri:** ___ ← *bildirilmedi*
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Başlık + MeSH + yayın tipine göre sekonder hipertansiyonlu asemptomatik genç erkek olgusu (İspanyolca mektup/olgu). RA / ADAMTS / MMP / agrekan / TIMP-3 hakkında core kayıtta hiçbir sinyal yok.
- **Ne göstermiyor:** İddia 889'un tamamını göstermiyor: agrekanaz aktivasyonu, MMP transkripsiyonu, Glu373-Ala374 kesimi, CS-GAG tüketimi, TIMP-3 freni — hiçbiri başlık/MeSH/dergi/yazar/yayın-tipinde yok.
- **Nedensellik etiketi (K6):** ilgisiz alan — etiketlenemez.
- **Ters nedensellik kontrolü (K7):** uygulanamaz
- **İnsana çeviri mesafesi:** kurulamaz.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** core kayıtta abstract alanı yok; başlıktan öte yazar iddiası bu kayıtla verilemedi (sayı uydurulmadı).
- **Veriyle uyumlu mu:** değerlendirilemedi (tam metin yok) / **ama iddia 889 metniyle uyumu:** hayır · **Fark nerede (6 nokta):**
  1. Dil: İspanyolca (spa) vs iddia 889'un dayandığı İngilizce kıkırdak literatürü.
  2. Yayın tipi: Letter + Case Reports vs orijinal matriks-biyokimya makalesi.
  3. Konu: sekonder hipertansiyon / adölesan erkek vs RA-kıkırdak katabolizması.
  4. Yazarlar: Ayuso Jiménez P et al. (birinci-basamak dergisi) vs Bluteau 2001 beklentisi — çakışma yok.
  5. Dergi: Aten Primaria 2001;28(2):144-145 (2 sayfalık mektup) vs kondrosit/matris çalışması beklentisi — sayfa hacmi bile uyumsuz.
  6. Yöntem: core kayıtta yöntem yok; iddia 889'un kanıt hücresindeki dört yöntemden (neoepitop, zimmografi, rekombinant bağlanma, kondrosit kültürü) hiçbiri bu kayda atfedilemez.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Atıf düzeyinde: tamamen ilgisiz alan + yanlış yayın tipi ("İspanyolca hipertansiyon olgu sunumu" imzası).
- **İstatistik sorunları:** değerlendirilmedi.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı.
- **Tekrarlanabilirlik (K10):** uygulanamaz.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (iddia 889'u desteklemez)
- **Bu çalışmanın zayıflattığı iddia(lar):** iddia 889'un `kanıtlı + D1/E2` derecesi (üç yanlıştan biri)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok
- **Açtığı veri açığı:** VA-153 (Bluteau 2001'in gerçek kimliği)

---

# BLOK 5 — PMID 15280384 (İddia 889'a bağlı, 3 yanlıştan 3.sü — TIMP-3 cümlesi)

## KÜNYE
- **Başlık:** Processing and transport of matrix gamma-carboxyglutamic acid protein and bone morphogenetic protein-2 in cultured human vascular smooth muscle cells: evidence for an uptake mechanism for serum fetuin.
- **Yazarlar / yıl / dergi:** Wajih N, Borras T, Xue W, Hutson SM, Wallin R. / 2004 / The Journal of biological chemistry (medlineAbbreviation: J Biol Chem, volume 279, issue 41, pages 43052-43060, dateOfPublication 2004 Oct)
- **DOI / PMID:** DOI 10.1074/jbc.M407180200 / PMID 15280384 (Europe PMC `source:MED`, `inEPMC:N`, `inPMC:N`)
- **Tam metne erişildi mi:** hayır (yalnıza Europe PMC core + abstract görüldü → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-153 T318-K5

## SINIFLANDIRMA
- **D kodu:** D8 (immortalize-değil ama kültürlenmiş insan vasküler düz kas hücresi; in vitro matriks işlenmesi) — ancak iddia 889'un bağlamında (RA / TIMP-3-GAG freni) D-değeri taşınamaz; bu blok yalnız kimlik saptar.
- **E kodu:** E4 (bu blokta doz oranı hesaplanmadı) · **Gerekçe:** kullanılan doz = adenovirüs MGP konstruktu (fizyolojik RA dozu değil) ; insanda ölçülen aralık = ___ ; oran = hesaplanamaz
- **İlgili katman(lar):** Yok (iddia 889'un L1/L2 atfı bu makaleyle kurulamaz)
- **İlgili hipotez kartı/kartları:** Yok
- **Rakip model bağlantısı:** Yok

## TASARIM
- **Model sistemi:** Kültürlenmiş insan vasküler düz kas hücresi (VSMC); adenovirüsle MGP konstruktu (non-karboksile + gama-karboksile MGP); Golgi kazein kinaz fosforilasyonu; fetuin alımı.
- **n:** toplam ___ ; grup başına ___ ; **biyolojik replikat** ___ / teknik replikat ___ ← *core kayıtta n yok; sayı uydurulmadı — Fig-borcu*
- **Süre:** belirtilmemiş (core kayıtta yok; elektronik yayın 2004-07-27)
- **Maruziyet / müdahale:** MGP adenovirüsü + fetuin; retinoik asit / ADAMTS / MMP / TIMP-3 maruziyeti abstract + MeSH + kimyasal listesinde geçmez.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** core kayıtta detay yok — Fig-borcu.
- **Randomizasyon:** belirtilmemiş · **Körleme:** belirtilmemiş
- **Birincil sonlanım (önceden belirlenmiş):** MGP işlemesi/taşınması + BMP-2 bağlanması + fetuin alımı (abstract); registry yok.
- **Ölçüm yöntemi:** diferansiyel santrifüj (sitozolik/mikrozomal fraksiyon), Western, immünohistokimya, immünopresipitasyon, konfokal mikroskopi, kütle spektrometresi (MeSH + abstract); zimmografi / neoepitop antikoru / rekombinant TIMP-3-GAG bağlanma deneyi yok.
- **Kayıt (registry) no ve protokol uyumu:** yok

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan VSMC kültürü)

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — bilinmiyor (Fig-borcu)
- [ ] Serum tipi/konsantrasyonu ___ — bilinmiyor (serumsuz kültür + fetuin alımı geçer; detay Fig-borcu)
- [ ] O₂ gerilimi ___ % — bilinmiyor
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — uygulanamaz (lipid maruziyeti yok)
- [ ] Hücre hattı + pasaj no ___ — birincil-benzeri kültürlenmiş VSMC; pasaj core kayıtta yok
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — fraksiyonlama + transport; ancak RA/TIMP-3 işlevi yok

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (kimlik denetimi — sayısal sonlanım core kayıtta yok) | — | — | — | — | — | — (Fig-borcu; sayı uydurulmadı) |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek:** yok
- **Doz–yanıt (K4):** ___ ← *yok*
- **Zaman seyri:** ___ ← *yok*
- **Etki büyüklüğü (standardize):** hesaplanamaz
- **Dropout / kayıp veri:** ___ ← *bildirilmedi*
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor (abstract düzeyinde):** MGP'nin Golgi kazein kinazla Ser-fosforilasyonu farklı transport yollarını belirler; VSMC'lerde fetuin için reseptör-aracılı alım kanıtı; fetuin anti-MGP antikorlarıyla tanınır ama kütle spektrometresinde MGP içermez.
- **Ne göstermiyor:** Retinoik asit, ADAMTS, MMP, agrekan, kondroitin sülfat, TIMP-3, C4S/C6S-GAG bağlanması hakkında hiçbir şey göstermiyor. "Matrix" sözcüğü başlıkta geçer (matrix Gla protein) ama bu, iddia 889'un "ekstrasellüler matriks turnover" kavramıyla aynı mekanizma değildir — sözcük çakışması içerik eşleşmesi değildir. Abstract + MeSH + kimyasal listesinde RA / ADAMTS / MMP / TIMP-3 / agrekan / kondroitin terimlerinden hiçbiri geçmez.
- **Nedensellik etiketi (K6):** ilgisiz alan (TIMP-3 freni için) — etiketlenemez.
- **Ters nedensellik kontrolü (K7):** uygulanamaz
- **İnsana çeviri mesafesi:** kurulamaz (bu iddia için).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Fetuin uptake and secretion by proliferating and differentiating cells at sites of calcification in the arterial wall may represent an additional protective mechanism against arterial calcification." Yazarlar RA / TIMP-3 / agrekan hakkında iddiada bulunmuyor.
- **Veriyle uyumlu mu:** evet (kendi alanı içinde) / **ama iddia 889'un TIMP-3 cümlesiyle uyumu:** hayır · **Fark nerede (6 nokta):**
  1. Protein: MGP / BMP-2 / fetuin vs TIMP-3 / ADAMTS / MMP — çakışma yok.
  2. Hücre/doku: vasküler düz kas vs kıkırdak/kondrosit/fibroblast matriksi.
  3. Mekanizma: gama-karboksilasyon + Golgi fosforilasyonu + fetuin alımı vs sülfatlı GAG'a TIMP-3 bağlanması + RA-aracılı agrekan kesimi.
  4. Yazarlar: Wajih N et al. vs Kashiwagi 2004 beklentisi — çakışma yok (yıl 2004 çakışır ama içerik çakışmaz).
  5. Yöntem: fraksiyonlama / Western / MS vs zimmografi / neoepitop / rekombinant TIMP-3 bağlanma — iddia 889'un kanıt hücresindeki hiçbir yöntem yok.
  6. Dergi: J Biol Chem 2004;279(41):43052-43060 — künye gerçek, ama atıf bağlamı (TIMP-3'ün sülfatlı matrikse bağlanarak RA-aracılı yıkımı frenlemesi) bu makalede yok.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Atıf düzeyinde: kısmi-sözcük tuzağı ("matrix" var diye matriks-mekanizma sanma) + tamamen ilgisiz alan ("matriks Gla/BMP-2/fetuin" imzası).
- **İstatistik sorunları:** değerlendirilmedi.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı (core kayıtta NIH grantleri görünür ama kimlik hükmünü etkilemez).
- **Tekrarlanabilirlik (K10):** uygulanamaz.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (iddia 889'un TIMP-3 cümlesini desteklemez)
- **Bu çalışmanın zayıflattığı iddia(lar):** iddia 889'un `kanıtlı + D1/E2` derecesi (üç yanlıştan biri; TIMP-3 ayağı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok
- **Açtığı veri açığı:** VA-153 (Kashiwagi 2004'ün gerçek kimliği; ayrıca Flannery/Bluteau kimlikleri Blok 3–4'e bağlı)

---

# GENEL SONUÇ (VA-153'e işlenecek)

- **Adversarial 4/5 başarılı:** PMID 12594514, 10562534, 11440656, 15280384 Europe PMC EXT_ID ile tek tek çözümlendi; dördü de başlık+yazar+dergi+yıl+MeSH düzeyinde bağlı iddia metniyle sıfır kesişim gösteriyor. Bu dördü için "yanlış makale" hükmü künye-kanıtlıdır.
- **Adversarial 1/5 başarısız:** PMID 16836633 içerik düzeyinde iddia 888 ile eşleşiyor (RALDH3/PNN/PSA-NCAM/NT-3 dörtlüsü abstract'ta var). Bu PMID için "yanlış makale" hükmü VERİLEMEDİ. 2 künye pürüzü (sayfa 329-338 vs 329-340; yazar dizesinde Maden/McCaffery yokluğu) tam-metin borcu olarak düşüldü; kimliği bozmaz.
- **K12d sonucu:** iddia 627 ve 889 `kanıtlı + D1/E2` olarak kalamaz; tavan D3/E3, statü VA-153 kapanana kadar askıda (DUZELTME-2026-10-25 §5 ile tutarlı).
- **K12g sonucu:** Flannery 1999 / Bluteau 2001 / Kashiwagi 2004 için "makale yok" hükmü BU KAYITLA VERİLMEDİ — yalnız kimliklendirici nitelikler (yazar+konu+yıl) Europe PMC'de tek tek denenmedi; VA-153'teki yazar-eksenli arama (`AUTH:"Flannery CR"` + `AUTH:"Kashiwagi M"` + konu anahtarı) hâlâ borç.
- **Bu kaydın statüsü:** 5 blok da tam-metinsiz → tamamı **taslak**, iddia üretmez (şablon K1 kuralı). Bu dosya bulgu yönünü değil, yalnız kimliği denetler.
