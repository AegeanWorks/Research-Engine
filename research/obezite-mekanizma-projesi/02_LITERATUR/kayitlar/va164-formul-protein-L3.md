# ÇALIŞMA KAYDI — VA-164-L3 revival (formül-protein + EPOCH) · T455

> Kural K1: VERİ sayıları yalnızca HTML tam-metin + abstract-etiketli özetlerden; Fig/Tab sayısı uydurulmadı.
> PDF ARACI KULLANILMADI (bozuk). Yalnızca Europe PMC fullTextXML / PMC HTML denendi.
> CHOP kolu abstract-only → TASLAK. EPOCH kolu HTML tam-metin → tamamlanmış VERİ (Tablo 3/4 + Fig 1).
> Arama damgası (T455, 2026-11-06): Europe PMC REST ile PMID doğrulaması yapıldı; CHOP HTML yokluğu kayıtlı.

---

## KÜNYE
- **Başlık:** (a) TASLAK — CHOP formül-protein RCT 2-yaş (Koletzko 2009) + 6-yaş izlem (Weber 2014); (b) TAM-METİN — EPOCH erken-obezite-önleme IPD prospektif meta-analiz 3.5/5-yaş izlem (Seidler 2022)
- **Yazarlar / yıl / dergi:** (a) Koletzko B ve ark. / 2009 / Am J Clin Nutr 89(6):1836–1845 · Weber M ve ark. / 2014 / Am J Clin Nutr 99(5):1041–1051; (b) Seidler AL, Hunter KE, Baur L, Espinoza D, Taylor RW, Wen LM, Hesketh KD, Campbell K, Daniels L, Mihrshahi S, Rissel C, Taylor B, Askie LM / 2022 / Pediatr Obes 17(9):e12919
- **DOI / PMID:** (a) Koletzko 10.3945/ajcn.2008.27091 / PMID 19386747 (not: görev metnindeki PMID 19478234 YANLIŞ — o PMID Villanueva 2009 mesane-kanseri, PMC3159381; CHOP doğrusu 19386747) · Weber 10.3945/ajcn.113.064071 / PMID 24622805; (b) Seidler 10.1111/ijpo.12919 / PMID 35396815 / PMCID PMC9541553
- **Tam metne erişildi mi:** (a) hayır — Koletzko 2009 inEPMC N / inPMC N, fullTextURL yalnızca subscription DOI; Weber 2014 inEPMC N / inPMC N, fullTextURL yalnızca subscription DOI; Europe PMC `europepmc.org/articles` HTML denemesi yok/403 yokluğu; yalnızca abstract → kayıt TASLAK, Fig/Tab üretilmez; (b) evet — PMC9541553 fullTextXML (`.../rest/PMC9541553/fullTextXML`) açıldı, Tablo 1–4 + Fig 1 gövde okundu
- **Supplement okundu mu:** hayır (EPOCH Supplement S1 docx ikili — indirilmedi; Tab S1–S28 sayılarına girilmedi; CHOP eki yok)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T455 (VA-164-L3 revival)

## SINIFLANDIRMA
- **D kodu:** D1-öneri (her iki kol da randomize: CHOP bireysel-RCT + EPOCH 4-RCT IPD-PMA) (GUIDELINE §3.1)
- **E kodu:** E1-öneri · **Gerekçe:** kullanılan doz = (a) ilk-yıl yüksek- vs düşük-protein formül (CHOP randomize doz-farkı) ; (b) doğum–2-yaş ebeveyn-odaklı davranış paketi (ortalama 12 hedef-davranış, ev/toplum, antenatal veya postnatal başlangıç, 2-yaşta biten) ; insanda ölçülen aralık = 2–6 yaş BMI/obezite ; oran = n/a (deneysel, tek oran verilemez)
- **İlgili katman(lar):** L9 (gelişimsel programlama / ilk-1000-gün) + L1 (enerji-akışı/adiposite sonlanımı) + L4 (beslenme-davranışı ara-yolu)
- **İlgili hipotez kartı/kartları:** H20-öneri (erken-beslenme zaman-kapısı / formül-protein kolu)
- **Rakip model bağlantısı:** M-DEV (programlama iddiasını test eder), M-OBS (gözlemsel korumanın SES-seçilimi açıklaması — bu kayıtta EPOCH ile doğrudan test edilmez)

## TASARIM
- **Model sistemi:** insan popülasyonu; (a) CHOP çok-merkezli Avrupa formül-RCT (sağlıklı term formülle-beslenen + emzirilen referans) → 2-yaş + 6-yaş izlem; (b) EPOCH Avustralya/Yeni Zelanda 4 RCT (HBT n=667, NOURISH n=698, INFANT n=542, POI.nz n=289 ilk-kez-anne alt-kümesi) → 3.5-yaş + 5-yaş izlem
- **n:** (a) CHOP randomize formül 1138 + emzirilen referans 619; 24-ay izlem 636 (düşük 313 / yüksek 323) + emzirilen 298; Weber 6-yaş analiz 448/1090 (%41); (b) EPOCH bazal 2196 (müdahale 1151 / kontrol 1045); 3.5-yaş BMI-z n=1430; 5-yaş BMI-z n=1169 ; **biyolojik replikat** yukarıdaki çocuk-sayıları / teknik replikat yok
- **Süre:** (a) ilk-12-ay formül maruziyeti → 2-yaş + 6-yaş sonlanım; (b) doğum–2-yaş müdahale → 3.5-yaş + 5-yaş sonlanım
- **Maruziyet / müdahale:** (a) yüksek- vs düşük-protein formül (ilk yıl, randomize; emzirilen referans gözlemsel); (b) ebeveyn-odaklı obezite-önleme (diyet/beslenme/aktivite/sedanter, yüz-yüze + diğer, yoğun/yoğun-değil karışık)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** (a) düşük-protein formül (randomize kontrol) + emzirilen referans; (b) olağan-bakım kontrolü
- **Randomizasyon:** var (her iki kol; EPOCH INFANT küme-randomize — GEE ile düzeltildi) · **Körleme:** CHOP formül-kodu (katılımcı kör, T248 notu); EPOCH ölçenler 4 trialın 3'ünde kör / analiz bağımsız-merkez
- **Birincil sonlanım (önceden belirlenmiş):** (a) 24-ay boy + boya-göre-ağırlık z (WHO 2006); 6-yaş BMI + obezite prevalansı; (b) 3.5-yaş + 5-yaş BMI z-skoru (WHO, doğum-ağırlığı-ayarlı) — PROSPERO CRD42011001188
- **Ölçüm yöntemi:** (a) tartı/boy (klinik); (b) eğitimli-değerlendirici objektif boy/kilo + bel (WtHR), davranışlar ebeveyn-öz-bildirimi (CFPQ, LSAC-ebeveynlik, validasyonlu araçlar)
- **Kayıt (registry) no ve protokol uyumu:** (a) NCT00338689 (CHOP; sonlanım-kayması yok — 2y + 6y önceden-planlı); (b) EPOCH PMA CRD42011001188 + 4 trial kayıtları (ACTRN12607000168459, ACTRN12608000056392, ISRCTN81847050, NCT00892983); PMA protokolü sonuçlar bilinmeden donduruldu (K9)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — uygulanmaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

**A. CHOP kolu — TASLAK (abstract-only, Fig/Tab YOK, sayı uydurulmadı; yalnızca abstract cümle-sayıları):**

| Sonlanım | Kontrol (abstract) | Müdahale (abstract) | Mutlak fark | % fark | CI / p | Kaynak |
|---|---|---|---|---|---|---|
| 24-ay boya-göre-ağırlık z | düşük-protein (ref) | yüksek-protein | +0.20 (yüksek daha ağır) | — | (0.06, 0.34) | Koletzko 2009 abstract |
| 24-ay boy | düşük-protein | yüksek-protein | fark yok | — | ns (abstract) | Koletzko 2009 abstract |
| 6-yaş BMI (kg/m²) | düşük-protein (ref) | yüksek-protein | +0.51 | — | (0.13, 0.90); p=0.009 | Weber 2014 abstract |
| 6-yaş obezite riski | düşük-protein (ref 1.0) | yüksek-protein OR 2.43 | — | 2.43× | (1.12, 5.27); p=0.024 | Weber 2014 abstract |
| 6-yaş ağırlık | düşük-protein (ref) | yüksek-protein +0.67 kg | +0.67 kg | — | (-0.04, 1.39); p=0.064 ns | Weber 2014 abstract |
| 6-yaş boy | düşük-protein | yüksek-protein | fark yok | — | ns (abstract) | Weber 2014 abstract |
| 6-yaş düşük-protein vs emzirilen | emzirilen referans | düşük-protein benzer | ~0 | — | ns (abstract metni) | Weber 2014 abstract |

**B. EPOCH kolu — TAM-METİN (Europe PMC fullTextXML, Tablo 3/4 + Fig 1):**

| Sonlanım | Kontrol (ort ± SD / n) | Müdahale (ort ± SD / n) | Mutlak fark | % fark / OR | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| 3.5-yaş BMI z (birincil, doğum-ağ. ayarlı) | 0.71 (0.94) | 0.67 (1.03) | Δ -0.04 | — | (-0.14, 0.06); p=0.424 | Tablo 3 + Fig 1 |
| 3.5-yaş BMI z LMM (kayıp-telafili) | n/a | n/a | Δ -0.03 | — | (-0.11, 0.06); p=0.511 | Tablo 3 |
| 3.5-yaş BMI z ayarsız | 0.71 (0.94) | 0.67 (1.03) | Δ -0.04 | — | (-0.15, 0.06); p=0.401 | Tablo 3 |
| 5-yaş BMI z (birincil, doğum-ağ. ayarlı) | 0.49 (0.89) | 0.52 (1.02) | Δ +0.03 | — | (-0.08, 0.14); p=0.601 | Tablo 3 + Fig 1 |
| 5-yaş BMI z LMM | n/a | n/a | Δ +0.03 | — | (-0.07, 0.13); p=0.523 | Tablo 3 |
| 3.5-yaş WtHR | 0.52 (0.03) | 0.52 (0.03) | Δ -0.00 | — | (-0.01, 0.00); p=0.326 | Tablo 4 |
| 3.5-yaş WtHR ≥0.5 eşiği | 217/740 (%29) | 180/665 (%27) | — | OR 0.97 | (0.75, 1.25); p=0.814 | Tablo 4 |
| 3.5-yaş overweight/obez | 236/677 (%35) | 261/753 (%35) | — | OR 0.99 | (0.79, 1.24); p=0.945 | Tablo 4 |
| 3.5-yaş ebeveyn-öz-yeterlik (yüksek) | 263/397 (%66) | 272/402 (%68) | — | OR 1.06 | (0.78, 1.43); p=0.710 | Tablo 4 |
| 3.5-yaş TV ≥1 sa/gün | 303/557 (%54) | 282/566 (%50) | — | OR 0.69 | (0.51, 0.94); p=0.019 | Tablo 4 (metin-tutarlı) |
| 3.5-yaş gece-uyku süresi | 10.66 (1.11) sa | 10.76 (1.11) sa | Δ +0.06 sa | — | (-0.05, 0.18); p=0.290 | Tablo 4 |
| 3.5-yaş gece-uyku ≥10 sa | 536/624 (%86) | 617/704 (%87) | — | OR 1.10 | (0.80, 1.51); p=0.553 | Tablo 4 |
| 3.5-yaş dışarıda-oyun | 2.26 (1.65) sa/gün | 2.22 (1.78) sa/gün | Δ -0.02 sa/gün | — | (-0.21, 0.18); p=0.869 | Tablo 4 |
| 3.5-yaş meyve-sebze | 409.30 (183.25) g/gün | 403.55 (162.55) g/gün | Δ -6.18 g/gün | — | (-25.8, 13.46); p=0.537 | Tablo 4 |
| 3.5-yaş şekerli-içecek | 209.37 (263.78) mL/gün | 195.93 (257.16) mL/gün | Δ -15.6 mL/gün | — | (-44.2, 12.94); p=0.284 | Tablo 4 |
| 3.5-yaş ödül-olarak-yiyecek (sürekli) | 2.40 (0.97) | 2.16 (0.98) | Δ -0.24 puan | — | (-0.38, -0.09); p=0.001 | Tablo 4 |
| 3.5-yaş ödül-olarak-yiyecek (düşük-tersil OR) | 120/348 (%35) | 150/352 (%43) | — | OR 0.63 | (0.47, 0.84); p=0.001 | Tablo 4 |
| 3.5-yaş sağlık-için-kısıtlama (sürekli) | 3.37 (0.95) | 3.23 (0.99) | Δ -0.16 puan | — | (-0.31, -0.01); p=0.035 | Tablo 4 |
| 5-yaş WtHR | 0.49 (0.03) | 0.49 (0.04) | Δ -0.00 | — | (-0.01, 0.00); p=0.227 | Tablo 4 |
| 5-yaş WtHR <0.5 | 400/624 (%64) | 479/716 (%67) | — | OR 0.92 | (0.73, 1.16); p=0.489 | Tablo 4 |
| 5-yaş overweight/obez | 137/549 (%25) | 161/620 (%26) | — | OR 1.07 | (0.81, 1.40); p=0.634 | Tablo 4 |
| 5-yaş ebeveyn-öz-yeterlik (yüksek) | 136/231 (%59) | 184/289 (%64) | — | OR 1.21 | (0.85, 1.74); p=0.289 | Tablo 4 |
| 5-yaş TV ≥1 sa/gün | 320/621 (%52) | 344/718 (%48) | — | OR 0.85 | (0.64, 1.13); p=0.262 | Tablo 4 |
| 5-yaş gece-uyku süresi | 10.67 (0.82) sa | 10.75 (0.92) sa | Δ +0.04 sa | — | (-0.06, 0.14); p=0.434 | Tablo 4 |
| 5-yaş gece-uyku ≥10 sa | 524/573 (%91) | 634/685 (%93) | — | OR 1.10 | (0.72, 1.68); p=0.654 | Tablo 4 |
| 5-yaş dışarıda-oyun | 2.55 (1.54) sa/gün | 2.48 (1.43) sa/gün | Δ -0.04 sa/gün | — | (-0.20, 0.12); p=0.620 | Tablo 4 |
| 5-yaş meyve-sebze | 468.06 (240.71) g/gün | 488.10 (239.35) g/gün | Δ +19.85 g/gün | — | (-4.90, 44.60); p=0.116 | Tablo 4 |
| 5-yaş şekerli-içecek | 148.20 (225.66) mL/gün | 130.82 (181.35) mL/gün | Δ -11.7 mL/gün | — | (-32.9, 9.60); p=0.282 | Tablo 4 |
| 5-yaş ödül-olarak-yiyecek (sürekli) | 2.40 (0.99) | 2.15 (0.99) | Δ -0.25 puan | — | (-0.40, -0.11); p<0.001 | Tablo 4 |
| 5-yaş ödül-olarak-yiyecek (düşük-tersil OR) | 112/342 (%33) | 157/368 (%43) | — | OR 0.64 | (0.49, 0.85); p=0.002 | Tablo 4 |
| 5-yaş sağlık-için-kısıtlama (sürekli) | 3.31 (0.94) | 3.30 (1.04) | Δ -0.01 puan | — | (-0.16, 0.14); p=0.878 | Tablo 4 |
| Önceki EPOCH 2-yaş etkisi (arka-plan) | olağan-bakım (ref) | müdahale | Δ -0.12 z | — | (-0.22, -0.02); p=0.017 | Giriş (Askie 2020 atfı, Fig değil) |
| Güvenlik: düşük-BMI (z<-2) 3.5/5y | kontrol | müdahale n=3 (%0.2, tümü müdahale) | — | — | — | Metin (Tablo 4 dışı) |

- **Dağılım ölçüsü:** %95 CI (bir-adımlı IPD lineer/genelleştirilmiş lineer model; INFANT kümesi GEE-SE; SD yalnızca ham-ortalama yanında)
- **Baz değer (baseline) ve mutlak ölçek:** Tablo 2 bazal denge (doğum-ağırlığı int 3426±523 / ctrl 3422±545 g; anne-yaşı 30±5/30±6; anne-BMI 25±5/25±5); mutlak ölçek = BMI-z + yüzde + g/gün + mL/gün + sa/gün (K8)
- **Doz–yanıt (K4):** EPOCH doz-yanıtı yok (tek-düzey davranış paketi; yoğun/yoğun-değil alt-grup etkileşimi anlamsız — Supplement 4); CHOP 2-seviyeli protein-dozu (abstract)
- **Zaman seyri:** EPOCH 2-yaş -0.12 → 3.5-yaş -0.04 (p=0.424) → 5-yaş +0.03 (p=0.60): sönüm; TV-ödül davranışı 3.5-yaşta korunup 5-yaşta TV sönüyor, ödül-kullanımı sürüyor
- **Etki büyüklüğü (standardize):** BMI-z ~0 (3.5y -0.04 SD, 5y +0.03 SD); davranış OR'ları küçük-orta (TV 0.69, ödül 0.63–0.64)
- **Dropout / kayıp veri:** EPOCH 3.5y %34.9 kayıp (766/2196: int 398/1151 %34.6, ctrl 368/1045 %35.2; trial-aralığı %21.7–39.7); 5y %46.8 kayıp (1027/2196: int 531/1151 %46.1, ctrl 496/1045 %47.5; trial-aralığı %35.1–54.6); LMM-duyarlılığı sonucu değiştirmedi; CHOP 6-yaş %59 kayıp (642/1090, abstract)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 orman-grafiği (trial-bazlı BMI-z etkileri, sayısal trial-tahminleri metinde yok — digitize edilmedi); EDNP >0 g/gün meta-analizi yapılamadı (3.5y/5y neredeyse tamamı >0 — Tablo 4 not **/***); heterojenlik Q yalnızca sağlık-için-kısıtlamada p=0.01

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Erken ebeveyn-odaklı müdahalenin 2-yaştaki küçük BMI-z kazancı (-0.12) 3.5-yaşta sıfırlanıyor (-0.04, p=0.424) ve 5-yaşta yön değiştiriyor (+0.03, p=0.60); WtHR ve overweight/obez null (OR ~1.0); yalnızca ödül-olarak-yiyecek kullanımı iki izlemde de düşük kalıyor, TV-kazanımı 3.5-yaşta var 5-yaşta sönüyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Formül-protein doz-etkisini ÇÜRÜTMEZ/DOĞRULAMAZ — EPOCH protein-dozu randomize etmedi (davranış paketi), CHOP TASLAK kolu ayrı okunmalı; davranış-kazanımlarının sürmesi adiposite-koruması anlamına GELMEZ (Tablo 4 ayrışması).
- **Nedensellik etiketi (K6):** EPOCH kolu GEREKLİ-değil (negatif-sürdürüm RCT-PMA) · **Gerekçe:** randomize fark üretildi, 3.5/5-yaş adiposite oynamadı, LMM + kovaryat-duyarlılığı stabil; CHOP kolu KATKILI-adayı AMA TASLAK (abstract-dışı veri yok, bu dosyada hüküm yok)
- **Ters nedensellik kontrolü (K7):** EPOCH'ta randomizasyonla kırıldı; CHOP'ta abstract-düzeyde değerlendirilemez
- **İnsana çeviri mesafesi:** EPOCH Avustralya/Yeni Zelanda ilk-kez-anneler (yüksek obezojenik çevre, %35–47 kayıp); CHOP 2002–2004 Avrupa formülleri (bugünkü düşük-protein formüllere genelleme sınırlı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Seidler: "Müdahale-olmadan ilk olumlu etkiler sürmedi; çocukluk-boyu çok-aşamalı paket gerekli (TOPCHILD'e geçiş)." Weber: "Düşük-protein 6-yaş BMI/obeziteyi düşürür." Koletzko: "Yüksek-protein ilk-2-yıl ağırlığı artırır, boyu etkilemez."
- **Veriyle uyumlu mu:** evet (EPOCH; Fig/Tab-uyumlu) / kısmen (CHOP; abstract-uyumlu AMA tam-metin-doğrulanmadı — TASLAK) · **Fark nerede:** CHOP kesinlik-tavanı bu dosyada konulamaz (Cochrane/Totzauer tamamlayıcısı sibling-dosyasındadır, buraya taşınmadı)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (i) CHOP tam-metni açılamadı (paywall; emzirilen-referans randomize değil — TASLAK notu); (ii) EPOCH %35–47 kayıp (LMM-telafili ama seçim-riski sürer); 4 trialın tümü AU/NZ (çeşitlilik-yok); davranışlar öz-bildirim; POI uyku-kolu ana-analiz-dışı (duyarlılıkta dahil, sonuç-değişmedi)
- **İstatistik sorunlar:** çoklu-ikincil-sonlanım düzeltmesiz (TV p=0.019 + kısıtlama p=0.035 sınırda; 5y kısıtlama sönüyor); heterojenlik-testi düşük-güçlü (tek-anlamlı: sağlık-için-kısıtlama Q p=0.01)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** EPOCH NHMRC 1101675 + 1028555 (kamu); CHOP kısmi-endüstri formül-temini (sibling-dosya notu, bu dosyada veri-değil)
- **Tekrarlanabilirlik (K10):** EPOCH IPD-PMA bağımsız-analiz-merkezi + PROSPERO-önkayıtlı; iç-tekrar 3.5y→5y tutarlı-null; CHOP tekrarı bu dosyada yok (Totzauer 11-yaş sibling-dosyasındadır)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum doldurur — aday: tek-dönem erken-müdahalenin kalıcı-adiposite-koruması)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Askie 2020 Pediatr Obes e12618 (EPOCH 2-yaş birincil PMA, PMID 32026653); Kouwenhoven/Muts ProtEOn mLP 1.7 vs 2.1 g/100kcal 6-yaş izlem (PMCID PMC12414579, PMID 40616261 — açık-erişim protein-RCT tamamlayıcısı, bu turda okunmadı); Huus 2008 eksklüziv-null (sibling-dosya)
- **Açtığı veri açığı:** CHOP Fig/Tab-düzeyi bu dosyada YOK (paywall); EPOCH supplement alt-grup tabloları (S1–S28) okunmadı
