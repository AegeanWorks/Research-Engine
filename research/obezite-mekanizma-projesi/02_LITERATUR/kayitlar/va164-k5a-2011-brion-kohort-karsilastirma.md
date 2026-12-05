# ÇALIŞMA KAYDI — VA-164 (emzirme zaman-kapısı) · COUNTER-EVIDENCE (va164-k5a)

> Kural K1: VERİ bölümü sayılarla dolduruldu. SES-açıklamalı null — KURAL 3 bayrağı adayı: aynı maruziyet, SES-patterning yoksa etki yok. İddia üretmez, ana oturum hükmeder.
> Sorgu damgası (Europe PMC REST + web, 2026-11-04): TITLE_ABS:(breastfeeding OR "breast feeding") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association" OR sibling). PROBIT/Colen yinelenmedi.

---

## KÜNYE
- **Başlık:** What are the causal effects of breastfeeding on IQ, obesity and blood pressure? Evidence from comparing high-income with middle-income cohorts
- **Yazarlar / yıl / dergi:** Brion MJ, Lawlor DA, Matijasevich A, Horta B, Anselmi L, Araújo CL, Menezes AM, Victora CG, Smith GD / 2011 / Int J Epidemiol 40(3):670–680
- **DOI / PMID:** 10.1093/ije/dyr020 / PMID 21349903 (Europe PMC doğrulandı 2026-11-04; PMCID PMC3147072, açık erişim CC BY-NC)
- **Tam metne erişildi mi:** evet (açık erişim; Fig 1–2 + Tablo 1–4 okundu)
- **Supplement okundu mu:** hayır (DC1 ek-dosya: Tablo S1–S2 okunmadı; ana-metin tabloları yeterli)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / counter-evidence-subagent (va164-k5a)

## SINIFLANDIRMA (öneri — ana oturum atar)
- **D kodu:** D-öneri (çapraz-kohort nedensel-çıkarım: farklı-konfounding-yapılı iki kohort + LMIC meta-konsorsiyum + RCT üçgenlemesi) · **Gerekçe:** ALSPAC (n~5000, güçlü SES-patterning) vs Pelotas 1993 (n~1000, patterning yok) + COHORTS 5-LMIC meta (n>10,000) + PROBIT RCT validasyonu
- **E kodu:** E-öneri · **Gerekçe:** kullanılan doz = herhangi-emzirme süresi (grup-ay: 0–<1 ref, 1–<3, 3–<6, ≥6) ; insanda ölçülen aralık = İngiltere 1991–92 + Brezilya 1993 doğum kohortları, BMI 9/11 yaş ; oran = n/a (gözlemsel)
- **İlgili katman(lar):** L-öneri (SES-seçilim/konfounding katmanı)
- **İlgili hipotez kartı/kartları:** H20-öneri (emzirme zaman-kapısı)
- **Rakip model bağlantısı:** M-OBS (Batı kohortlarındaki koruyucu etkinin rezidüel-SES-konfoundingi açıklaması)

## TASARIM
- **Model sistemi:** insan popülasyonu; iki prospektif doğum kohortu — ALSPAC (İngiltere, 1991–92, n analiz: BMI 4,852 / SBP-DBP 5,193 / IQ 4,891) + Pelotas 1993 (Brezilya, n analiz: BMI 1,085 / SBP-DBP 1,083 / IQ 506)
- **n:** toplam ~5,900 analiz (ALSPAC ~4,850 + Pelotas ~1,085 BMI kolu) ; grup başına 4 doz-kategorisi ; **biyolojik replikat** n/a / teknik replikat tek-ölçüm
- **Süre:** doğum–9/11 yaş (BMI: ALSPAC 9y, Pelotas 11y; BP 7y/11y; IQ 8y/4y)
- **Maruziyet / müdahale:** emzirme süresi (grup-ay); never + <1ay birleştirildi (Pelotas'ta never %3 + yanlış-sınıflama)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** 0–<1ay kategorisi (referans); kohortlar birbirinin kontrolü (farklı SES-patterning)
- **Randomizasyon:** yok (gözlemsel) + RCT ile validasyon (PROBIT Belarus) · **Körleme:** n/a
- **Birincil sonlanım (önceden belirlenmiş):** BMI (kg/m²) + SBP/DBP + IQ (üçlü panel; BMI bu kaydın odağı)
- **Ölçüm yöntemi:** klinik/ziyaret ölçümleri (ALSPAC yıllık klinik, Pelotas 11y ev-ziyareti); IQ: ALSPAC WISC-benzeri 8y, Pelotas 4y alt-örneklem (n=614→analiz 506)
- **Kayıt (registry) no ve protokol uyumu:** n/a (gözlemsel kohortlar)

### Eksklüzivite sınıfı + SES işleme + sibling durumu (VA-164 zorunlu)
- **Eksklüzivite sınıfı:** KARMA — analiz maruziyeti herhangi-emzirme süresi; eksklüziv prevalans yalnızca tanımlayıcı (Tablo 1: 2.ay eksklüziv Pelotas %65.7 vs ALSPAC %38.3; any-emzirme %96.8 vs %84.3)
- **SES işleme:** ÇİFT-KATMANLI — (i) her kohortta 4 SES göstergesiyle adj (aile geliri, anne/baba eğitimi, mesleki sınıf + cinsiyet; BP'de boy); (ii) konfounding-YAPISI karşılaştırması: emzirmenin SES-patterningi ALSPAC'ta güçlü / Pelotas'ta yok (RII gelir: 4.21 vs 1.15) + SEP→BMI yönü TERS (ALSPAC negatif, Pelotas pozitif). Adj-sonrası ALSPAC etkisi kaldı, Pelotas'ta yok → yazar: rezidüel-konfounding.
- **Sibling tasarımı:** YOK (yerine çapraz-kohort + RCT üçgenlemesi; yöntem-savunusu sibling-literatürüne atıf yapıyor)

## VERİ  ⟵ *sayılar; yorum yok*

| Sonlanım (adj model) | ALSPAC | Pelotas | Heterojenite | Kaynak |
|---|---|---|---|---|
| BMI ≥6ay vs ref (ham ort) | 17.37 vs 17.95 (−0.58) | 18.9 vs 18.5 (+0.46) | — | Tablo 3 |
| BMI ≥6ay vs ref (adj β) | −0.46 (−0.66,−0.26), Ptrend<0.001, n=4852 | +0.40 (−0.30,1.10), Ptrend 0.2, n=1085 | P-het 0.009 | Tablo 3 + metin |
| BMI kategori-başı özet (adj) | −0.16 (−0.22,−0.09) p<0.001 | +0.14 (−0.07,0.36) p=0.2 | P-het 0.009 | Tablo 4 |
| BMI PROBIT RCT validasyonu (müdahale–kontrol) | — | — | +0.1 (−0.2,0.3) — NULL | Tablo 4 |
| ALSPAC vs COHORTS-LMIC meta (n>10k) | — | — | SBP p<0.001, DBP p=0.005, BMI p<0.001 | metin + Fig 2b |
| SES-patterning: gelir-RII (3.ay emzirme) | 4.21 (3.43,5.16) p<0.001 | 1.15 (0.72,1.82) p=0.6 | — | Tablo 2, Fig 1 |
| SES-patterning: anne-eğitim RII | 12.96 (10.50,16.00) | 1.49 (0.91,2.45) | — | Tablo 2 |
| SEP→BMI yönü (SII, gelir) | −0.53 (−0.81,−0.24) yüksek-SEP düşük-BMI | +1.52 (0.75,2.28) yüksek-SEP YÜKSEK-BMI | yön TERS | Tablo 2 |
| Spesifisite IQ (adj ≥6ay): ALSPAC +2.90 (1.82,3.98); Pelotas +5.65 (2.02,9.27) — İKİSİNDE de pozitif | tutarlılık P-het 0.5/0.09 | Tablo 3 |

- **Dağılım ölçüsü:** %95 CI + Ptrend (lineer trend kategori-başı)
- **Baz değer (baseline) ve mutlak ölçek:** ALSPAC ref-BMI 17.95 (9y), Pelotas ref-BMI 18.5 (11y); ≥6ay prevalansı benzer (%33.9 vs %35.3 — doz-dağılımı eşdeğer, sonuç farklı)
- **Doz–yanıt (K4):** 4 doz-kategorisi; ALSPAC'ta monotonik negatif (−0.13/−0.35/−0.46), Pelotas'ta monotonik DEĞİL (−0.12/−0.42/+0.40)
- **Zaman seyri:** tek-ölçüm sonlanımları (9y/11y BMI); latans yok
- **Etki büyüklüğü (standardize):** bildirilmedi; ALSPAC kategori-başı −0.16 kg/m² (~4 kategori ≈ −0.5)
- **Dropout / kayıp veri:** ALSPAC emzirme-verisi 10,665 → analiz ~4,850 (%55 kayıp); Pelotas emzirme 1,419 → BMI-analiz 1,085; yazarlar maksimal-vs-restricted RII karşılaştırmasıyla seçim-biasını test etti (benzer, fark daha da büyüdü)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 (gelir-emzirme gradyanı: ALSPAC dik, Pelotas düz); Fig 2a/b (kohort-karşılaştırma orman-grafiği, Tablo 4 sayılarıyla aynı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aynı doz-dağılımına rağmen emzirme-BMI ilişkisi SADECE SES-patterning'li kohortta (ALSPAC −0.16/kategori) var; patterning'siz kohortta (Pelotas +0.14, P-het 0.009) ve 5-LMIC meta-analizinde (P-het<0.001) yok; PROBIT RCT (+0.1, null) kohort-karşılaştırma çıkarımını doğruluyor. IQ her iki kohortta da pozitif → etki SES-artefaktına özgü DEĞİL, sonlanıma özgü (BMI/BP çöküyor, IQ yaşıyor).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Emzirme işe yaramaz" kanıtı değil — IQ için nedensel etkiyi DESTEKLİYOR (bu kayıt obezite-korumasına karşıdır, emzirmeye topyekün karşı değil); Pelotas tek-başına güçsüz (n~1000, P-het ALSPAC–Pelotas SBP/DBP'de ns) — güç COHORTS-meta (P-het<0.001 üç sonlanımda) ile tamamlanıyor.
- **Nedensellik etiketi (K6):** KORELE (ALSPAC) → NULL (patterning'siz kohortlar + RCT) · **Gerekçe:** konfounding-yapı değişince etki kayboluyor; yön SES-gradyanıyla aynı yönde.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil bu tasarımda; ancak PROBIT-üçgenleme ters-nedenselliği de dışlıyor (randomize teşvik).
- **İnsana çeviri mesafesi:** doğrudan insan çocuk kohortları (İngiltere+Brezilya+5 LMIC + Belarus RCT); 1991–93 doğumları; bugünkü formül farkı yazar-limitasyonu olarak not edildi (etki-değiştirici adayı, IQ-tutarlılığı nedeniyle zayıf açıklama).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Emzirmenin çocuk KB ve BMI ile bildirilen ilişkileri muhtemelen rezidüel konfoundingi yansıtıyor; ancak emzirmenin IQ üzerinde nedensel etkileri olabilir."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** IQ-nedenselliği maternal-IQ rezidüel-konfoundingine açık bırakıldı (yazarlar Discussion'da kabul ediyor).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** eksklüzivite-analizi yok (any-süre); Pelotas never<%3 → ref-kategori birleştirme (0–<1ay) doz-çözünürlüğü düşürür; BMI yaşları farklı (9y vs 11y); IQ yaş/ölçüm farklı (8y vs 4y alt-örneklem).
- **İstatistik sorunlar:** ALSPAC–Pelotas ikili P-het BMI dışında ns (güç: Pelotas n~1000); yazarlar bunu COHORTS-meta ile telafi etti (üç sonlanımda P-het anlamlı); SII/RII eşitsizlik-endeksleri kohort-içi göreli — mutlak-SES karşılaştırılamaz.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** MRC + Wellcome Trust + Bristol Üniv. (kamu/akademik); COI yok beyanı.
- **Tekrarlanabilirlik (K10):** PROBIT RCT (BMI null) + Evenhouse/Colen sibling-nullları + WHO-2013 uzun-dönem-emzirme raporu ("Batı-dışı kohortlarda tekrarlanmadı" notu) ile yön-tutarlı; Brion-yöntemi Pelotas-30y IQ çalışmasında (Victora 2015 Lancet GH) IQ için tekrar-doğrulandı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum doldurur — aday: doz-yanıtlı koruyucu emzirme iddiası; SES-yapı-değişiminde kaybolma + RCT-null üçgenlemesi)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** COHORTS konsorsiyum meta-analizi (5 LMIC, n>10,000 — Brion Ref 15); Toschke 2007 ALSPAC-DXA (PMID 17556696 — DXA ile koruyucu bulan ALSPAC-içi çalışma, bu kayda karşı-kutup); Araujo 2006 Pelotas-1993 overweight (PMID 16276362 — aynı kohortun tekil null raporu).
- **Açtığı veri açığı:** eksklüziv-ay dozuyla çapraz-kohort (farklı-SES-yapılı) tasarım bir arada yok
