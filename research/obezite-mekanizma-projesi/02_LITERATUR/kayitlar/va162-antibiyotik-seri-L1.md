# ÇALIŞMA KAYDI — Klein 2018, 76-ülke 2000–2015 antibiyotik tüketim serisi (DDD)

> T453 VA-162: `antibiotic consumption time series country DDD (WHO OR ECDC) trend 1976-2020` tek-arama dizesi.
> Kural K1 gereği: aşağıdaki VERİ sayıları Fig/Tab/tam-metin-gövdeden gelir; yazar cümleleri yalnızca YAZAR İDDİASI'ndadır.

---

## KÜNYE
- **Başlık:** Global increase and geographic convergence in antibiotic consumption between 2000 and 2015
- **Yazarlar / yıl / dergi:** Klein EY, Van Boeckel TP, Martinez EM, Pant S, Gandra S, Levin SA, Goossens H, Laxminarayan R / 2018 / Proc Natl Acad Sci USA 115(15):E3463–E3470
- **DOI / PMID:** 10.1073/pnas.1717295115 / PMID 29581252 / PMCID PMC5899442 (açık erişim, CC BY)
- **Tam metne erişildi mi:** evet (PMC tam metin + Fig 1–5, Tab 1; Abstract veri olarak kullanılmadı)
- **Supplement okundu mu:** hayır (doğrudan PDF çekme 403/404 verdi; metin-içi SI atıfları — Tab S1 ülke-kapsama, Fig S1–S3, SI Methods DDD çevrimi — gövdeden okundu)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T453 VA-162

## SINIFLANDIRMA
- **D kodu:** D9 (popülasyon ekolojik/zaman serisi; 76-ülke satış-verisinden türetilmiş DDD serisi)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = agregat satış/DDD (bireysel reçete dozu yok) ; insanda ölçülen bireysel maruziyet aralığı = yok ; oran = hesaplanamaz
- **İlgili katman(lar):** L8 (ksenobiyotik/antibiyotik maruziyeti), L7 (mikrobiyota aracılığı — doğrudan ölçülmedi, yalnızca zamanlama kapısı)
- **İlgili hipotez kartı/kartları:** H17 (antibiyotik maruziyeti — yalnızca zamanlama kapısı olarak bağlandı)
- **Rakip model bağlantısı:** M-MB (mikrobiyota aracılı kolun popülasyon-zamanlama ayağı); nedensellik kurmaz

## TASARIM
- **Model sistemi:** insan popülasyonu; 76 ülke + 2 agregat bölge (Orta Amerika 6 ülke, Fransız Batı Afrikası 11 ülke tek-birim sayıldı); gelir grupları Dünya Bankası 2007 sınıflaması (HIC / LMIC-UM / LMIC-LM)
- **n:** toplam 76 ülke-birim; 66'sında 2000–2015 tam kapsama, kalanında kısmi dönem (SI Tab S1); regresyonda 39 LMIC (302 gözlem) + 32 HIC (305 gözlem)
- **Biyolojik replikat** — / teknik replikat — (idari satış verisi)
- **Süre:** 16 takvim yılı, 2000–2015 (kesintisiz yıllık seri; hastane+perakende sektörleri, eksik sektör interpolasyonla tamamlandı)
- **Maruziyet / müdahale:** takvim dönemi (seküler trend) + gelir grubu + ATC sınıfı; IQVIA MIDAS satış hacmi (standart birim + kg)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (gözlemsel seri); sabit-etkili panel regresyonda ülke-kümeli hata, GDPPC + kızamık-aşısı + ithalat/GDP + hekim-yoğunluğu + kentleşme ortak-değişkenleri
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (idari veri)
- **Birincil sonlanım (önceden belirlenmiş):** ülke-DDD tüketim hızı (1000 kişi-başına/gün DDD) + toplam DDD + sınıf-kırılımları + 2030 projeksiyonları
- **Ölçüm yöntemi:** IQVIA satış → WHO ATC/DDD 2016 ile DDD çevrimi (indekste yoksa sınıf-ortalaması/kaynak-tahmini); 2000–2004 kg için 2005–2015 SU/kg oranı geriye-yansıtması; payda Dünya Bankası nüfusu; doğrulama ESAC-Net ile korelasyon (SI Fig S3)
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel idari veri; K9 sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan ekolojik seri — D9.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Küresel toplam tüketim, 2000→2015 | 21,1 milyar DDD | 34,8 milyar DDD | +13,7 milyar | +%65 | — | Abstract + Results + Fig 5 |
| Küresel tüketim hızı, 2000→2015 | 11,3 DDD/1000/gün | 15,7 DDD/1000/gün | +4,4 | +%39 | — | Abstract + Results |
| Ülke-ortalaması hız (SD) | 16,4 (9,9) | 20,9 (9,8) | +4,5 | +%28 | — | Results |
| Ülke-medyanı hız | 15,5 | 19,5 | +4,0 | +%25 | — | Results |
| HIC toplamı, 2000→2015 | 9,7 milyar DDD | 10,3 milyar DDD | +0,6 milyar | +%6 | — | Results + Fig 2B |
| HIC hızı, 2000→2015 | 26,8/1000/gün | 25,7/1000/gün | −1,1 | −%4 | — | Results + Fig 2A |
| LMIC toplamı, 2000→2015 | 11,4 milyar DDD | 24,5 milyar DDD | +13,1 milyar | +%114 | — | Results + Fig 2B |
| LMIC hızı, 2000→2015 | 7,6/1000/gün | 13,5/1000/gün | +5,9 | +%77 | — | Results + Fig 2A |
| LMIC-LM toplamı | 8,1 milyar DDD | 17,5 milyar DDD | +9,4 milyar | +%117 | — | Results + Fig 2B |
| LMIC-UM toplamı | 3,3 milyar DDD | 6,9 milyar DDD | +3,6 milyar | +%110 | — | Results + Fig 2B |
| LMIC-UM hızı | 12,0/1000/gün | 21,3/1000/gün | +9,3 | +%78 | — | Results |
| LMIC-LM hızı | 6,7/1000/gün | 11,9/1000/gün | +5,2 | +%78 | — | Results |
| 2015 en-yüksek hızlar (6 ülke) | — | 6'sının 4'ü LMIC: Türkiye, Tunus, Cezayir, Romanya | — | — | — | Fig 1 + §Results |
| Hindistan toplam / hız | 3,2 milyar / 8,2 | 6,5 milyar / 13,6 | +3,3 mlr / +5,4 | +%103 / +%63 | — | §Results |
| Çin toplam / hız | 2,3 milyar / 5,1 | 4,2 milyar / 8,4 | +1,9 mlr / +3,3 | +%79 / +%65 | — | §Results |
| Pakistan toplam / hız | 0,8 milyar / 16,2 | 1,3 milyar / 19,6 | +0,5 mlr / +3,4 | +%65 / +%21 | — | §Results |
| Ekstrapole küresel toplam 2015 (IQVIA-dışı dahil) | — | 42,3 milyar DDD (15,8/1000/gün); HIC 10,7 mlr, LMIC 31,6 mlr | — | — | — | §Results + SI Fig S2 |
| Ekstrapole HIC hızı 2000→2015 | 27,0 | 25,7 | −1,3 | −%5 | — | §Results |
| Ekstrapole LMIC hızı 2000→2015 | 8,6 | 13,9 | +5,3 | +%62 | — | §Results |
| 2030 projeksiyonu: sabit-hız (baz) | 42,3 milyar (2015) | ~+%15 artış | — | +%15 | — | Fig 5 |
| 2030 projeksiyonu: mevcut bileşik-büyüme sürerse | 42,3 milyar | 128 milyar (41,1/1000/gün) | +85,7 milyar | +%202 (hız +%161) | — | Fig 5 |
| 2030 projeksiyonu: 2020'de medyana (17,9) yakınsama | 42,3 milyar | 55,6 milyar | +13,3 milyar | +%32 | — | Fig 5 |
| Geniş-spektrumlu penisilin payı 2015 + hız-artışı | — | %39 pay; hız +%36 küresel (LMIC +%56, HIC +%15) | — | — | — | Fig 3A |
| Sefalosporin / kinolon / makrolid payı | — | %20 / %12 / %12 | — | — | — | Fig 3B–D |
| Sefalosporin hızı LMIC vs HIC | — | LMIC +%399 ; HIC −%18 | — | — | — | Fig 3B |
| Kinolon hızı LMIC vs HIC | — | LMIC +%125 ; HIC −%1 | — | — | — | Fig 3D |
| Makrolid hızı LMIC vs HIC | — | LMIC +%119 ; HIC −%25 | — | — | — | Fig 3C |
| Son-çare: glisilsiklin/oksazolidinon | ABD 2000-sonları en-yüksek, 2009'dan düşüş | 2015'te glisilsikl.: Tayvan/İtalya/Türkiye/Avusturya > ABD; oksazolidinon: Hindistan 2012'den beri > ABD | — | — | — | Fig 4A–B |
| Son-çare: karbapenem/polimiksin | LMIC'de hızlı artış ama HIC'in çok altında | En-yüksek polimiksin: İspanya/İngiltere/İrlanda (>0,05/1000/gün, 2015) | — | — | — | Fig 4C–D |
| Regresyon: log(GDPPC) katsayısı LMIC | 3,14 (SD 1,00) | — | — | — | p<0,01 | Tab 1 |
| Regresyon: log(GDPPC) katsayısı HIC | 0,56 (SD 0,70) | — | — | — | p=0,52 (null) | Tab 1 |
| Regresyon: kızamık-aşısı / ithalat / hekim-yoğunluğu | LMIC+HIC tümü null | — | — | — | p>0,05 | Tab 1 |

- **Dağılım ölçüsü:** ülke-hızlarında SD (16,4±9,9 → 20,9±9,8); regresyon katsayılarında SD (parantez); oranlarda GA verilmedi
- **Baz değer (baseline) ve mutlak ölçek (K8):** 2000 küresel baz 21,1 milyar DDD (11,3/1000/gün); HIC 9,7 mlr (26,8), LMIC 11,4 mlr (7,6); payda Dünya Bankası nüfusu; 2015 mutlak ölçek yukarıda
- **Doz–yanıt (K4):** yok (maruziyet = takvim dönemi + gelir grubu, kategorik; bireysel doz basamağı yok)
- **Zaman seyri:** 16 yıllık monoton-yakın küresel artış; LMIC dik-yükseliş, HIC hızda yatay-hafif-düşüş; 2009 ABD son-çare dönümü; 2030 projeksiyonları Fig 5'te ıraksar
- **Etki büyüklüğü (standardize):** popülasyon düzeyi; bireysel etki büyüklüğü hesaplanamaz (D9)
- **Dropout / kayıp veri:** 10/76 birimde kısmi yıl-kapsama (Vietnam/Bangladeş/Hollanda/Hırvatistan 2005'ten, Cezayir 2002'den itibaren; SI Tab S1); eksik hastane/perakende sektörü interpolasyonla dolduruldu; IQVIA-dışı ülkeler gelir-grubu ortalamasıyla ekstrapole edildi
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1A ülke-değişim haritası + Fig 1B 2015 ülke-hız haritası (Türkiye/Tunus/Cezayir/Romanya üst-sıra); Fig 2A/2B gelir-grubu eğrileri; Fig 4 ülke-eğrileri (ABD düşüşü, Hindistan geçişi)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2000–2015'te ülke-DDD ile ölçülen antibiyotik tüketimi küresel ölçekte ARTTI (+%65 toplam, +%39 hız) ve artışın tamamına yakını LMIC'ten geldi (LMIC toplamı HIC'in ~2,5 katına çıktı); HIC hızı hafifçe GERİLEDİ (−%4). Sınıf-kırılımı LMIC'te geniş-spektruma kayışı (sefalosporin +%399) ve son-çarelerin her iki grupta da yükselişini gösteriyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Obezite/BMI/kilo kolu YOK — bu seri antibiyotik-obezite eş-serisi DEĞİLDİR, yalnızca maruziyet-tarafı zamanlama kapısıdır; reçete artışı obezite artışı olarak OKUNAMAZ. 1976'ya uzanan kesintisiz ülke-DDD serisi bu kaynakta YOK (kapsama 2000–2015; ECDC/ESAC-Net doğrulaması yalnızca SI Fig S3 korelasyonu).
- **Nedensellik etiketi (K6):** KORELE (ekolojik trend) · **Gerekçe:** bireysel maruziyet-sonuç eşleşmesi yok; popülasyon zamanlama kapısını test eder, mekanizma kurmaz
- **Ters nedensellik kontrolü (K7):** uygulanamaz — satış = reçete ≠ içim; hastalık-yükü ile tüketim birbirine karışır; GDPPC-regresyonu LMIC'te erişim-karışmasını gösterir
- **İnsana çeviri mesafesi:** doğrudan insan popülasyonu; ancak birim satış/DDD olduğundan bireysel doz-maruziyet mesafesi büyük (E4); penisilinlerde DDD'nin gerçek reçete-dozundan düşük kalması yazarlarca not edilir (aşırı-tahmin yönünde)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** LMIC tüketimi HIC düzeylerine yakınsıyor/bazı ülkelerde aşıyor; erişim eşitsizliği sürüyor (yüksek enfeksiyon-ölümü + düşük tüketim bir arada); politika değişmezse 2030'da 200%'e varan artış; tüketimi azaltma çabaları LMIC erişimini kısıtlamamalı; hijyen/sanitasyon/aşı/tanı yatırımları yeni-antibiyotik keşfinden görece öncelikli olmalı.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yakınsama ve gelir-sürüklü LMIC artışı Fig 1–2 ve Tab 1 ile uyumlu; ancak 2030 "+%202" senaryosu bileşik-büyümenin aynen sürmesi varsayımına dayanır (model, gözlem değil); "bilinçli iyileşme"/stewardship etkinliği bu veriyle test edilmedi.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-kaynak (IQVIA) harmonize veri, bağımsız alternatif-yokluğu yazarlarca belirtildi; SU→kg→DDD çevriminde 2000–2004 geriye-yansıtma + indekste-olmayan moleküllerde sınıf-ortalaması tahmini; penisilin-DDD sapması; paket-içi birim/miktar artışı zamanla DDD'yi şişirebilir; IQVIA-dışı ülkeler ekstrapolasyon.
- **İstatistik sorunları:** ülke-kümeli hata + Wooldridge seri-korelasyon kontrolü belirtilmiş; çoklu sınıf-karşılaştırmasında düzeltme belirtilmemiş; projeksiyon belirsizlik-bandı Fig 5'te sayısal GA ile verilmedi.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Gates Vakfı (Global Antibiotic Resistance Partnership, OPP1112355) + Princeton Grand Challenges + ETH postdoc + CDC IPA; yazar beyanı: çıkar çatışması yok.
- **Tekrarlanabilirlik (K10):** IQVIA lisanslı veri (kısıtlı); ESAC-Net ile korelasyon (SI Fig S3) yön-tutarlı; Browne 2021 (2000–2018, 204 ülke) halef-seri olarak okunacak aday.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Browne ve ark. 2021 Lancet Planet Health (2000–2018, 204 ülke — halef seri); ECDC ESAC-Net Annual Epidemiological Report (Avrupa 1997+ DDD/1000/gün ülke serisi); WHO GLASS 2016–2018 tüketim raporu.
- **Açtığı veri açığı:** 1976–1999 arası kesintisiz ülke-DDD serisi bu kaynakta YOK; antibiyotik × kilo/BMI eş-serisi YOK (maruziyet-tarafı tekil seri).

---
- **Arama damgası:** `antibiotic consumption time series country DDD (WHO OR ECDC) trend 1976-2020` (2000–2026 penceresi), 2026-11-06 — web-arama sağlayıcısı kota-hatası verdi (402 Exa allowance exhausted, 2 deneme: deep+fast); ECDC ESAC-Net paneli doğrulandı (birim: DDD/1000/gün, ATC/DDD; 2019 DDD-revizyonu notu); en-iyi birincil kaynak doğrudan PMC'den Fig düzeyinde okundu (PMC5899442).
- **Birim:** DDD + DDD/1000 kişi/gün (WHO ATC/DDD 2016) · **Evren:** beşerî-tıbbî, perakende+hastane — veteriner YOK · **Dönüm yılı:** 2009 (ABD son-çare düşüş başlangıcı)
