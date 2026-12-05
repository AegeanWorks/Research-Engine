# ÇALIŞMA KAYDI — VA-164 (emzirme zaman-kapısı)

> Kural K1: VERİ bölümü sayılarla dolduruldu. Prospektif doz-kohortu (null). İddia üretmez, ana oturum hükmeder.

---

## KÜNYE
- **Başlık:** Lack of association between breastfeeding duration and body mass index in children and adolescents – A Swedish cohort study
- **Yazarlar / yıl / dergi:** Haahr Vad O, Önnestam L, Bengtsson Boström K, Jolesjö Å, Sandegård J, Andersson T / 2025 / PLoS One 20(3):e0319502
- **DOI / PMID:** 10.1371/journal.pone.0319502 / PMID 40072959 (Europe PMC doğrulandı 2026-11-04)
- **Tam metne erişildi mi:** evet (açık erişim; Fig 1–4 + Tablo 1–4 okundu)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / literature-subagent (VA-164)

## SINIFLANDIRMA (öneri — ana oturum atar)
- **D kodu:** D-öneri (prospektif gözlemsel kohort, tekrarlı ölçüm) · **Gerekçe:** 1999–2000 doğum kohortu, 4–16 yaş izlem, karma-etki modelleri
- **E kodu:** E-öneri · **Gerekçe:** kullanılan doz = emzirme süresi ay (<6 vs ≥6 + sürekli ay) ; insanda ölçülen aralık = İsveç belediyesi 0–36 ay (medyan 6.5) ; oran = n/a
- **İlgili katman(lar):** L-öneri
- **İlgili hipotez kartı/kartları:** H20-öneri (emzirme zaman-kapısı)
- **Rakip model bağlantısı:** M-OBS

## TASARIM
- **Model sistemi:** insan popülasyonu; İsveç güneybatı belediyesi (~38 bin nüfus), 1999–2000 doğumlular; kız %47.3 (151/319), erkek %52.7
- **n:** toplam 312 anne / 319 çocuk (120 çocuk <6ay, 199 çocuk ≥6ay) ; **biyolojik replikat** n/a / teknik replikat tekrarlı BMI (~4, 7, 10, 13, 16 yaş)
- **Süre:** doğum–16 yaş (kayıtlar: çocuk sağlığı 0–6y + okul sağlığı 7–16y)
- **Maruziyet / müdahale:** emzirme süresi (ay; sağlık kayıtlarından prospektif, ilk 6 ay sık kayıt) — sürekli + ikili (<6 / ≥6)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** <6 ay emzirilenler (referans); formül kompozisyonu/ek gıda verisi yok
- **Randomizasyon:** yok · **Körleme:** n/a
- **Birincil sonlanım (önceden belirlenmiş):** BMI seyri + ISO-BMI (Cole) overweight/obezite
- **Ölçüm yöntemi:** rutin tartı/boy (hemşire kayıtları); ISO-BMI yaş-cinsiyet kesimleri
- **Kayıt (registry) no ve protokol uyumu:** n/a (retrospektif kayıt kohortu; etik kurul 935-18, onam muafiyeti)

### Eksklüzivite sınıfı + SES işleme + sibling durumu (VA-164 zorunlu)
- **Eksklüzivite sınıfı:** KARMA — eksklüziv+parsiyel birleşik kaydedilmiş, ayrım YOK; ayrıca ikili kesim heterojen (<6ay: kısa-süreli + ~6aya-yakın karışık) → doz-çözünürlük ZAYIF
- **SES işleme:** YOK — SES verisi toplanmamış (yazar-limitasyonu); düzeltme seti: anne yaşı, parite, sigara, anne BMI; gestasyonel yaş, doğum ağırlığı, cinsiyet. Ulusal oranla düşük emzirme (%62 vs %72 >6ay) SES farkına bağlandı → SES-konfounding AÇIK KAPI (VA-164 hedefi için kritik zayıflık)
- **Sibling tasarımı:** YOK (anne-küme SE düzeltmesi var, FE yok)

## VERİ  ⟵ *sayılar; yorum yok*

| Sonlanım | <6 ay (referans) | ≥6 ay / sürekli | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI seyri (karma-etki, sürekli ay) | ref | eğim ~0 | — | — | unadj p=0.70 ; adj p=0.92 | Tablo 3, Fig 3 |
| BMI seyri kız/erkek ayrı | ref | eğim ~0 | — | — | iki cinsiyette de ns | Tablo 3, Fig 3 |
| Overweight/obezite (tekrarlı ISO-BMI, ≥6 vs <6) | 1.0 ref | OR 1.46 | — | — | (0.69, 3.08) ns | Tablo 4 |
| Kızlar overweight/obezite | 1.0 ref | OR 1.70 | — | — | (0.58, 4.96) ns | Tablo 4 |
| Erkekler overweight/obezite | 1.0 ref | OR 1.35 | — | — | (0.46, 4.01) ns | Tablo 4 |
| 4-yaş kız overweight/obezite oranı | %13.0 (<6ay) | %30.9 (≥6ay) | +17.9 puan (görsel) | — | yaşla kayboldu, tutarsız | Fig 4 + metin |
| 10-yaş kız BMI (çoklu otoregresif) | ref | anlamlı (tek hücre) | — | — | diğer yaş/cinsiyette yok | Tablo 2 + metin |

- **Dağılım ölçüsü:** %95 CI + p; Fig 2 boxplot (aykırılar gizli), Fig 3 tahmini-BMI geniş CI (tüm dozlarda örtüşüyor)
- **Baz değer (baseline) ve mutlak ölçek:** medyan emzirme 6.5 ay (IQR 4–8, aralık 0–36); anne BMI/parite ile emzirme süresi ilişkisiz (p=0.20 / p=0.88)
- **Doz–yanıt (K4):** sürekli-ay eğimi SIFIR (2 basamak değil, sürekli doz + ikili kesim); monotonik eğri yok (Fig 3 düz)
- **Zaman seyri:** 4→16 yaş 5 dalga; 4-yaş kız farkı geçici, kalıcılaşmadı
- **Etki büyüklüğü (standardize):** bildirilmedi (~sıfır)
- **Dropout / kayıp veri:** belediye doğum kohortunun büyük kısmı dahil (gerçek-yaşam kapsamı %99 program); kayıp-atama belirtilmemiş
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 yaşla BMI artışı (beklenen); Fig 4 erkeklerde yaşla overweight artışı (görsel, testsiz)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 16 yaşa kadar tekrarlı BMI'de emzirme-süresi eğimi yok; ikili overweight OR'ları 1'in üstünde ama geniş CI'lı (güçsüz-null).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Eksklüziv-ay sorusunu yanıtlamaz (karma maruziyet + heterojen kesim); SES-düzeltilmiş null DEĞİL (SES yok) → Colen/PROBIT ile aynı kefeye konmaz.
- **Nedensellik etiketi (K6):** KORELE-null · **Gerekçe:** konfounding kontrolü eksik (SES yok), güç düşük (n=319); tek başına nedensel ağırlığı zayıf.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil; 4 yaş-altı dışlanmamış ama retrospektif kayıt.
- **İnsana çeviri mesafesi:** tek belediye, 1999–2000 doğumları; modern formül-benzerliği tartışması yazar-metin (kanıt değil).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "16 yaşa kadar BMI/overweight-obezite ile emzirme süresi ilişkisiz; müdahaleler tek faktöre (emzirme) değil çok faktöre odaklanmalı; modern formülün anne sütüne besinsel yakınsaması koruyucu farkı silmiş olabilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** formül-yakınsama mekanizması veride test edilmedi (formül verisi yok) — spekülatif.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** SES verisi yok (en büyük açık); eksklüziv/parsiyel ayrımı yok; formül/ek-gıda verisi yok; <6ay kesimi heterojen.
- **İstatistik sorunlar:** küçük n (güç riski; OR CI'ları ~4–7 kat genişlikte); tek-hücre anlamlılıklar (10y-kız, 4y-kız, 13y-erkek) yön-tutarsız → çoklu-test gürültüsü.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Skaraborg Ar-Ge fonları; çıkar çatışması yok beyanı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok; Huus 2008 (İsveç) ve Morgen 2021 (Danimarka) null-yönüyle tutarlı (atıf-içi).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum doldurur — aday: sürekli-ay doz-yanıtlı koruma; zayıf-ağırlıkla)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Huus 2008 BMC Pediatr (İsveç eksklüziv-kohort, PMID 18844983); Weber 2014 Am J Clin Nutr (düşük-protein formül RCT, PMID 24622805 — formül-protein kolu için); Shields 2010 (21y izlem null, PMID 20579201)
- **Açtığı veri açığı:** SES + eksklüziv-ay + uzun izlemi bir arada taşıyan kohort yok (bu üçlü VA-164'ün ana boşluğu)
