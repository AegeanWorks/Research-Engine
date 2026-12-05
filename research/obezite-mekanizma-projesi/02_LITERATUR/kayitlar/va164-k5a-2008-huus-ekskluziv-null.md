# ÇALIŞMA KAYDI — VA-164 (emzirme zaman-kapısı) · COUNTER-EVIDENCE (va164-k5a)

> Kural K1: VERİ bölümü sayılarla dolduruldu. Eksklüziv-null (nadir-exclusive tasarım): ham-sınırda → adj-null. İddia üretmez, ana oturum hükmeder.
> Sorgu damgası (Europe PMC REST + web, 2026-11-04): TITLE_ABS:(breastfeeding OR "breast feeding") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association" OR sibling). PROBIT/Colen/Vad yinelenmedi (Vad-2025 ayrı kayıtta).

---

## KÜNYE
- **Başlık:** Exclusive breastfeeding of Swedish children and its possible influence on the development of obesity: a prospective cohort study
- **Yazarlar / yıl / dergi:** Huus K, Ludvigsson JF, Enskär K, Ludvigsson J / 2008 / BMC Pediatr 8:42
- **DOI / PMID:** 10.1186/1471-2431-8-42 / PMID 18844983 (Europe PMC doğrulandı 2026-11-04; PMCID PMC2577650, açık erişim CC-BY)
- **Tam metne erişildi mi:** evet (açık erişim; Tablo 1–3 + metin okundu)
- **Supplement okundu mu:** hayır (ek dosya yok — Europe PMC hasSuppl N)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / counter-evidence-subagent (va164-k5a)

## SINIFLANDIRMA (öneri — ana oturum atar)
- **D kodu:** D-öneri (prospektif doğum kohortu, periyodik anket + kayıt-validasyonu) · **Gerekçe:** ABIS (Tüm Güneydoğu-İsveç Bebekleri), doğum 1997–1999, 5-yaş izlemi, çoklu-lojistik ayarlama
- **E kodu:** E-öneri · **Gerekçe:** kullanılan doz = EKSKLÜZİV emzirme (<4 ay vs ≥4 ay; medyan 4 ay) ; insanda ölçülen aralık = İsveç 1997–1999 doğumluları, 5-yaş Cole-obezite ; oran = n/a (gözlemsel)
- **İlgili katman(lar):** L-öneri (SES-konfounding katmanı)
- **İlgili hipotez kartı/kartları:** H20-öneri (emzirme zaman-kapısı)
- **Rakip model bağlantısı:** M-OBS (eksklüziv-dozda bile adj-null; SES-ayarıyla silinme)

## TASARIM
- **Model sistemi:** insan popülasyonu; ABIS prospektif kohortu, Güneydoğu-İsveç, 1 Eki 1997–1 Eki 1999 doğumlular (erkek %48.1)
- **n:** davet 21,700 ; doğum 16,058 (%74 yanıt) ; 1y 10,836 ; 2.5y 8,763 ; 5y 7,356 ; analiz N=3,654 (Tablo 3) / N=3,386 (Tablo 2) ; grup başına kısa-eksklüziv vs uzun-eksklüziv ; **biyolojik replikat** n/a / teknik replikat tek-ölçüm (5y)
- **Süre:** doğum–5 yaş (anketler: doğum, 1y, 2.5y, 5y)
- **Maruziyet / müdahale:** eksklüziv emzirme süresi (ay; <1ay–>8ay seçenekli); analiz kesimi <4ay (kısa) vs ≥4ay; medyan eksklüziv 4 ay, any-emzirme medyan 8 ay; 3.ayda %78.4 eksklüziv
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ≥4ay eksklüziv emzirilenler (referans); formül/mama başlama yaşı tanımlayıcı (medyan 5ay formül/gruel, 6ay inek-sütü)
- **Randomizasyon:** yok · **Körleme:** n/a
- **Birincil sonlanım (önceden belirlenmiş):** 5-yaş obezitesi (Cole yaş-cinsiyet kesimleri); overweight %12.9 / obezite %4.3
- **Ölçüm yöntemi:** ebeveyn-bildirimli kilo/boy → Çocuk Sağlığı Servisi kayıtlarıyla valide (intraclass korelasyon p<0.001)
- **Kayıt (registry) no ve protokol uyumu:** n/a (gözlemsel kohort; etik kurul Linköping onayı)

### Eksklüzivite sınıfı + SES işleme + sibling durumu (VA-164 zorunlu)
- **Eksklüzivite sınıfı:** EKSKLÜZİV — bu dalgadaki nadir gerçek-exclusive kayıtlarından (short <4ay vs ≥4ay); any-süre ayrıca tanımlayıcı. VA-164'ün "exclusive-months" boşluğunu kısmen dolduran tek null.
- **SES işleme:** GENİŞ — adj-set: tek-ebeveyn, anne/baba yaşı (>35/>37), kardeş sayısı, anne/baba BMI (>25 kesimi + >30 analizi), anne/baba üniversite, anne/baba sigara, ebeveyn yurtdışı-doğum (Tablo 2/3). Kısa-eksklüziv SES-patterningli: tek-ebeveyn AOR 2.10, anne-üniversite 0.74, anne-BMI>30 1.07.
- **Sibling tasarımı:** YOK (aile-içi kontrol yok; SES-kovaryat ayarına dayanır)

## VERİ  ⟵ *sayılar; yorum yok*

| Sonlanım | Kısa-eksklüziv (<4ay) | Uzun-eksklüziv (≥4ay ref) | Mutlak fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|
| 5y obezite (HAM, basit lojistik) | OR 1.44 | 1.0 ref | — | (1.00, 2.07), p=0.050 sınırda | metin |
| 5y obezite (ADJ, çoklu lojistik, N=3654) | AOR 1.22 | 1.0 ref | — | (0.81, 1.83), p=0.341 NULL | Tablo 3 |
| 5y obezite — anne sigara (aynı modelde TEK anlamlı) | AOR 1.72 | — | — | (1.00, 2.93), p=0.048 | Tablo 3 |
| 5y prevalans (kohort) | overweight %12.9 (erkek %11.3/kız %14.6), obezite %4.3 (erkek %3.6/kız %4.8) | — | — | — | metin + Tablo 1 |

**SES-patterning (Tablo 2, N=3386, kısa-eksklüziv belirteçleri):**
| Belirteç | AOR (kısa-eksklüziv) | %95 CI | p |
|---|---|---|---|
| Anne BMI>30 | 1.07 | (1.05, 1.09) | <0.001 |
| Tek ebeveyn | 2.10 | (1.43, 3.09) | <0.001 |
| Anne sigara | 1.43 | (1.05, 1.95) | 0.023 |
| Anne üniversite | 0.74 | (0.61, 0.90) | 0.003 |
| Baba üniversite | 0.73 | (0.58, 0.92) | 0.008 |
| Baba >37y | 0.74 | (0.55, 0.99) | 0.045 |
| Baba BMI>30 | 1.00 | (0.99, 1.01) | 0.330 ns |

- **Dağılım ölçüsü:** %95 CI + p (AOR/OR); SD'ye çevrim n/a (lojistik)
- **Baz değer (baseline) ve mutlak ölçek:** 3.ay %78.4 eksklüziv (yüksek-prevalans İsveç); medyan eksklüziv 4 ay (IQR yayılımı 1=4, 3=6 notasyonu); ham OR 1.44 (alt-sınır 1.00 — bıçak-sırtı)
- **Doz–yanıt (K4):** ikili kesim (<4 vs ≥4) + medyan-tanımlayıcı; monotonik eğri YOK (sürekli-doz analizi yapılmadı — çözünürlük zayıf)
- **Zaman seyri:** tek sonlanım (5y); 4-yaş/erken-ters-nedensellik penceresi dışlanmadı
- **Etki büyüklüğü (standardize):** bildirilmedi; adj OR 1.22 CI genişliği ~1.0 (0.81–1.83) — yön koruyucu-değil (≥1) ama ns
- **Dropout / kayıp veri:** doğum 16,058 → 5y 7,356 (%54 kayıp); bırakanlar daha genç/düşük-eğitimli/sigara-içen/tek-ebeveyn/yurtdışı-doğumlu (Tablo 1) → uzun-emzirenlerin aşırı-temsili + düşük-SES obezite-riskinin eksik-temsili (null-yönünde seçim-şüphesi İKİ-yönlü not edildi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Figür yok (tablo-makale); yazarlar DXA-karşı-notu veriyor (Toschke 2007 ALSPAC-DXA koruyucu buldu — ölçüm-tartışması)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Eksklüziv-emzirmede bile ham-sınırda ilişki (OR 1.44, p=0.050) SES-ayarıyla tamamen silindi (AOR 1.22, p=0.341); modelde ayakta kalan tek değişken anne sigarası. Yüksek-emzirme-prevalanslı İsveç'te bile eksklüziv-doz koruması yok.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Eksklüziv-süreklilik sorusunu KAPATMAZ — ikili kesim (<4/≥4) doz-çözünürlüğü zayıf, CI geniş (0.81–1.83 üst-sınırı klinik-anlamlı etkiyi dışlamaz); Vad-2025 (n=319, sürekli-ay, null) ile aynı yönde ama ikisi de güç-sınırlı.
- **Nedensellik etiketi (K6):** KORELE-null (adj) · **Gerekçe:** ham-sınırda sinyalin kovaryat-ayarıyla silinmesi + geniş-CI; nedensel-sıfır iddiası RCT'ye (PROBIT) bırakılır.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil; hızlı-kilo-alan bebeğin erken-formüle-geçişi dışlanmadı (yazarlar tartışmıyor).
- **İnsana çeviri mesafesi:** tek bölge (Güneydoğu-İsveç), 1997–99 doğumları; ebeveyn-bildirimi (valide edilmiş); DXA-adiposite yok (BMI-Cole).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Eksklüziv emzirmenin kilo-gelişimini etkileme ihtimali dışlanamaz, ancak 5 yaşta obeziteye karşı korumuyor gibi görünüyor. ... Obeziteyi önlemek için başka önlemler daha önemli olabilir." + "düşük güçten kaynaklandığını düşünmüyoruz (klinik-anlamlı etki olsaydı yakalardık)."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** "güç yeterli" iddiası CI-genişliğiyle (0.81–1.83) gerilimli — OR~1.5'e kadar etki dışlanamaz; güç-iddiası veride hesaplanmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ikili doz-kesimi (sürekli-ay analizi yok); %54 izlem-kaybı + SES-seçimli dropout; DXA yok (BMI-Cole); ters-nedensellik kontrolsüz.
- **İstatistik sorunlar:** ham p=0.050 bıçak-sırtı (çoklu-test yok ama tek-hipotezde bile sınır); adj-CI geniş; tek-anlamlı-kalan (sigara) p=0.048 — yazarların "tek faktör" vurgusu kendisi sınırda.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Swedish Milk (Svensk Mjölk — süt-endüstrisi) + Novo Nordisk Vakfı + kamu fonları; COI yok beyanı. Not: endüstri-fonuna RAĞMEN null bulunması, null-yönünde fon-biası şüphesini azaltır.
- **Tekrarlanabilirlik (K10):** Vad 2025 (İsveç, sürekli-ay, null) + Burdette 2006 (ABD, 5y-adiposite null, PMID 16522900) + Burke 2005 (Avustralya, attenüe-null) ile yön-tutarlı; Toschke 2007 (ALSPAC-DXA, koruyucu) ile ölçüm-gerilimli.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum doldurur — aday: eksklüziv-dozda koruyucu emzirme iddiası; adj-null + SES-patterning)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Burdette 2006 Am J Clin Nutr (PMID 16522900 — 5y-adiposite null); Burke 2005 J Pediatr (PMID 16027696 — Avustralya longitudinal attenüasyon); Toschke 2007 Am J Clin Nutr (PMID 17556696 — ALSPAC DXA koruyucu, karşı-kutup ölçüm-tartışması için).
- **Açtığı veri açığı:** eksklüziv-ay (sürekli) + SES + sibling-FE üçlüsünü bir arada taşıyan tasarım yok
