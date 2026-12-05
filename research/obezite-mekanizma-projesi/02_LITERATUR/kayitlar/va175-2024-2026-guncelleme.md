# VA-175 — 2024–2026 Ad-36-adipozite güncelleme (tek pencere-taraması)

## KÜNYE
- Tarih: 2026-11-04 / VA-175 güncelleme
- Kapsam: YALNIZCA 2024–2026 yeni-pencere taraması. Omurga yeniden okunmadı. Defter/ledger/Z-skor/senteze dokunulmadı.
- Görev-sorgu (verildiği gibi): `(adenovirus-36 OR "Ad-36" OR E4orf1 OR SMAM-1) AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND PUB_YEAR:[2024 TO 2026]`
- Çalıştırma: Europe PMC REST `search`, `resultType=core`, `format=json`. PMID doğrulama: `EXT_ID:<pmid> AND SRC:MED` tekil sorgu ile yapıldı.

## SINIFLANDIRMA
- Tür: Literatür pencere-taraması kaydı (kanıt değil, tarama izi).
- Pencere: PUB_YEAR 2024–2026. Dil: Türkçe kayıt; başlıklar orijinal İngilizce bırakıldı.
- K1: Tüm PMID'ler Europe PMC REST ile doğrulandı. K8: Fig-düzeyi aday ayrımı yapıldı; ham hit şişkinliği ayıklandı. K12f: kısa kayıt tavanı.

## TASARIM
- Ham dize sonucu: `HIT=605` (TITLE_ABS yazımı Europe PMC'de daraltmıyor; tireli `adenovirus-36`/`Ad-36` tokenizasyonu + `SMAM-1` kök genişlemesi şişiriyor).
- Düzeltilmiş adipozite penceresi: `("adenovirus 36" OR "adenovirus-36" OR E4orf1) AND (obesity OR adiposity OR BMI OR weight) AND PUB_YEAR:[2024 TO 2026]` → `HIT=58`; bunun ~12'si gerçek Ad-36/adipozite çekirdeği, kalanı genel adenovirüs/obezite gürültüsü.
- Terapötik/aşı kolu: `(E4orf1 OR INSPARIN OR SMAM-1) AND (therapeutic OR vaccine OR treatment OR drug) AND PUB_YEAR:[2024 TO 2026]` → `HIT=77`, gerçek terapötik çekirdek 1 adet.
- `SMAM-1` kolu: `"SMAM-1" AND PUB_YEAR:[2024 TO 2026]` → `HIT=6`; dönenlerin çoğu tavuk-yağ/abdomen gürültüsü veya Ad-36 kaydına gömülü SMAM-1 atfı; bağımsız SMAM-1 aşı denemesi yok.
- Geri çekilme taraması: 12 çekirdek PMID'de `isRetracted`/`retractionOf` boş, `pubType` içinde retraction yok (2026-11-04 REST anlığı).

## VERİ
Fig-düzeyi adaylar (REST-doğrulanmış, geri çekilme yok):
1. PMID:40284995 (2025, Viruses, DOI:10.3390/v17040552) — Obezite+T2D kohort içi nested case-control; HAdV-36 ve pro/anti-inflamatuar sitokinler.
2. PMID:38932214 (2024, Viruses, DOI:10.3390/v16060922) — 460 genç (246 obez); HAdV-36 seropozitifliğinde kan glukozu düşük, insülin değişmiyor.
3. PMID:38932286 (2024, Viruses, DOI:10.3390/v16060995) — Güney Şili çocuk popülasyonu; Ad-36 seropozitivite-obezite/IR riski.
4. PMID:40136420 (2025, Curr Issues Mol Biol, DOI:10.3390/cimb47030166) — Meksika; Ad-36 seropozitivite-inflamasyon/oksidatif stres dengesizliği (BMI'den bağımsız).
5. PMID:38898229 (2024, Int J Obes, DOI:10.1038/s41366-024-01555-x) — Obez denek adipoz dokusunda anti-adipojenik lncRNA GAS5/MEG3 ekspresyonu-Ad36 ilişkisi.
6. PMID:39883726 (2025, PLoS Pathog, DOI:10.1371/journal.ppat.1012892) — Obezite-ilişkili adenovirüsün genişletilmiş reseptör repertuvarı (mekanistik).
7. PMID:41285705 (2025, Nutr Diabetes, DOI:10.1038/s41387-025-00406-6) — INSPARIN (Ad36 E4orf1-türev protein); nano-lipozomal preklinik anti-diyabetik etki. TERAPÖTİK çekirdek.
8. PMID:38397017 (2024, IJMS, DOI:10.3390/ijms25042341) — Embriyonlu tavuk yumurtasında HAdV-36 büyüme mekanizması (deneysel model).
9. PMID:38428735 (2024, Tumour Virus Res, DOI:10.1016/j.tvr.2024.200277) — E4orf1 derlemesi (onkojenik/enfeksiyöz obezite/vektör).
10. PMID:41144548 (2025, PLoS Pathog, DOI:10.1371/journal.ppat.1013202) — E4orf1-insülin/büyüme faktörü reseptörü-AKT-NF-kB geri-besleme (mekanistik, adipozite-dolaylı).
11. PMID:40941322 (2025, Animals, DOI:10.3390/ani15172527) — Atlarda HAdV-36 antikorları-metabolik statü (konak-aralığı, ikincil).
12. PMID:39823713 (2025, Vet Microbiol, DOI:10.1016/j.vetmic.2025.110369) — Köpekler HAdV-36'ya duyarlı konak (konak-aralığı, ikincil).
- Aşı notu: Anti-obezite aşısı için yalnızca hakemsiz preprint (`DOI:10.20944/preprints202506.0907.v1`, Dr. Slim) döndü; SMAM-1/E4orf1 aşı denemesi bulunamadı.

## VERİDEN ÇIKARDIĞIMIZ
- 2024–2026 penceresinde Ad-36-adipozite hattı kapanmadı: insan seroepidemiyolojisi (Meksika, Şili, genç kohort) + adipoz-doku lncRNA + reseptör repertuvarı + INSPARIN preklinik kolu var.
- Yön birliği yok: obezite-ilişkisi sürerken glisemik profilde "daha az inflamatuar / daha iyi glukoz" sinyali tekrar ediyor (40284995, 38932214).
- Terapötik kayma: E4orf1 → INSPARIN ile anti-diyabetik proteine evriliyor; obezite-aşısı kanıtı yok.

## YAZAR İDDİASI
- 40284995: HAdV-36 adiposit proliferasyon/diferansiyasyonu artırırken daha az inflamatuar metabolik profil modüle ediyor olabilir.
- 38932214: Doğal HAdV-36 enfeksiyonu obez gençlerde insülini değiştirmeden kan glukozunu düşürüyor olabilir.
- 41285705: Nano-lipozomal INSPARIN kısa/uzun vadede preklinik anti-diyabetik etkililik gösteriyor.
- 39883726: İlgili adenovirüsün geniş reseptör kullanımı obezite-ilişkisini açıklayabilir.

## ZAYIFLIKLAR
- Gözlemsel seropozitivite ağırlığı; nedensellik yok; kesitsel/nested tasarımlar karıştırıcılara açık.
- Antikor testleri ve kesik-değer heterojenliği; türler-arası genelleme zayıf (at/köpek/tavuk yumurtası).
- INSPARIN yalnızca preklinik; doz/taşıyıcı/uzun-vade güvenlilik kliniğe taşınmadı.
- Ham sorgu-dizesi Europe PMC sözdiziminde şişiyor; bu kayıt düzeltilmiş pencereyle raporluyor (iz yukarıda).

## BAĞLANTILAR
- Europe PMC REST (core): `40284995, 38932214, 38932286, 40136420, 38898229, 39883726, 41285705, 38397017, 38428735, 41144548, 40941322, 39823713` — 2026-11-04 anlığında tamamı `SRC:MED` ile tekil doğrulandı, geri çekilme kaydı yok.
- Sorgu-iz: ham `HIT=605`; düzeltilmiş `HIT=58`; terapötik `HIT=77 (çekirdek 1)`; `SMAM-1 HIT=6 (bağımsız aşı denemesi yok)`.
