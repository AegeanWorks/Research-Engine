# VA-179 — Registry / Panel + Konfounder / Tavan — TEK Arama-Dizesi Kaydı

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-179 registry
- Kapsam: TEK tarama, iki kol. Başka iş yapılmadı; defter/ledger/Z-skoru/senteze dokunulmadı.
- Kurallar: K1; K8 uyumlu. Tavanlar her satırda geçerli.
- Dil: Türkçe. Statü: Kayıt (ham bulgu, sentez yok).

## TASARIM (iki-kol)
- KOL-1 Registry/panel: Doğum-kayıtları + NHIS-anket-paneli: doğum-ağırlığı × yetişkin-antropometri eklemli-analizi var mı? (varsa: n + dönem + birlikte-sonuç)
- KOL-2 Konfounder/tavan: maternal-obezite/GDM-karıştırıcısı + catch-up-büyüme-aracılığı + sosyoekonomik-tavan + tanı-eşiği-değişimi (GDM-kriterleri IADPSG-2010-sonrası).
- Doğrulama: PMID/registry-no doğrulandı; geri-çekilme notu arandı. Erişilemeyen bulgu = TASLAK + K12f.

## VERİ

### Tablo 1 — KOL-1: Registry / panel (doğum-ağırlığı × yetişkin-antropometri)
| # | Kaynak / Registry-no | n + dönem | Birlikte-sonuç | Tavan | Doğrulama / Geri-çekilme |
|---|---|---|---|---|---|
| 1-1 | Swedish Medical Birth Register 1973–2006; "High birth weight and obesity—a vicious cycle across generations", Int J Obes; PMID: 22158263 | n=162.676 anne + ilk-doğan; dönem 1973–2006 | Anne LGA + yetişkin BKİ eklemli: anne LGA'da yetişkin obezite OR↑ (Obezite-II OR 2,77; III OR 2,04); her doğum-ağırlığı katmanında maternal BKİ↑ → LGA-yavru riski↑; en yüksek risk BKİ≥30 + anne-YGA'da OR 5–14. | Tavan: İsveç-kayıt; baba-BKİ/glisemi yok; gözlemsel-eklem, nedensellik yok. | PMID doğrulandı. Geri-çekilme notu bulunamadı (04.11.2026). |
| 1-2 | Swedish Birth Register, LGA-fenotip çalışması; PMC7005699 (2020, term 37–41 hf, ilk-trimester ~10–12 hf antropometri) | n=195.936 kadın; doğum-kohortu ~1973 sonrası term-doğumlular | Ağırlığa-göre-LGA'da yetişkin obezite aRR 1,50 (%95 GA 1,39–1,63); boy+ağırlık-LGA'da 1,51; ponderal-indeks-LGA'da 1,39. Yalnız-boy-LGA'da risk artışı yok. | Tavan: Yalnız-kadın/gebelik-başvurusu; erkek yok; maternal-glisemi ayarı sınırlı. | PMCID doğrulandı; PMID TASLAK + K12f (tam PMID eşleşmedi). Geri-çekilme notu bulunamadı. |
| 1-3 | Meta-analiz: 66 çalışma, 26 ülke; PMC3474767 | N=643.902, yaş 1–75; literatür ~2011-Ocağa-kadar | Doğrusal-pozitif ilişki; düşük-doğum-ağırlığı (<2500 g) obezite-risk↓ (OR 0,67); yüksek-doğum-ağırlığı (>4000 g) risk↑ (OR 1,66; düzeltilmiş OR 1,96). | Tavan: Heterojen-kesitsel-ağırlık; registry-değil toplama; konfounder-ayar çalışmaya-göre-değişir. | PMCID doğrulandı; PMID TASLAK + K12f. Geri-çekilme notu bulunamadı. |
| 1-4 | NHIS-anket-paneli + NCHS-bağlantı-tablosu (IPUMS NHIS: BMI/BWGTFLAG; CDC LinkageTable.pdf) | NHIS 1989–2011 dalgaları (ör. N=989.273 trend-analizi); doğum-ağırlığı yalnız 1981/1988 Child-Health-Supplement <18 yaş | Doğum-kaydı × yetişkin-antropometri EKLEMLİ-ANALİZİ YOK: NHIS yetişkin-BKİ öz-bildirim; doğum-ağırlığı çocuk-ekinde; NCHS-bağlantısı yalnız NDI/Medicare/Medicaid/HUD/SSA — doğum-registry-bağlantısı yok. | Tavan: Öz-bildirim-BKİ yanlılığı (proxy-rapor %38'e-kadar 1989–1996); panel-değil tekrarlı-kesit; kayıt-bağlantısı-yok. | Registry-no/LinkageTable doğrulandı. Doğrudan-eklem-bulgusu erişilemez → TASLAK + K12f. |

### Tablo 2 — KOL-2: Konfounder / tavan (maternal-obezite/GDM + catch-up + SES + eşik-değişimi)
| # | Kaynak | Bulgusu | Tavan | Doğrulama / Geri-çekilme |
|---|---|---|---|---|
| 2-1 | 1958 British birth cohort, longitudinal (fetal/erken-büyüme → BKİ-33-yaş) | Maternal-ağırlık/BKİ ayarlanınca doğum-ağırlığı–yetişkin-BKİ ilişkisi kayboldu; maternal-BKİ daha-güçlü risk-faktörü. Gestasyonel-yaş/sınıf/parite/sigara ilişkide-etkisiz. | Tavan: Tek-kohort/İngiltere-1958; baba-ölçümü anne-bildirimi; obezite-tanımı-dönemsel. | DOI/dergi-kaydı TASLAK + K12f (PMID eşleşmedi). Geri-çekilme notu bulunamadı. |
| 2-2 | TEAM/PPG: IDDM-gebelik glisemi → yetişkin-yavru obezite; DOI: 10.1055/a-2848-3544 (PPG 1978–1995; TEAM 2017–2023) | Doğum-ağırlığı ARACI-DEĞİL: maternal-glisemi ↔ yetişkin-obezite ilişkisine aracılık-kanıtı-yok; doğum-ağırlığı bağımsız-direkt-etki. | Tavan: IDDM-özel; küçük-özel-kohort; Zoom/çevrimiçi-antropometri-karışık. | DOI doğrulandı; PMID TASLAK + K12f. Geri-çekilme notu bulunamadı. |
| 2-3 | SGA catch-up kohortu (SGA-CU/SGA-S/AGA, 21→32 yaş izlem); PMID: 35521698 | SGA-CU'da 32-yaşta insülin-duyarlılığı↓ (p=0,030), yağ-kütlesi/gövde-yağı↑, lipid-profil-kötü; hızlı-postnatal-kilo-artışı metabolik-sendrom-riski↑. | Tavan: n=287 küçük; SGA-tanımı-merkeze-özgü; beslenme-karıştırıcısı-kısmi. | PMID doğrulandı (arama-kaydından). Geri-çekilme notu bulunamadı. |
| 2-4 | SES-tavan: New England Family Study (n=931, ~44,4 yaş) + Scottish Longitudinal Study (n=16.628, 1991–2001-doğum, 4,5-yaş) | Doğumda-SES-dezavantajı yetişkin-BKİ +2,6 birim, bel +5,62 cm (erişkin-aracılık %10–20 eğitim); İskoçya'da doğum-ağırlığı boy-eşitsizliğine-aracılık-ederken fazla-kiloda ters-yönlü-maskeleme. | Tavan: Gözlemsel-aracılık; ölçüm-dönemi-farklı; gen-çevre-ayrımı-yok. | n/dönem makale-içinden; PMID TASLAK + K12f. Geri-çekilme notu bulunamadı. |
| 2-5 | IADPSG-2010 tanı-eşiği-değişimi: Diabetes Care 2010 konsensus (HAPO-temelli); HAPO-frekans: Diabetes Care 2012 (dc11-1641) | Eşikler: açlık ≥5,1 / 1-saat ≥10,0 / 2-saat ≥8,5 mmol/L (tek-yeterli; OR 1,75-kuralı). HAPO'da GDM-sıklığı %17,8 (%9,3–25,5); açlık-yalnız %8,3; +1-saat %14,0; +2-saat %16,1. Önceki-WHO'ya-göre artış (örn. Southampton %1,9→%3,1, +%69). | Tavan: HAPO-gözlemsel-eşik keyfi (OR-1,5/2,0-reddedildi); merkez-arası-dağılım-farklı; tedavi-faydası-kanıtı-sınırlı. | DOI/dergi-kaydı doğrulandı; PMID TASLAK + K12f (numara-eşleşmedi). Geri-çekilme notu bulunamadı. |

## VERİDEN ÇIKARDIĞIMIZ
- Doğrudan "doğum-kaydı × NHIS-yetişkin-antropometri" eklemli-analizi YOK; en-yakın-eklem İskandinav-doğum-kayıtlarıdır.
- Yüksek-doğum-ağırlığı sinyali tutarlı-pozitif; düşük-doğum-ağırlığı sinyali meta-analizler-arası-uyumsuz.
- Maternal-BKİ/glisemi ayarlanınca doğum-ağırlığı-etkisi zayıflar/kaybolur; catch-up-büyüme bağımsız-tavan-koyar.
- IADPSG-2010-sonrası GDM-sıklığı-yapay-artış gösterir; dönem-karşılaştırmalarında eşik-değişimi tavanı şarttır.

## YAZAR İDDİASI
- Yazarlar: prenatal-aşırı-beslenme/GDM-yönetimi ve LGA-önleme ile kuşaklararası-obezite-döngüsü kırılabilir; IADPSG-eşikleri fetal-aşırı-büyüme/hiperinsülinemi-riskini yakalar.
- NHIS-kanadı-yazarları: NHIS BKİ-trendleri için kullanılır; doğum-kayıt-bağlantısı iddia-edilmez.

## ZAYIFLIKLAR
- NHIS-kolu: kayıt-bağlantısı-yok + öz-bildirim-BKİ + tekrarlı-kesit → eklem-nedensellik-kurulamaz.
- Registry-kolu: İskandinav-ağırlık + kadın-gebelik-örneklemi + baba/metabolik-ayar-eksik.
- Konfounder-kolu: küçük-özel-kohortlar (TEAM/SGA), SES-aracılık-yönteme-duyarlı, IADPSG-eşik-keyfiliği (OR-1,75).
- Erişilemeyenler TASLAK + K12f işaretli; PMID-eksikler senteze-girmez.

## BAĞLANTILAR
- VA-179 registry ↔ doğum-ağırlığı-fenotipi (ağırlık-LGA vs boy-LGA ayrımı).
- VA-179 konfounder ↔ maternal-BKİ/GDM-ayarı + catch-up-aracılığı + SES-tavanı.
- VA-179 tavan ↔ IADPSG-2010-öncesi/sonrası dönem-kırılımı (eşik-değişimi).
- Geri-çekilme-taraması: PubMed/dergi-kayıtlarında çekme-notu bulunamadı (2026-11-04).

## SINIFLANDIRMA
- D: Gözlemsel-kayıt/anket-toplama (registry + tekrarlı-kesit-anket).
- E: Eklemli-etki + eşik-değişimi-tavanı (doğum-ağırlığı × yetişkin-BKİ; IADPSG-kırılımı).
- Katman: Mekanizma-öncesi kanıt-haritası (nedensellik-kurulmaz).
- H: İnsan-verisi (yetişkin-antropometri + doğum-kayıtları).
- Rakip: Maternal-BKİ-konfounder-hipotezi + catch-up-aracılık-hipotezi + SES-tavan-hipotezi + tanı-eşiği-artefakt-hipotezi.
