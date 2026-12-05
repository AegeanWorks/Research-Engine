# VA-176 — 2024–2026 MNP-adipozite güncelleme (tek pencere-taraması)

## KÜNYE
- Tarih: 2026-11-04 / VA-176 güncelleme
- Kapsam: YALNIZCA 2024–2026 yeni-pencere taraması. Omurga yeniden okunmadı. Defter/ledger/Z-skor/senteze dokunulmadı.
- Görev-sorgu (verildiği gibi): `(microplastic OR nanoplastic) AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND PUB_YEAR:[2024 TO 2026]`
- Çalıştırma: Europe PMC REST `search`, `resultType=core`, `format=json`. PMID doğrulama: `EXT_ID:<pmid>` toplu sorgu ile yapıldı.

## SINIFLANDIRMA
- Tür: Literatür pencere-taraması kaydı (kanıt değil, tarama izi).
- Pencere: PUB_YEAR 2024–2026. Dil: Türkçe kayıt; başlıklar orijinal İngilizce bırakıldı.
- K1: Tüm PMID'ler Europe PMC REST ile doğrulandı. K8: Fig-düzeyi aday ayrımı yapıldı; ham hit şişkinliği ayıklandı. K12f: kısa kayıt tavanı.

## TASARIM
- Ham dize sonucu: `HIT=789` (TITLE_ABS yazımı daraltmıyor; `weight` terimi moleküler-ağırlık / partikül-ağırlık / gravimetrik-ağırlık-kaybı / mesh-weight gürültüsünü topluyor).
- İlk 25 kaydın taramasında gerçek MNP-adipozite çekirdeği 4 adet; kalanı bitki-toksisite, alg, membran-simülasyon, lastik-aşınması, su-kimyası, üreme-toksisite gürültüsü.
- Geri çekilme taraması: `(RETRACTED OR RETRACTION OR WITHDRAWN) AND (42971048 OR 41604981 OR 42971402 OR 42620600)` → `HIT=0` (2026-11-04 REST anlığı).

## VERİ
Fig-düzeyi adaylar (REST-doğrulanmış, geri çekilme yok):
1. PMID:42971048 (2026, Ecotoxicol Environ Saf, DOI:10.1016/j.ecoenv.2026.121009) — HFD-obez erkek C57BL/6J farede 32 hafta PS-NP (10 mg/kg, 3 günde 1 gavaj); karaciğer insülin-direnci + glikolipid bozukluğu ağırlaşması.
2. PMID:41604981 (2026, Environ Int, DOI:10.1016/j.envint.2026.110109) — Ma'anshan Birth Cohort, 10 yaş 1.080 çocuk; idrarda 19 MP tipi (LDIR); BMI / BMI z-skoru cinsiyet-spesifik ilişki.
3. PMID:42971402 (2026, NanoImpact, DOI:10.1016/j.impact.2026.100652) — Derleme: MP-maruziyeti → enerji-metabolizması / adipogenez, bağırsak-mikrobiyota-metabolit çerçevesi.
4. PMID:42620600 (2026, Curr Dev Nutr, DOI:10.1016/j.cdnut.2026.109445, PMCID:PMC13485666) — Derleme: MP-bağırsak-mikrobiyota-beslenme ekseni; obezite + malnütrisyon üçlü-yük çerçevesi, 2020–2025 ~75 çalışma sentezi.

## VERİDEN ÇIKARDIĞIMIZ
- 2024–2026 penceresinde MNP-adipozite hattı boş değil: 1 kronik HFD+NP fare deneyi + 1 insan çocuk BMI kohortu + 2 mikrobiyota-eksenli derleme var.
- Deneysel çekirdek obeziteyi başlatmıyor, HFD-obez zeminde hepatik insülin-sinyalini (p-AKT/INSR/GLUT2 baskısı, FOXO1/PCK1/SREBF1/ACACA artışı) ve Firmicutes/Bacteroidetes oranını kötüleştiriyor.
- İnsan sinyali kesitsel ve idrar-MP maruziyet-vekiline dayanıyor; erkeklerde PE/PAM/küçük-boyut MP ile fazla-kilo/obezite, kızlarda PA/PE ile fazla-kilo/obezite yönünde.

## YAZAR İDDİASI
- 42971048: Kronik PS-NP, metabolik olarak kırılgan HFD-obez zeminde hepatik insülin-direncini ve glikolipid disregülasyonu artırıyor olabilir.
- 41604981: Erken-yaşam MP maruziyeti çocuklarda cinsiyet-spesifik BMI/BMI-z artışı ile ilişkili olabilir.
- 42971402: Diyetle MP; disbiyoz → bariyer-bozulması → kronik inflamasyon → adipoz-disfonksiyon yoluyla obezite-ilişkili metabolik bozulmaya katkıda bulunuyor olabilir.
- 42620600: MP; SCFA-tükenmesi / safra-asidi disregülasyonu / endotoksemi / iştah-deregülasyonu ile malnütrisyonun yakın belirleyicisi olabilir.

## ZAYIFLIKLAR
- Fare dozu (10 mg/kg, 3 günde 1, 32 hafta) çevresel-maruziyetle ilişkilendirilmedi; tek polimer (PS), tek cinsiyet (erkek).
- Çocuk kohortu kesitsel; idrar-MP dış-maruziyeti değil atılımı yansıtıyor olabilir; ters-nedensellik ve kalıntı-karıştırıcı açık.
- İki derleme birincil veri üretmiyor; doz-ilişkisi ve türler-arası genelleme belirsizliğini kendileri not ediyor.
- Ham sorgu-dizesi `weight` nedeniyle şişiyor; bu kayıt ham iz + ayıklanmış çekirdekle raporluyor.

## BAĞLANTILAR
- Europe PMC REST (core): `42971048, 41604981, 42971402, 42620600` — 2026-11-04 anlığında tamamı `SRC:MED` ile doğrulandı, geri çekilme kaydı yok.
- Sorgu-iz: ham `HIT=789`; ilk-25 taramasında fig-düzeyi çekirdek 4; `weight`-dışı terimlerle daraltma yapılmadı (tek-dize kuralı).
