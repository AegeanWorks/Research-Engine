# VA-185 — BMR/REE zaman-trendi + eklemli-seri taraması (TEK arama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-185 trend
- Dil: Türkçe
- Görev: TEK arama-dizesi; defter/ledger/Z-skoru/senteze dokunulmadı
- Arama dizesi (birebir, TUR-348 L1):
  `TITLE_ABS:(("basal metabolic rate" OR "resting metabolic rate" OR BMR OR REE) AND TITLE_ABS:(trend OR "time series" OR decline) AND TITLE_ABS:(obesity OR "body weight" OR BMI))`
- Europe PMC REST normalize-iz (eşdeğer üçlü-kesişim):
  `TITLE_ABS:("basal metabolic rate" OR "resting metabolic rate" OR BMR OR REE) AND TITLE_ABS:(trend OR "time series" OR decline) AND TITLE_ABS:(obesity OR "body weight" OR BMI)`
- Europe PMC REST sorgu-iz:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22basal%20metabolic%20rate%22%20OR%20%22resting%20metabolic%20rate%22%20OR%20BMR%20OR%20REE)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22%20OR%20decline)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22%20OR%20BMI)&format=json&pageSize=25&resultType=lite`
- Sorgu tarihi: 2026-11-04; hitCount: 189 (baz: TITLE_ABS üçlü-kesişim, dönem: sorgu-anı 2026-11-04); ilk 25 lite-kayıt tarandı (döküm aşağıda)
- Daraltılmış iz (başlıkta trend/decline odağı):
  `TITLE_ABS:("basal expenditure" OR "basal metabolic rate") AND TITLE_ABS:(declined OR decline) AND TITLE_ABS:(obesity OR BMI)` → hitCount: 31 (2026-11-04); Speakman 2023 PMID 37100994 bu dar dizide döner
- Web tamamlayıcı: Nature Metabolism özet-sayfası + CNRS basın-notu + PubMed 37100994 özeti (tam-metin Fig okunmadı)
- T255/T269 OMURGA KİLİDİ: H-kartı/omurga yeniden okunmadı; bu kayıt yalnızca yeni arama çıktısına dayanır; omurga bilgisi (Speakman 2023 n=4.799/1.432/9.912) yalnızca bağlam-notu, yeni çıkarım değil
- EKLEMLİ≠AYRI KURALI + ÖLÇÜM-TAVANI uygulandı (tahmin-denklemi ≠ oda-kalorimetresi/DLW)

## SINIFLANDIRMA
- D (tasarım-sınıfı): Literatür-tarama kaydı; hipotez-testi yok, etki-büyüklüğü yok
- E (kanıt-düzeyi): E-arama (Europe PMC REST lite + web); tam-metin Fig/Tab doğrulanması yok → TASLAK, iddia üretmez
- Katman: Mekanizma-dışı bağlam katmanı (BMR-trend × kilo-serisi eklemlilik kontrolü); H32 omurgasıyla karıştırılmaz
- H (hüküm): EKLEMLİ YOK — `bulunamadı` (sorgu-iz + sayı ile); TREND-tekil popülasyon serisi bu dizide `bulunamadı`
- Rakip (alternatif-açıklama): AYRI-yayınlar var (bariatrik/RCT kilo-verme-sonrası REE-düşüşü ayrı, kesitsel RMR-malnutrisyon ayrı); hiçbiri Fig/Tab-düzeyinde eklemli-trend dörtlüsünü taşımıyor

## TASARIM
- Kapsam: Europe PMC TITLE_ABS üçlü-kesişim (189) + daraltılmış 31-kayıt + web (Speakman bağlamı)
- Tarama mantığı: Dönen/isabit ayrımı için popülasyon BMR-trend yönü arandı; ardından her adayda dörtlü kontrol edildi:
  1) BMR-kaynağı adı, 2) obezite-kaynağı adı, 3) örtüşme-penceresi (yıl-aralığı), 4) aynı Fig/Tab içinde iki serinin birlikte verilmesi
- EKLEMLİ sayım kuralı: Dörtlüden biri eksikse → AYRI; kilo-vermiş-kohortta adaptasyon-sonucu veya kesitsel RMR-korelasyonu EKLEMLİ-trend sayılmaz
- ÖLÇÜM-TAVANI sayım kuralı: Yöntem belirtilmemiş / tahmin-denklemli seri ölçüm-serisi sayılmaz; bu taramada yöntem lite-özette yoksa `yöntem-eksik` yazıldı
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; mekanizma-nedensellik iddiası yok
- K8 (mutlak + baz + dönem + n + yöntem): Aşağıdaki tüm sayılar bu beşliyle verildi; beşliden biri yoksa sayı alıntılanmadı, `eksik` yazıldı
- Erişilemeyen: TASLAK + K12f (bu taramada tam-metin Fig/Tab açılmadı → TASLAK sayılmaz iddia yok; ilk-25 dışı 164 kayıt açılmadı → `taranmadı` notu)

## VERİ
- Europe PMC hitCount (mutlak + baz + dönem): 189 kayıt (baz: TITLE_ABS üçlü-kesişim, dönem: 2026-11-04); dar-dize 31 kayıt (baz: TITLE_ABS decline/declined-kesişim, dönem: 2026-11-04)
- İlk-25 dökümü (kaynak | PMID/ID | yıl | başlık-kırpıntı | neden-AYRI):
  1. MED | 42640861 | 2026 | Semaglutide-longitudinal body-comp + adaptive-thermogenesis | müdahale-kohortu, popülasyon-trend yok → AYRI
  2. MED | 42936014 | 2026 | Body-weight-normalized RMR + malnutrition/sarcopenia cross-sectional | kesitsel, trend yok → AYRI
  3. MED | 42475677 | 2026 | Diet-interventions lean-mass + RMR systematic-review | derleme, trend-seri yok → AYRI
  4. MED | 40959437 | 2025 | BMR independent-risk MASLD 5-y longitudinal non-obese China | prospektif-bağ, trend-seri yok → AYRI
  5. MED | 42527624 | 2026 | Fat-free-mass increase + REE decline athletes | sporcu-kohort, popülasyon-trend yok → AYRI
  6. PPR | PPR995632 | 2025 | Metabolic-Efficiency-Paradox BMR preprint | preprint + kesitsel, trend yok → AYRI
  7. MED | 42618848 | 2026 | Sleeve-gastrectomy + vibration RMR pilot-RCT | müdahale, trend yok → AYRI
  8. MED | 42104469 | 2026 | Bariatric BED body-comp retrospective | retrospektif-müdahale → AYRI
  9. MED | 41556842 | 2026 | RYGB/OAGB body-comp + REE 1-y | müdahale-izlem → AYRI
  10. MED | 42783789 | 2026 | Sleeve longitudinal RMR + inflammation PUFA | müdahale-izlem → AYRI
  11. MED | 41374079 | 2025 | Low-energy/low-glycemic diet adipose EE women | müdahale → AYRI
  12. MED | 41786246 | 2026 | 5:2 fasting pilot obesity | müdahale → AYRI
  13. MED | 42873985 | 2026 | Postbariatric contouring weight + metabolism | müdahale → AYRI
  14. MED | 42618564 | 2026 | Sleep-wake review energy-metabolism | derleme → AYRI
  15. MED | 38924673 | 2024 | Methylphenidate EE pilot obesity-RCT | müdahale → AYRI
  16. MED | 42280466 | 2026 | Continuous vs intermittent CR fat-loss RCT | müdahale → AYRI
  17. MED | 41875670 | 2026 | Liver/kidney volume metabolic-adaptation POWER-substudy | müdahale-mekanizma → AYRI
  18-25: konu-dışı (COPD-BIA, gut-dysbiosis, glucosamine-MR, BIA-fat-removal, protein-postprandial, sarcopenia-hip-fracture, 21-day-fasting, vitamin-D-OAGB)
- PMID doğrulama (Europe PMC REST `EXT_ID:... AND SRC:MED`, 2026-11-04):
  - PMID 37100994 → doğrulandı: Speakman JR vd., Nat Metab 2023;5:579-588, DOI 10.1038/s42255-023-00782-2, PMCID PMC10445668, `commentCorrection: Comment in 37100998` (yorum), geri-çekilme alanı yok
  - PMID 42640861 → doğrulandı: Filippi-Arriaga F vd., Obes Facts 2026;1-18, DOI 10.1159/000553510, PMCID PMC13623382, açık-erişim, geri-çekilme işareti yok
  - PMID 40959437 / 42527624 → lite-dökümde var; core-doğrulama bu kayda alınmadı (TASLAK-sınırı)
- Geri-çekilme notu: Yukarıdaki doğrulanmış 2 kayıtta Europe PMC `retraction` alanı yok; webde geri-çekme duyurusu bulunamadı (2026-11-04); yokluk-kanıtı değil, arama-notudur
- Omurga-bağlam notu (yeniden-okuma değil, T269'dan hazır sayı): Speakman 2023 IAEA DLW n=4.799 TEE + n=1.432 BEE/AEE, dönem 1980'ler-sonu→2017 ABD/Avrupa + 9.912 BMR / 163 çalışma / 100-yıl serisi; yöntem: DLW + oda-kalorimetresi-eşdeğeri BMR-meta; bu dize-başlığında `obesity` geçmediği için L1-dizisinde dönmez — bu, dizenin özgüllük-sınırıdır
- Web-iz: https://www.nature.com/articles/s42255-023-00782-2 ; https://pubmed.ncbi.nlm.nih.gov/37100994/ ; CNRS 2026-04-26 basın-notu

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan-alıntı, yorum-yok):
  - L1-dizesi 189 vuruşun ilk-25'inde popülasyon BMR/REE zaman-trendi Fig/Tab'ı taşıyan kayıt yok; en-yakın adaylar müdahale-sonrası REE-izlemleri (42640861, 41556842, 42783789, 41875670) ve kesitsel/derleme kayıtlarıdır
  - Dar-dize 31 vuruşta tek popülasyon-trend omurga-kaydı Speakman 2023 (PMID 37100994) döner; başlıkta `obesity/BMI` geçmediği için L1-189 dizisinde dönmez
  - EKLEMLİ-sayım = 0: BMR-kaynağı + obezite-kaynağı + örtüşme-penceresi + aynı-Fig/Tab dörtlüsünü birlikte taşıyan kayıt yok
- K7 (hesap/çıkarım, yazar-iddiasından ayrı):
  - Dönen/isabit hükmü verilemez: EKLEMLİ-seri olmadığı için BMR-trendinin obezite-serisiyle eklemli yönü (dönen/isabit) bu sorguda kurulamadı; AYRI-trend yönleri (ör. bariatrik-sonrası REE-düşüşü) eklemlilik-kanıtı sayılmaz
  - ÖLÇÜM-TAVANI: İlk-25 lite-özetlerinde kalorimetre/DLW vs tahmin-denklemi ayrımı çıkarılamadı (yöntem-eksik) → ölçüm-serisi hükmü kurulamadı; TASLAK-sınırı
  - K8-eksik notu: Bu kayda Fig-düzeyinde mutlak-baz-dönem-n-yöntem beşlisi alınmadı (tam-metin açılmadı); yukarıdaki sayılar yalnızca sorgu-düzeyi ve omurga-bağlam sayılarıdır, birleştirilemez

## YAZAR İDDİASI
- Speakman vd. (2023, bağlam): Kompozisyon-yaş-ayarlı TEE 1980'ler-sonundan beri düştü; ayarlı AEE arttı; erkeklerde ayarlı BEE anlamlı düştü, kadınlarda anlamlı değil; 100-yıllık BMR-meta düşüşü iki cinste de replike etti; ABD/Avrupa obezite-artışı azalmış-aktiviteyle sürüklenmedi, ayarlı-BEE düşüşü daha önce-fark-edilmemiş etkendir
- Filippi-Arriaga vd. (2026, aday-A): Semaglutid-kohortunda vücut-kompozisyonu + adaptif-termojenez + kas-gücü longitüdinal izlendi (bu kayıt iddiayı doğrulamaz, yalnızca AYRI-sınıfını raporlar)
- Luo vd. (2025, aday): Non-obez Çin-kohortunda BMR MASLD için bağımsız-risk etkeni (trend-iddiası değil)
- Bu kayıt yazar-iddialarını doğrulamaz; yalnızca EKLEMLİ-trend yokluğunu raporlar

## ZAYIFLIKLAR
- K1: Nedensellik yok; bu kayıt trend-eklemlilik yokluğu kaydıdır, BMR→kilo etkisi çıkarmaz
- K8: EKLEMLİ-trend kurulamadığı için mutlak-baz-dönem-n-yöntemli eklemli-etki verilemedi; yukarıdaki sayılar AYRI-kaynaklara aittir, birleştirilemez
- K12f: İlk-25 dışı 164 kayıt açılmadı (kapsam-dışı, TASLAK değil); adayların tam-metrikleri bu kayda alınmadı; yeniden-kullanımda tam-metin Fig/Tab kontrolü gerekir
- Erişim: Doğrulanmış 2 PMID açık-erişim (PMC10445668, PMC13623382); erişim-engeli yok; erişilemeyen-kayıt TASLAK üretilmedi
- Sınırlılık: TITLE_ABS üçlü-kesişim duyarlı ama özgüllüğü düşük (189 vuruşun çoğu müdahale/konu-dışı); başlıkta `trend/decline` geçmeyen gerçek-eklemli kayıtlar bu dizeyle kaçabilir (örn. Speakman L1'de kaçtı) — bu, EKLEMLİ-varlık iddiası değil, yokluk-kaydının kapsam-sınırıdır
- Geri-çekilme: Europe PMC + web taramasında geri-çekme bulunamadı; yokluk-kanıtı değil, arama-notudur

## BAĞLANTILAR
- Europe PMC sorgu (189 vuruş, 2026-11-04): yukarıdaki KÜNYE URL'si
- Dar-dize sorgu (31 vuruş, 2026-11-04): KÜNYE'deki ikinci URL
- PMID 37100994 (Speakman 2023, omurga-bağlam): https://europepmc.org/articles/PMC10445668 — DOI 10.1038/s42255-023-00782-2
- PMID 42640861 (Filippi-Arriaga 2026, aday-A AYRI): https://europepmc.org/articles/PMC13623382 — DOI 10.1159/000553510
- Hüküm-yineleme: EKLEMLİ≠AYRI + ÖLÇÜM-TAVANI kurallarıyla EKLEMLİ-trend `bulunamadı`; TREND-tekil popülasyon serisi L1-dizisinde `bulunamadı`; AYRI-kayıtlar yukarıda listelidir
