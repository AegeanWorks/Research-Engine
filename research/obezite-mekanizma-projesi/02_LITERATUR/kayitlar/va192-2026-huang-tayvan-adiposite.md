# ÇALIŞMA KAYDI — Huang 2026, maternal pre-pregnancy BMI ve erken çocukluk adiposite yörüngeleri (TBCS, Tayvan)

> Kural K1: VERİ bölümü Tablo 2–3 sayılarıyla dolduruldu (HAM null model → KADEME-1/2/3 merdiveni tam).
> Ayar merdiveni ana bulgudur; her tahminde rung (ham/kademe-1/2/3) yazıldı.

---

## KÜNYE
- **Başlık:** Maternal pre-pregnancy BMI and early childhood adiposity trajectories: longitudinal evidence from the Taiwan birth cohort study.
- **Yazarlar / yıl / dergi:** Huang YD, Chen HC, Huang YS, Lee MC, Yeh CJ / 2026 / BMC Public Health 26:1704
- **DOI / PMID:** 10.1186/s12889-026-26762-1 / PMID 41832455 (PMCID PMC13202776; Europe PMC ile doğrulandı)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Tablo 1–3 + Figür 1–3 okundu)
- **Supplement okundu mu:** hayır (açılmadı; Suppl Tab S1–S3 etkileşim/GEE detayı, Suppl Tab S5 E-değeri — yalnızca ana-metin özetleri alındı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va192 (literatür alt-oturumu; sorgu damgası 2026-11-04)

## SINIFLANDIRMA
- **D kodu:** D0 (gözlemsel ulusal kohort; doz/müdahale yok — ham → 3 kademeli ayar merdiveni)
- **E kodu:** E2 · **Gerekçe:** maruziyet öz-bildirime dayalı (pre-pregnancy boy-kilo); sonlanım eğitimli hemşire ölçümü + Sağlık Karnesi/kayıt doğrulaması (NHI %99.9 kapsam)
- **İlgili katman(lar):** L1 (fenotip: 0–66 ay BMI/OWOB yörüngeleri) + gelişimsel programlama penceresi
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar)
- **Rakip model bağlantısı:** M-DEV (test edilen: pre-pregnancy adiposite + GDM/HDP/EGWG'nin bağımsız/bileşik etkisi; yazar GDM/HDP etkisinin maternal BMI aracılı olduğunu savunuyor)

## TASARIM
- **Model sistemi:** insan popülasyonu; Tayvan Doğum Kohortu (TBCS), 2005 yılı doğumlarından tabakalı rastgele örneklem (24.200 çift / 206.932 doğumdan); çocuklar kız-erkek karışık (~%52-53 erkek, Tablo 1)
- **n:** toplam analizde 20.764 çift (149 eksik maternal BMI + 335 konjenital anomali dışlandı); grup başına: düşük kilolu 4.199 / normal 13.609 / fazla kilolu 1.834 / obez 1.122; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** doğum → 66. ay; izlemler 6/18/36/66. aylarda, dalga yanıtı %87–90, kümülatif tutulum >%90
- **Maruziyet / müdahale:** pre-pregnancy BMI kategorisi (Tayvan kriteri: <18.5 / 18.5–23.9 / 24.0–26.9 / ≥27.0); ikincil maruziyetler: GDM, HDP, EGWG (IOM yerine Tayvan 10–14 kg rehberi); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** normal kilolu anneler (referans); diyet kontrolü yok
- **Randomizasyon:** yok · **Körleme:** yok (ölçüm hemşireleri; analiz körlüğü belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** 66. ayda aşırı kilo (≥85p) ve obezite (≥95p, Tayvan büyüme eğrileri) + BMI z-skoru; boyuna BMI için GEE
- **Ölçüm yöntemi:** ev ziyareti hemşire ölçümü (boy-kilo) + resmi karne/kayıt çapraz-doğrulaması; BMI z-skoru
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel ikincil analiz; K9 yok); etik: Jianan Psikiyatri Merkezi Tıp Etik Kurulu 22-005. Anlamlılık eşiği P<0.001 (katı)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan kohortu)
Hücre çalışması ise (§3.4): uygulanamaz (insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

**A. 66. ay lojistik merdiven (referans: normal kilolu; Tablo 3):**

| Sonlanım | HAM (null model) | KADEME-1 (Model A: +paternal BMI) | KADEME-2 (Model B: A+EGWG) | KADEME-3 (Model D: tümü) | Kaynak |
|---|---|---|---|---|---|
| Aşırı kilo (≥85p) — fazla kilolu OR | 1.84 (1.46–2.32) | 1.56 (1.38–1.77) | 1.39 (1.22–1.57) | 1.39 (1.22–1.58) | Tab 3 |
| Aşırı kilo — obez OR | 3.19 (2.43–4.18) | 1.77 (1.52–2.05) | 1.51 (1.29–1.76) | 1.49 (1.27–1.74) | Tab 3 |
| Obezite (≥95p) — fazla kilolu OR | 2.44 (1.73–3.44) | 1.83 (1.51–2.20) | 1.60 (1.32–1.94) | 1.58 (1.30–1.91) | Tab 3 |
| Obezite — obez OR | 5.13 (3.61–7.29) | 2.31 (1.86–2.85) | 1.93 (1.56–2.40) | 1.82 (1.46–2.28) | Tab 3 |
| BMI z-skor β (SE) — fazla kilolu | 0.83 (0.10) | 0.77 (0.10) | 0.64 (0.10) | 0.62 (0.10) | Tab 3 |
| BMI z-skor β (SE) — obez | 1.56 (0.13) | 1.46 (0.13) | 1.31 (0.13) | 1.26 (0.13) | Tab 3 |

Ara kademe (Model C: A+GDM+HDP — Tablo 3): aşırı kilo 1.56/1.74; obezite 1.80/2.17; z β 0.74/1.40 → GDM+HDP'nin ek atenüasyonu minimal (B ile D arası fark küçük). Tümü P<0.001.

**B. Boyuna GEE, sürekli BMI z-skoru (7 dalga; Tablo 2):**

| Sonlanım | HAM | Tam düzeltilmiş (GEE full)* | Kaynak |
|---|---|---|---|
| Maternal OWOB β (SE) | 0.46 (0.03), %95 CI 0.41–0.52 | 0.32 (0.03), %95 CI 0.26–0.38 | Tab 2 |
| (alt-kırılım ham: fazla kilolu 0.36 (0.29–0.43); obez 0.54 (0.45–0.63)) | | * paternal BMI + doğum ağırlığı + HDP + GDM + EGWG + Apgar + çoğulluk + maternal yaş + uyruk + eğitim + gelir + kır/kent + emzirme + ek-gıda + bakıcı | Tab 2 |

GEE full modelde SES katsayıları ~null: gelir 50–150k −0.01 (−0.05–0.03, P=0.694); ≥150k −0.05 (P=0.321); eğitim lise-altı −0.07 (P=0.049, eşikte); üniversite +0.02 (P=0.292). Emzirme 0.00 (P=0.951).

**C. Yörünge figürleri:** Fig 1–2: her yaşta maternal BMI grubuna göre aşırı kilo/obezite %'si (gruplar arası her noktada ki-kare anlamlı; trend P<0.001). Fig 3: doğum–66.ay ortalama BMI eğrileri; tekrarlı-ölçüm ANOVA grup + grup×yaş etkileşimi P<0.001 (erken adiposite rebound OWOB grubunda daha erken — sayı metinde yok, figür).

- **Dağılım ölçüsü:** OR %95 CI; β için SE (Tab 3) / SE+%95 CI (Tab 2)
- **Baz değer (K8):** mutlak prevalanslar figürlerde; Tablo 3 OR-tabanlı (normal kilolu referans). Ham obez OR 5.13 → ayarlı 1.82: mutlak risk şişmesine dikkat
- **Doz–yanıt (K4):** 4 kategori monoton (ham ve tüm kademelerde: normal < fazla kilolu < obez; düşük kilolu ayrıca düşük)
- **Zaman seyri:** doğumdan 66. aya kalıcı ayrışma + erken rebound (Fig 3)
- **Etki büyüklüğü (standardize):** ham obez z-farkı 1.56 SD'ye yakın (çok büyük); tam ayarlı 1.26 (hâlâ büyük)
- **Dropout / kayıp veri:** dalga yanıtı %87–90, kümülatif >%90; kayıp-atıf yöntemi bildirilmemiş
- **Raporlanan ama tabloda olmayan:** E-değeri duyarlılık analizi (Suppl Tab S5: "yalnızca görece güçlü ölçülmemiş karıştırıcı açıklayabilir"); cinsiyet-tabakalı GEE (Suppl Tab S3)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Ham ilişki çok büyük; paternal BMI + EGWG ayarıyla ~%50+ log-odds atenüasyonu AMA nulla gitmiyor — maternal ailesel-karıştırıcı ayarından sonra bile OR'lar 1.4–1.8 bandında ve P<0.001. GDM/HDP ek açıklaması minimal; tersine GDM/HDP etkisi maternal BMI ayarıyla sönüyor (BMI'nın sürücü olduğu yönünde).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Bağımsız intrauterin etki kanıtlandı" demiyor — kardeş sabit-etkisi veya genetik (negatif-kontrol/MR) tasarım YOK; paternal BMI ayarı ailesel karıştırmayı kısmen yoklar ama tam genetik kontrol değildir. GDM'nin "aracı değil, bağımsız" olduğu da test edilmedi (etkileşim: OWOB×GDM Wald testi var, sonuç ana metinde marjinal).
- **Nedensellik etiketi (K6):** KORELE (güçlü, doza-bağımlı, atenüasyona-dirençli korelasyon) · **Gerekçe:** gözlemsel; paylaşılan gen-çevre ayrışmadı; E-değeri sağlamlık lehine ama nedensellik vermez
- **Ters nedensellik kontrolü (K7):** zayıf uygulanabilirlik (maruziyet doğum öncesi; ancak öz-bildirim hatırlama yanlılığı + postnatal çevre karıştırır; boyuna tasarım ters-nedensellik riskini azaltır)
- **İnsana çeviri mesafesi:** doğrudan insan; evren Tayvan 2005–2011 doğumları (güncel popülasyona genelleme sınırlı — yazarın kendi notu)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Maternal pre-pregnancy adiposite erken-çocukluk adipositesinin en güçlü/tutarlı belirleyicisi; prekonsepsiyon kilo yönetimi + gebelik kilo-izlemi kuşaklararası obezite döngüsünü kırabilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** "kırabilir" müdahale iddiası; veri yalnızca gözlemsel merdiven + E-değeri (müdahale kanıtı yok)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** maruziyet öz-bildirim (hatırlama yanlılığı); diyet/fiziksel aktivite yok (rezidüel çevre karıştırması); biyobelirteç yok; kohort 2005–2011 (güncellik); KARDEŞ/MR/genetik tasarım yok (bu turun ana açığı)
- **İstatistik sorunları:** çoklu model/karşılaştırma (P<0.001 eşiği ile dengelenmiş); kayıp-veri atfı belirsiz; supplement açılmadı (S3 etkileşim detayları kaçırılmış olabilir)
- **Finansman / çıkar çatışması (K11):** özgül fon yok beyanı (veriyi geçersiz kılmaz)
- **Tekrarlanabilirlik (K10):** yazar Avrupa kohortlarıyla (ref 23–24) tutarlılık not ediyor; bu turda Zeng 2026/Rerkasem 2024 yön-uyumlu

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** "GDM/HDP maternal BMI'dan bağımsız yavru adiposite sürücüsüdür" okumasını zayıflatır (GDM/HDP etkisi BMI ayarıyla söner)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yazar ref 23–24 Avrupa kohortları; E-değeri tablosu (Suppl S5) ana oturum isterse açılır
- **Açtığı veri açığı:** kardeş sabit-etkili + paternal-negatif-kontrol + genetik (MR) üçlüsü; SES'in bu kohortta null çıkmasının genellenebilirliği
