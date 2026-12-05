# ÇALIŞMA KAYDI — VA-164 (emzirme zaman-kapısı) · K5b karşı-kanıt

> Kural K1: VERİ bölümü sayılarla dolduruldu. Sibling/RCT üstü nedensel hiyerarşi testi — iddia üretmez, ana oturum hükmeder.
> Europe PMC sorgusu (2026-11-04): TITLE_ABS:(breastfeeding OR "infant formula") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(confounding OR socioeconomic OR "maternal education") — 492 hit; bu kayıt ilk-eleme isabetlerdendir.

---

## KÜNYE
- **Başlık:** What are the causal effects of breastfeeding on IQ, obesity and blood pressure? Evidence from comparing high-income with middle-income cohorts.
- **Yazarlar / yıl / dergi:** Brion MJ, Lawlor DA, Matijasevich A, Horta B, Anselmi L, Araújo CL, Menezes AM, Victora CG, Davey Smith G / 2011 / Int J Epidemiol 40(3):670–680
- **DOI / PMID:** 10.1093/ije/dyr020 / PMID 21349903 (Europe PMC doğrulandı 2026-11-04; PMCID PMC3147072, açık erişim)
- **Tam metne erişildi mi:** evet (PMC tam metin + Tablo 1–4 + Fig 1–2)
- **Supplement okundu mu:** hayır (Supp Table S1–S2 dosya olarak açılmadı; içerikleri ana metinde özetli — S1 maksimal-örneklem RII, S2 düşük-doğum-ağırlığı tabakalaması)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / counter-evidence-subagent (VA-164)

## SINIFLANDIRMA (öneri — ana oturum atar)
- **D kodu:** D-öneri (HIC–LMIC kohort-karşılaştırma, doğal konfounding-yapı kontrastı) · **Gerekçe:** bireysel-veriyle standardize analiz, ALSPAC (N≃5000) + Pelotas 1993 (N≃1000) + 5-LMIC COHORTS meta-analizi (N>10.000)
- **E kodu:** E-öneri · **Gerekçe:** kullanılan doz = emzirme süresi kategorisi (0–<1 / 1–<3 / 3–<6 / ≥6 ay) ; insanda ölçülen aralık = ALSPAC 9 yaş BMI, Pelotas 11 yaş BMI ; oran = n/a (gözlemsel)
- **İlgili katman(lar):** L-öneri (SES-seçilim/konfounding katmanı)
- **İlgili hipotez kartı/kartları:** H20-öneri (emzirme zaman-kapısı)
- **Rakip model bağlantısı:** M-OBS (gözlemsel pozitifliğin SES-seçilimi açıklaması)

## TASARIM
- **Model sistemi:** insan popülasyonu; ALSPAC (İngiltere, yüksek-gelir, 1991–92 doğumlular) + Pelotas 1993 (Brezilya, orta-gelir) + COHORTS 5-LMIC meta-analizi + doğrulama için PROBIT RCT
- **n:** toplam ALSPAC analiz 5193 (KB) / 4852 (BMI) / 4891 (IQ) ; Pelotas 1083 / 1085 / 506 ; **biyolojik replikat** n/a / teknik replikat n/a
- **Süre:** ALSPAC 7 yaş (KB), 9 yaş (BMI), 4/8 yaş (IQ); Pelotas 11 yaş (BMI/KB), 4 yaş (IQ alt-örneklem)
- **Maruziyet / müdahale:** emzirme süresi (grup aylar; asla + <1 ay birleştirildi — Pelotas'ta asla-emzirme %3)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** 0–<1 ay referans kategorisi; ülkeler-arası kontrast = konfounding-yapı kontrolü
- **Randomizasyon:** yok (gözlemsel; RCT ile dış-doğrulama) · **Körleme:** n/a
- **Birincil sonlanım (önceden belirlenmiş):** çocuk SBP, DBP, BMI, IQ
- **Ölçüm yöntemi:** klinik boy-kilo (ALSPAC 9y klinikleri; Pelotas 11y ev ziyareti); KB çocuk манşonu
- **Kayıt (registry) no ve protokol uyumu:** n/a (gözlemsel kohort; analiz planı Methods'ta tanımlı, SII/RII eşitsizlik indeksleri)

### Eksklüzivite sınıfı + SES işleme + sibling durumu (VA-164 zorunlu)
- **Eksklüzivite sınıfı:** KISMEN — süre kategorileri (herhangi-emzirme); 2.ay eksklüzivite prevalansı raporlu (Pelotas %65.7 vs ALSPAC %38.3)
- **SES işleme:** DÖRT GÖSTERGEYLE STANDARDİZE (aile geliri, anne eğitimi, baba eğitimi, mesleki sınıf) + SII/RII eşitsizlik indeksi; tüm modeller cinsiyet + 4 SES göstergesi (+KB'de boy) düzeltmeli
- **Sibling tasarımı:** YOK — ancak sibling-mantığının kohort-seviye karşılığı (yazarlar sibling/twin/Mendelian yöntemlerle aynı ailede sayıyor, Ref 4–10)

## VERİ  ⟵ *sayılar; yorum yok*

**SES gradyanı — 3.ayda emzirme RII (en-üst vs en-alt SES, OR) — Tablo 2:**

| SES göstergesi | ALSPAC OR (%95 CI) | Pelotas OR (%95 CI) | Oran ALSPAC/Pelotas | Kaynak |
|---|---|---|---|---|
| Aile geliri | 4.21 (3.43–5.16), p<0.001 | 1.15 (0.72–1.82), p=0.6 | ~3.7× | Tablo 2 |
| Mesleki sınıf | 7.49 (6.12–9.18), p<0.001 | 1.55 (0.96–2.51), p=0.08 | ~4.8× | Tablo 2 |
| Anne eğitimi | 12.96 (10.50–16.00), p<0.001 | 1.49 (0.91–2.45), p=0.1 | ~8.7× | Tablo 2 |
| Baba eğitimi | 7.31 (6.00–8.89), p<0.001 | 1.49 (0.91–2.43), p=0.1 | ~4.9× | Tablo 2 |

- Maksimal örneklemde (Supp Tablo S1, ana-metin özeti): fark 4.5–10.5× (kısıtlı örneklemde 3.5–8.5×). Fig 1a–b: 3.ay emzirmesi gelirle ALSPAC'ta dik artar, Pelotas'ta düz.

**SES–BMI gradyanının kendisi TERS YÖNLÜ — SII (en-üst vs en-alt, kg/m² farkı) — Tablo 2:**

| SES göstergesi | ALSPAC BMI farkı | Pelotas BMI farkı | Kaynak |
|---|---|---|---|
| Aile geliri | −0.53 (−0.81, −0.24) | +1.52 (+0.75, +2.28) | Tablo 2 |
| Anne eğitimi | −0.84 (−1.13, −0.56) | +1.25 (+0.39, +2.11) | Tablo 2 |
| Baba eğitimi | −0.90 (−1.18, −0.62) | +1.59 (+0.76, +2.42) | Tablo 2 |

**Emzirme-süre → BMI, kategori tahminleri (referans 0–<1 ay) — Tablo 3:**

| Kohort (n) | ≥6 ay ham β (%95 CI) | ≥6 ay adj β (%95 CI) | p-trend (ham/adj) | Kaynak |
|---|---|---|---|---|
| ALSPAC (4852), 9 yaş | −0.58 (−0.77, −0.39) | −0.46 (−0.66, −0.26) | <0.001 / <0.001 | Tablo 3 |
| Pelotas (1085), 11 yaş | +0.46 (−0.24, +1.16) | +0.40 (−0.30, +1.10) | 0.1 / 0.2 | Tablo 3 |

**Kategori-başı özet eğim + heterojenite + RCT doğrulama — Tablo 4:**

| Sonlanım | ALSPAC β (%95 CI) | Pelotas β (%95 CI) | Heterojenite p | PROBIT (RCT) fark (%95 CI) | Kaynak |
|---|---|---|---|---|---|
| SBP (mmHg) | −0.35 (−0.55, −0.14), p=0.001 | −0.13 (−0.83, +0.57), p=0.7 | 0.6 (ALSPAC–LMIC meta: <0.001) | +0.2 (−2.9, +3.3) | Tablo 4 |
| DBP (mmHg) | −0.16 (−0.31, −0.01), p=0.04 | +0.05 (−0.50, +0.60), p=0.9 | 0.5 (LMIC meta: 0.005) | +0.2 (−1.8, +2.2) | Tablo 4 |
| BMI (kg/m²) | −0.16 (−0.22, −0.09), p<0.001 | +0.14 (−0.07, +0.36), p=0.2 | 0.009 (LMIC meta: <0.001) | +0.1 (−0.2, +0.3) | Tablo 4, Fig 2 |
| IQ | +0.97 (+0.62, +1.32), p<0.001 | +1.97 (+0.88, +3.05), p<0.001 | 0.5 / 0.09 (tutarlı) | +5.9 (−1.0, +12.8) | Tablo 4 |

- **Dağılım ölçüsü:** %95 CI (lineer regresyon; SII/RII dahil)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Tablo 3 ham ortalamalar: ALSPAC 0–<1ay 17.95 → ≥6ay 17.37 kg/m²; Pelotas 0–<1ay 18.5 → ≥6ay 18.9 kg/m² (ters yön)
- **Doz–yanıt (K4):** 4 süre basamağı; ALSPAC'ta monotonik negatif eğim, Pelotas'ta eğim YOK/TERS (doz-etki yapıya bağımlı → biyolojik doz-yanıt değil)
- **Zaman seyri:** tek-kesit yaş (7/9/11); kohortlar-arası tutarlılık LMIC meta-analiziyle güçlendirildi (Fig 2b)
- **Etki büyüklüğü (standardize):** bildirilmedi; BMI kategori-başı −0.16 kg/m² (klinik olarak küçük)
- **Dropout / kayıp veri:** ALSPAC emzirme verisi 10,665 çocuktan analize ~5,000 (%~50 kayıp); Pelotas emzirme 1,419 → analiz ~1,085; yazarlar maksimal-örneklem duyarlılığında SES-emzirme ilişkisinin değişmediğini raporladı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 gelir-grubuna göre prevalans eğrileri; Fig 2a–b kohortlar-arası etki-karşılaştırma orman-grafiği

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Emzirme–BMI/KB ilişkisi yalnızca emzirmenin SES-patternli olduğu kohortta (ALSPAC) var; SES-patterning yokken (Pelotas) ve RCT'de (PROBIT) yok. SES–BMI gradyanının kendisi iki ülkede ters işaretli — konfounding yapısı tersine dönünce "koruma" kayboluyor/ters dönüyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Emzirme tamamen etkisizdir" kanıtı değil — IQ ilişkisi HER İKİ yapıda da tutarlı (nedensel sinyal IQ'ya özgü olabilir); BMI/KB için sıfır-hipotezi RCT'ye bırakılır.
- **Nedensellik etiketi (K6):** KORELE (ALSPAC) → NULL (Pelotas + RCT) · **Gerekçe:** SES düzeltmesine RAĞMEN ALSPAC'ta kalan etki, konfounding-yapısı farklı toplumda tekrarlanmıyor = rezidüel konfounding imzası.
- **Ters nedensellik kontrolü (K7):** kısmen — düşük-doğum-ağırlığı tabakalaması etkileşimsiz (Supp Tablo S2 özeti: SBP p=0.6, DBP p=0.8, IQ p=0.96); bebek-kilo-alımı→beslenme yolu kohort tasarımda açık kalır.
- **İnsana çeviri mesafesi:** doğrudan insan verisi; genelleme HIC↔LMIC arası formül-kompozisyonu ve bakım farklarıyla sınırlı (yazarlar tartıştı).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "While reported associations of breastfeeding with child BP and BMI are likely to reflect residual confounding, breastfeeding may have causal effects on IQ." + Key messages: BMI/KB ilişkileri rezidüel konfoundingi yansıtıyor olabilir.
- **Veriyle uyumlu mu:** evet · **Fark nerede:** BMI heterojenitesi güçlü (p=0.009/<0.001); SBP/DBP ALSPAC–Pelotas heterojenitesi güçsüzlükten anlamsız (p=0.5–0.6), LMIC-metasıyla anlamlı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Pelotas analiz n'si küçük (~1,085 vs ~4,852 — yazarlar güçsüzlüğü kabul ediyor); ölçüm yaşları farklı (9 vs 11 yaş); formül-kompozisyonu ülkeler-arası farklı olabilir (yazarların alternatif açıklaması, RCT tutarlılığıyla zayıflatıldı).
- **İstatistik sorunlar:** çoklu sonlanım düzeltmesiz; small-Pelotas'ta kategorik tahmin CI'ları geniş.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** MRC, Wellcome Trust, Bristol Üniv.; çıkar çatışması: yok (deklare).
- **Tekrarlanabilirlik (K10):** COHORTS 5-LMIC meta-analiziyle dış-tekrar tutarlı; PROBIT RCT ile yön-tutarlı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum doldurur — aday: süt-içeriği/programlama yoluyla BMI koruması iddiası)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** COHORTS konsorsiyum meta-analizi (Ref 15, N>10.000, BMI/KB heterojenite p<0.001); PROBIT 16-yaş izlemi (Martin 2017); Filipinler kohortu (Ref 28, ters-SES-yapıda IQ pozitifliği)
- **Açtığı veri açığı:** ters-SES-yapılı toplumda eksklüziv-ay dozuyla sibling-tasarım bir arada yok
