# ÇALIŞMA KAYITLARI — T292 K5a ALEYHTE DALGA (sabit-etki / negatif-kontrol)

> Tur: T292 K5a ALEYHTE. Tez: "UPF-etkisi paylaşılan-aile/çevreden BAĞIMSIZDIR" — adversarial tarama, bu tezi destekleyen EN GÜÇLÜ tasarımı arar (ikiz/kardeş-sabit-etki, negatif-kontrol).
> Sorgu (lehte dalgadan BAĞIMSIZ, damga 2026-11-04): `TITLE_ABS:(ultra-processed) AND TITLE_ABS:(twin OR sibling OR "fixed effect" OR "negative control")` (Europe PMC REST) + web taraması.
> Europe PMC hitCount (dar sorgu): **11** (2026-11-04, REST `resultType=core`, `hitCount:11` doğrulandı).
> Genişletme sorgusu: `"ultra-processed" AND (twin OR sibling) AND (obesity OR BMI)` → **hitCount:373**, ilk 25 tarandı — UPF-obezite için aile-içi kayıt yok.
> KURAL uyumu: figürler ve supplementler, asla abstract. Bu taramada tam-metine GİRİLMEDİ → aşağıdaki eleme abstract/özet düzeyindedir, **taslak tarama**dır, iddia üretmez. Aleyhte sütun bu dosyanın GÖVDESİDİR.
> Kapsam notu: maruziyet = UPF (NOVA), sonlanım = obezite/BMI/adipozite, tasarım = aile-içi karşılaştırma (ikiz/kardeş discordant, within-pair fixed-effect) VEYA epidemiyolojik negatif-kontrol (outcome/exposure).
> H01 kapı eşlemesi: **tanımlama** = paylaşılan-aile/çevre confoundundan bağımsız UPF-etkisi tanımlanabilir mi?

---

## TARAMA SONUCU: YOK

Dar sorgunun 11 kaydının tamamı elendi. Geniş sorgunun ilk 25'i + web'in en yakın vekilleri de UPF-maruziyeti × obezite-sonlanımı × aile-içi-tasarım üçlüsünü aynı anda karşılamıyor.

| # | Europe PMC dar-sorgu kaydı | Neden elendi (D/E + K6/K7 notu) |
|---|---|---|
| 1 | PMID:42545817 — Epilepsili çocuklarda diyet paternleri, kardeş-kontrollü (aynı ev) | Maruziyet UPF-değil (epilepsi-diyet kalıbı), sonlanım obezite-değil. Kardeş tasarım var ama tez-dışı. D:uygunsuz · E:— · K6:— · K7:— |
| 2 | PMID:42514360 — Vegan/vejetaryen derleme (Landry ikiz-denemesine atıf) | Birincil veri yok (D0 derleme). Atıflanan Landry ikiz-denemesi UPF-maruziyeti taşımaz (aşağıya bak). |
| 3–4 | PMID:37803736 (+preprint kopyası) — farede bitki-eti işlenme derecesi; "negative control group" = laboratuvar kontrol grubu | Epidemiyolojik negatif-kontrol DEĞİL. Model: fare, sonlanım ağırlık+inflamasyon ama maruziyet bitki-eti/kırmızı-et, NOVA-UPF vekili değil; aile-içi tasarım yok. |
| 5 | PMID:39363048 — Gemini ikiz kohortu, toddlerhood→mid-childhood UPF alımı (%46,9→%59,4) | İkiz kohort VAR ama within-pair UPF-obezite analizi YOK (tanımlayıcı + nutrient-korelasyonu). Tez-testi yok. |
| 6 | PMID:37989797 — EPIC UPF→HNC/OAC, adipozite-aracılıklı + **accidental death negatif-kontrol outcome** | Tek gerçek negatif-kontrol tasarımı BU, ancak sonlanım kanser; adipozite ARACI. UPF→accidental-death pozitifliği confound şüphesi doğurur (aleyhteye dolaylı destek) ama UPF-obezite aile-bağımsızlığını TEST ETMEZ. D3 · K6:KORELE · K7:negatif-kontrol outcome pozitif → ayrıştırıcı değil. |
| 7 | PMID:39286398 — UPF-CVD (NHS/NHSII/HPFS + meta) | Aile-içi/negatif-kontrol yok. |
| 8 | PMID:36073156 — Market-konsantrasyon × UPF-satışı | Ekolojik; obezite-sonlanımı ve aile-tasarımı yok. |
| 9 | PMID:38867156 — Junk-food × mental-sağlık meta | Sonlanım obezite-değil; tasarım-yok. |
| 10 | PMID:38758298 — HS × UPF ekolojik korelasyon + melanom negatif-kontrolü | Sonlanım HS; melanom-negatif-kontrol UPF-obeziteyi test etmez. |
| 11 | PMID:34176551 — Düşük-doğum-ağırlıklı bebeklerde leptin/adiponektin; %87,6 UPF-tüketimi; 25 ikiz gebelik | İkiz bilgisi kovaryat düzeyinde; within-pair UPF-obezite analizi yok. |

---

## EN YAKIN VEKİLLER (web — tamamı ELENDİ, tez-testi değil)

| Vekil | Künye | Neden tez-kaydı olamaz |
|---|---|---|
| OBCT ikiz Reagan—çevre | Silventoinen vd. 2026 Health & Place (DOI:10.1016/j.healthplace.2026.103631, n=11.152 ikiz) + Dutch Twin Registry 2026 Obesity Facts (DOI:10.1159/000551733, n=2.764) | MZ within-pair OBCT→BMI SIFIRLANIR (0,03 [−0,03,0,09]; −0,02 [−0,15,0,11]) — familial-confound DEMONSTRASYONU, ancak maruziyet **mahalle-OBCT indeksi**, UPF-alımı değil. UPF-bağımsızlık tezi için kullanılamaz; tam tersine "çevre-etkisi aileyle confound" emsali olarak lehte-dalgaya karşı okunur. |
| Landry ikiz-denemesi (TwiNS) | Gardner/Landry vd. 2023 JAMA Network Open, PMID:38032644, 22 MZ çifti, 8 hafta vegan vs omnivor | Gerçek ikiz-randomizasyon VAR, kilo-farkı VAR (−1,9 kg [−3,3,−0,6]), ancak **iki kol da sağlıklı/minimal-işlenmiş** ("choose minimally processed foods"); UPF-maruziyeti manipüle edilmedi. UPF-etkisi testi değil. D1-ikiz ama E:UPF-dışı. |
| I.Family kardeş-içi | NMCD 2019, n=1.209 kardeş çifti + 85 ikiz; within-pair MVPA/enerji-alımı ↔ BMI-z | Aile-içi tasarım VAR, enerji-alımı–BMI ilişkisi aileden bağımsız KALIR — ancak maruziyet **toplam-enerji/MVPA**, NOVA-UPF değil. |
| ALSPAC PGS×UPF | BMC Medicine 2026 (DOI:10.1186/s12916-026-04764-5), n=3.061, 7y→24y | UPF→BMI +0,21 [0,05,0,37]/%10-enerji; etki YALNIZCA yüksek-BMI-PGS'de (+0,74 [0,07,1,42]), etkileşim +0,19 [0,02,0,36]. Genetik-bağımlılık gösterir — **bağımsızlık tezine KARŞI** yönde; ayrıca kardeş-sabit-etki yok. |

---

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** SORGULANAN dar-tasarım sınıfında (UPF × obezite × ikiz/kardeş-sabit-etki veya negatif-kontrol) Europe PMC'de **kayıt YOK**. En yakın gerçek negatif-kontrol (EPIC accidental-death, PMID:37989797) UPF-obeziteyi değil UPF-kanseri test eder ve pozitifliğiyle confound şüphesini büyütür. En yakın ikiz-tasarım (Landry PMID:38032644) UPF'yi manipüle etmez; en yakın ikiz-gözlem (Gemini PMID:39363048) within-pair test yapmaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "YOK" sonucu UPF'nin etkisiz olduğunu GÖSTERMİYOR — yalnızca **tanımlama-boşluğunu** gösterir: paylaşılan-aile/çevreden bağımsızlık iddiası bu tasarım sınıfıyla henüz test edilmemiş.
- **Nedensellik etiketi (K6):** TEST EDİLEMEDİ (uygun kayıt yok) · **Gerekçe:** KORELE/GEREKLİ/YETERLİ atfı için within-pair veya negatif-kontrol verisi gerekir; mevcut değil.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — AYRILTIRILMADI. Ayrıştırıcı veri YOK (bu, boşluğun ta kendisidir).
- **İnsana çeviri mesafesi:** kavram uygulanmaz (kayıt yok).
- **Doz (E):** oran kurulamaz (maruziyet-yok).
- **D kodu:** D0 — bu dosya birincil kayıt değil, **boş-küme tarama kaydı**dır.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** yok (kayıt yok).
- **Veriyle uyumlu mu:** — · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** bu dosya tam-metine girmedi (taslak tarama); geniş-sorgunun 373 kaydının yalnızca ilk 25'i + web tarandı; geri-kalan 348 başlık taranmadı — tam-sistematik derleme DEĞİL.
- **İstatistik sorunları:** yok-kümede güç/CI kavramı uygulanmaz.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** uygulanamaz.
- **Tekrarlanabilirlik (K10):** sorgu-dizgisi yukarıda; Europe PMC REST ile tekrarlanabilir.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (boş-küme).
- **Bu çalışmanın zayıflattığı iddia(lar):** "UPF-etkisi paylaşılan-aile/çevreden BAĞIMSIZDIR" tezinin **tanımlanmış-kanıta-dayalı** okuması (T292 VA-180 H01 killer-question bağlamı; T285 ayar-sıfırlaması ve T288 kompanzasyon dalgalarıyla birlikte okunmalı).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Gemini ikiz-kohortunda within-pair UPF-BMI analizi var mı (ara-yayın taraması); Landry TwiNS diyet-UPF kodlaması NOVA ile yeniden-kodlanabilir mi; EPIC-negatif-kontrol mantığının UPF-obeziteye taşınması.
- **Açtığı veri açığı:** ikiz/kardeş-discordant UPF (NOVA-günlük) × BMI within-pair + prasentif-negatif-kontrol outcome'lu prospektif kohort — **T292 tanımlama-boşluğu**.

---

## DALGA-ÖZETİ (K5a ALEYHTE — bu dosyanın GÖVDESİ burasıdır)

- Dar-sorgu 11/11 elendi; geniş-sorgu ilk-25'te uygun kayıt yok; web'in 4 vekili (OBCT-ikiz ×2, Landry-ikiz, I.Family-kardeş, ALSPAC-PGS) tez-ölçütünü karşılamıyor (UPF-maruziyeti yok veya within-pair test yok veya etki genetik-bağımlı).
- **Tasarım hükmü: YOK.** Bu, aleyhte dalganın başarısızlığı değil, **tanımlama-boşluğunun kanıtıdır**: bağımsızlık tezi ikiz/kardeş-sabit-etki veya negatif-kontrol ile henüz sınanmamış.
- Kayıt tarixi/kaydeden: 2026-11-04 / T292 K5a ALEYHTE (adversarial tarama).
