# VA-175 — Kesintisiz Ad36-obezite seroprevalans zaman serisi avı (T417)

> Av kaydı — tekil çalışma kaydı değil; sorguya uyan **kesintisiz seri** arandı, bulunamadı.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` · Kural K1 uyarınca VERİ bölümü sayılarla dolu.
> **abstract-hüküm yasak:** tam metne erişilmedi → kayıt **TASLAK**, iddia üretmez; tavan **D4/E3**.

---

## KÜNYE
- **Başlık:** VA-175 seri avı — Ad-36 seroprevalans × obezite/BMI zaman serisi (Europe PMC + web)
- **Yazarlar / yıl / dergi:** — (av kaydı; aday çalışmalar aşağıda listeli)
- **DOI / PMID:** — (aday PMID'ler: 23160725 · 26428735 · 40701399 · 20010727 · 19901952 · 32593301)
- **Tam metne erişildi mi:** hayır (yalnızca Europe PMC core kayıt/abstract → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T417 avı · damga: 2026-11-06

## SINIFLANDIRMA
- **D kodu:** D4 (tavan — abstract düzeyi; tam metin yok) / D0 değil
- **E kodu:** E3 (tavan — maruziyet dozu/zamanlaması insanda ölçülmedi, yalnızca seroloji) · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat (doldurulamaz — tam metin yok)
- **İlgili katman(lar):** L-tanımsız (seri yok; adaylar L-insan epidemiyolojisi olurdu)
- **İlgili hipotez kartı/kartları:** — (ledger/sentez yasak → kart bağlantısı kurulmadı)
- **Rakip model bağlantısı:** — (sentez yasak → model hükmü yok)

## TASARIM (av tasarımı)
- **Model sistemi:** insan popülasyonları; Ad36 seroprevalansının yıllara göre kesintisiz serisi + obezite/BMI kırılımı arayan literatür taraması
- **n:** toplam ___ ; grup başına ___ ; **biyolojik replikat** ___ / teknik replikat ___ (geçerli değil — seri yok)
- **Süre:** hedef: ≥3 zaman noktalı kesintisiz seri (aynı popülasyon/yöntem); bulunan: 0
- **Maruziyet / müdahale:** doğal Ad36 enfeksiyonu (seroloji: serum nötralizasyon / multiplex seroloji)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** — (seri yok)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __
- **Birincil sonlanım (önceden belirlenmiş):** yıllara göre Ad36 seroprevalansı (obezite/BMI kırılımlı), figür düzeyi
- **Ölçüm yöntemi:** hedef seride serum nötralizasyon veya eşdeğer kantitatif seroloji; adaylarda: serum nötralizasyon (20010727, 19901952), constant virus-decreasing serum metodu (26428735), multiplex seroloji (40701399)
- **Kayıt (registry) no ve protokol uyumu:** — (gözlemsel tarama; K9 geçersiz)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): (geçerli değil — insan seroepidemiyolojisi avı)
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş
- [ ] Sükroz/nişasta eşlenmiş
- [ ] Termonötralite belirtilmiş (___ °C)
- [ ] Işık döngüsü / besleme zamanı belirtilmiş
- [ ] Barındırma (tekli/çoklu) belirtilmiş
- [ ] Her iki cinsiyet

Hücre çalışması ise (§3.4): (geçerli değil)
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM
- [ ] Serum tipi/konsantrasyonu ___
- [ ] O₂ gerilimi ___ %
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı
- [ ] Hücre hattı + pasaj no ___
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil)

## ARAMA KAYDI ⟵ *bu avın parçası*
- **Damga:** 2026-11-06
- **Sorgu (Europe PMC REST, resultType=core):**
  1. `TITLE_ABS:(adenovirus OR Ad-36 OR Ad36) AND TITLE_ABS:(trend OR seroprevalence OR prevalence) AND TITLE_ABS:(obesity OR BMI)` → **hitCount = 74** (ilk 25 çekildi; başlıkların çoğu sorgu OR-gevşekliğinden yanlış-pozitif)
  2. `TITLE_ABS:("adenovirus 36" OR Ad36 OR "Ad-36") AND (obesity OR BMI)` → **hitCount = 186** (ilk 100 başlık tarandı)
  3. Aday abstract çekme: `EXT_ID:23160725 OR EXT_ID:26428735 OR EXT_ID:40701399 OR EXT_ID:20010727 OR EXT_ID:19901952 OR EXT_ID:32593301` → 6/6 abstract okundu (yalnızca abstract)
- **Web araması:** denendi (Ad36 seroprevalence trend obesity time series; Ad-36 seroprevalence obesity BMI trend 2020 2024) → sağlayıcı kotası doldu (402), sonuç alınamadı; Europe PMC avı esas alındı
- **Figür düzeyi:** tam metin/figür açılmadı → figür düzeyi veri YOK (tavan D4/E3)
- **Sonuç:** kesintisiz seri **YOK** (aşağıya yokluk + aleyhte veri işlendi)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Av-1 hit sayısı (dar sorgu) | — | 74 kayıt | — | — | — | Europe PMC REST 2026-11-06 |
| Av-2 hit sayısı (geniş Ad36+obezite) | — | 186 kayıt | — | — | — | Europe PMC REST 2026-11-06 |
| Kesintisiz seri (≥3 zaman noktalı, aynı popülasyon/yöntem, BMI kırılımlı) | 0 | 0 | 0 | — | — | bu av (yokluk) |
| Vander Wal 2013: bazal Ad36 seropozitiflik, n=1400 Hispanik erişkin | seronegatif %85.5 | seropozitif %14.5 | — | — | — | abstract PMID:23160725 |
| Vander Wal 2013 izlem | ~10 yıl sonra tek izlem (adipozite/glisemi; seroloji tekrarı YOK) | — | — | — | çoklu test karşısında farklar mütevazı (yazar ifadesi) | abstract PMID:23160725 |
| Kim 2015 tracking: n=79 Koreli adölesan erkek, izlem | 1 yıl (tek bazal seroloji; seri seroprevalans YOK) | — | — | — | — | abstract PMID:26428735 |
| Karachaliou 2025: 3 Avrupa doğum kohortu, 2213 anne-çocuk çifti, 5036 kan örneği | multiplex seroloji (Adv-36 dahil) | obezite = çocuk seroprevalansıyla ilişkili kovaryat (yıl-yıl Adv-36 serisi RAPORLANMADI) | — | — | — | abstract PMID:40701399 |
| Goossens 2011 (ALEYHTE): Hollanda/Belçika n=509 serum + 31 visseral yağ PCR | genel seroprevalans %5.5 (yaşla artar) | seropozitif vs seronegatif BMI farkı YOK; yağ dokusunda adenoviral DNA YOK (PCR) | 0 | — | anlamlı değil | abstract PMID:20010727 |
| Broderick 2010 (ALEYHTE): ABD askeri personel 150 obez + 150 zayıf | obez seropozitif %34 | zayıf seropozitif %39 | −5 puan (obez aleyhine değil) | — | anlamlı fark YOK | abstract PMID:19901952 |
| Tarazona-Hayakawa 2020 (NFNS): 91 çocuk (normal 33 / fazla kilolu 33 / obez 25) | 25(OH)D: normal 31.0±16.4 / fazla 22.5±10.5 / obez 21.9±9.8 nmol/L, p=0.004 | anti-ADV36-Ab artışı kilo artışıyla OR 8.5 (p=0.029); D vitamini modele girince anlamlılık KAYBOLDU (OR 0.95, p=0.012) | — | — | yukarıda | abstract PMID:32593301 |

- **Dağılım ölçüsü:** belirtilmemiş (abstract düzeyi; 25(OH)D satırı ort ± SD görünümünde, doğrulanmadı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) — seri olmadığı için baz/yıl ölçeği YOK
- **Doz–yanıt (K4):** kaç doz seviyesi ___ ; monotonik mi ___ ; eğrinin şekli ___ (geçerli değil — seroloji var/yok ikili)
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü ___ (kesintisiz seroprevalans zaman noktası YOK; en uzun izlem Vander Wal ~10 yıl tek-izlem)
- **Etki büyüklüğü (standardize):** hesaplanmadı (tam metin yok; abstract-hüküm yasak)
- **Dropout / kayıp veri:** ___ % ; nasıl ele alınmış (ITT / per-protocol) (abstractlarda bildirilmedi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (figür açılmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — abstract tavanı, iddia değil)
- **Ne gösteriyor:** 2026-11-06 damgalı Europe PMC avında (74 + 186 hit) BMI/obezite kırılımlı **kesintisiz Ad36 seroprevalans serisi bulunamadı**. En yakın adaylar boyuna adipozite izlemleridir (Vander Wal ~10 yıl; Kim 1 yıl), ancak ikisinde de seroloji tektir — seroprevalans zaman serisi değildir. Üç-Avrupa-kohortu çalışması multiplex seroloji içerir ama yıl-yıl Adv-36 serisi raporlamaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** boyuna adipozite farkı ≠ seroprevalans trendi; meta-analiz havuz OR'u ≠ zaman serisi; tek-kesit seropozitif/obez karşılaştırması ≠ kesintisizlik. Bu av hiçbiri için seri hükmü vermez.
- **Nedensellik etiketi (K6):** KORELE tavanında bile DEĞİL — seri yok; etiket VERİLEMEZ (taslak). **Gerekçe:** tam metin yok, seri yok.
- **Ters nedensellik kontrolü (K7):** uygulanabilir ___ ; ayrıştırıcı veri var mı ___ (seri yokluğunda boş)
- **İnsana çeviri mesafesi:** (geçerli değil — seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** (tam metin okunmadı; abstract iddiaları hüküm doğurmaz — aşağıdakiler yalnızca yazar cümlelerinin kaydıdır, D4/E3 tavanını aşmaz)
  - Vander Wal 2013: "Ad36 insan adipozitesini artırır ve glisemik kontrol kötüleşmesini hafifletir" olasılığını güçlendirdiği iddiası.
  - Kim 2015: "Ad36 enfeksiyonu deneyimi adölesanların gelecekteki yağ kazanımını etkileyebilir" iddiası.
  - Goossens 2011: "Ad36 Batı Avrupa'da BMI artışının doğrudan nedeni olarak rol oynamaz" iddiası (Batı Avrupa popülasyonu).
  - Broderick 2010: obezite ile Ad36 ilişkisi YOK iddiası (aktif görevli askeri popülasyon).
  - Tarazona-Hayakawa 2020: "ADV36-lipogenez D vitamini eksikliği aracılığıyla olabilir" önerisi.
- **Veriyle uyumlu mu:** değerlendirilemez (tam metin yok) · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (bu av düzeyinde) web araması kota (402) nedeniyle yapılamadı — av Europe PMC'ye dayalı; OR-gevşek sorgu ilk sayfada yanlış-pozitif üretti (örn. Alzheimer malnütrisyon derlemesi, köpek/horse çalışmaları); seroloji yöntemleri adaylar arası farklı (nötralizasyon vs multiplex) → yöntemler arası seri birleştirilemez; tam metin/figür açılmadı.
- **İstatistik sorunları:** (çoklu karşılaştırma, n<5, alt grup, uygunsuz test, grafiklerde eksik dağılım) — figür düzeyi açılmadığı için denetlenemedi; Vander Wal abstractı kendisi "çoklu test karşısında farklar mütevazı" uyarısı verir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı (abstract düzeyi).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı ___ ; etki büyüklüğü tekrarda ___ (seri yok; meta-analizler 2012/2014/2015-güncelleme/2022 mevcut ama bu avda açılmadı — aday okuma listesinde)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (taslak; ledger/sentez yasak → iddia-defteri satır no VERİLMEDİ)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (aynı gerekçe; aleyhte abstract verisi yukarıda VERİ'de duruyor, hükme dönüştürülmedi)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Vander Wal vd. 2013, Diabetes Care 36:701–707, DOI:10.2337/dc12-1089, PMID:23160725 (tam metin + Fig: 10-yıllık adipozite/glisemi eğrileri)
  - Kim vd. 2015, J Microbiol Biotechnol 25:2169–2172, DOI:10.4014/jmb.1509.09003, PMID:26428735 (tam metin)
  - Karachaliou vd. 2025, Int J Infect Dis 159:107994, DOI:10.1016/j.ijid.2025.107994, PMID:40701399 (tam metin + supplement: Adv-36 kohort/yıl kırılımı var mı bak)
  - Goossens vd. 2011, Obesity 19:220–221, DOI:10.1038/oby.2009.452, PMID:20010727 (tam metin — Avrupa aleyhte veri)
  - Broderick vd. 2010, Int J Obes 34:302–308, DOI:10.1038/ijo.2009.224, PMID:19901952 (tam metin — aleyhte veri)
  - Marjani vd. 2022 güncelleme meta-analizi, DOI:10.1002/rmv.2255, PMID:34028108 + da Silva Fernandes 2021 sistematik derleme PMID:33753885 (yayın-yılı meta-regresyonu seri yerine geçer mi bak — geçmezse yokluk pekişir)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — YAZILMADI, yasak) Av notu: BMI kırılımlı kesintisiz Ad36 seroprevalans serisi açık veri açığı adayıdır; ledger'a işlenmedi.
