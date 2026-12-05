# ÇALIŞMA KAYDI — va169 Wong-2025 (ABD gece-çalışması: NHIS-2015 + CPS-tarih-zinciri + sektör vekilleri)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Kural K1:** VERİ sayıları Fig/Tab/metin düzeyinden alındı; abstract'tan sayı taşınmadı.
> Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Prevalence of Overnight Work (1 a.m. to 5 a.m.) Among United States Workers.
- **Yazarlar / yıl / dergi:** Wong IS, Alterman T, Hittle BM, Velazquez-Kronen R, Chen IC / 2025 / Am J Ind Med 68:1088–1104
- **DOI / PMID:** 10.1002/ajim.70027 / PMID: 41054842 (PMCID: PMC12606400; Europe PMC EXT_ID:41054842 ile doğrulandı, 2026-11-04; OA)
- **Tam metne erişildi mi:** evet (PMC açık erişim; fullTextXML: Tablo 1–5 + Fig 1 + §2–§4 okundu)
- **Supplement okundu mu:** hayır (Suppl. S1A değişken-tanımları okunmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / literature-subagent (VA-169 vardiya-trend turu)

> **Arama kaydı (tek sorgu, damga 2026-11-04):** Europe PMC REST + web. Sorgu: `TITLE_ABS:(shift OR night) AND TITLE_ABS:(work OR worker) AND TITLE_ABS:(trend OR prevalence OR secular) AND TITLE_ABS:(obesity OR BMI)` → hitCount **281**. Bu kayıt: NHIS-2015 gece-çalışması prevalansı + CPS 1991/1997/2004 tarih-zinciri + sektör/meslek vekil-tabloları verdiği için dahil (T253 omurgasının üzerine DERİN kesit: saat-pencereli tanım + sektör vekilleri; T253 yeniden okunmadı).

## SINIFLANDIRMA
- **D kodu:** D4 (öneri — GUIDELINE §3.1'e göre ana oturum kesinleştirir; gerekçe: insan gözlemsel tek-kesit, öz-bildirim maruziyet)
- **E kodu:** E1 (öneri) · **Gerekçe:** kullanılan doz = yok (kategorik gece-maruziyeti; saat-penceresi 01:00–05:00) ; insanda ölçülen aralık = doğrudan ABD çalışan popülasyonu (ağırlıklı temsilî) ; oran = tanımsız (tür/dönüşüm extrapolasyonu yok)
- **İlgili katman(lar):** belirlenmedi — ana oturum atar
- **İlgili hipotez kartı/kartları:** belirlenmedi — ana oturum atar (H09 vardiya kartı eşleşmesi ana oturumda)
- **Rakip model bağlantısı:** M-CIRC (öneri: 01:00–05:00 penceresi sirkadiyen-dip vekili; IARC-tanımlı)

## TASARIM
- **Model sistemi:** insan popülasyonu; ABD ≥18 yaş hâlen-çalışanlar (NHIS 2015); her iki cinsiyet (erkek %~52 ağırlıksız)
- **n:** toplam 19.386 çalışan (33.672 görüşülen → 19.456 çalışan → askerlik 35 + yanıtsız 35 çıkarıldı; Fig 1) ; gece-çalışan 2779 ; **biyolojik replikat** 19.386 / teknik replikat yok
- **Süre:** tek-kesit (2015; soru penceresi: görüşmeden önceki 30 gün)
- **Maruziyet / müdahale:** gece-çalışması = "son 30 günde 01:00–05:00 arası HERHANGİ bir süre çalıştı mı?" (evet/hayır; NIOSH-ekli, uyku/vardiya-uzmanlarıyla geliştirilmiş, IARC sirkadiyen-dip çerçeveli). Olağan-vardiya öz-seçimi (gündüz/akşam/gece/dönen) + haftalık-saat ayrıca tabakalandı. (Müdahale yok.)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kategori-içi referanslar (örn. gündüz-vardiya, 21–40 sa/hafta, 35–44 yaş); karmaşık-örneklem ağırlığı (tasarım/oran/yanıtsızlık/post-tabakalama)
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı — / uygulayıcı — / analiz — (belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** gece-çalışması ağırlıklı prevalansı (sosyodemografik/sağlık/mesleki tabakalar) + CPS-tarih-serisiyle karşılaştırma
- **Ölçüm yöntemi:** yüz-yüze bilgisayar-destekli görüşme (+kısmi telefon takibi), NCHS çok-aşamalı kümeli tabakalı alan-olasılık tasarımı; yanıt-oranı %55.2; CI: Korn-Graubard; global test: Rao-Scott modifiye χ²; SAS 9.4 survey-prosedürleri
- **Kayıt (registry) no ve protokol uyumu:** yok (kesitsel sürveyans; K9 — ön-kayıt yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan popülasyonu) — tüm maddeler uygulanamaz.
Hücre çalışması ise (§3.4): uygulanamaz — tüm maddeler uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

### Vardiya-sınıfı + eşik-saat + dönüm-noktası özeti
- **Sınıf:** gece = 01:00–05:00 arası HERHANGİ çalışma/30-gün (sirkadiyen-dip penceresi); olağan-vardiya öz-bildirimi: gündüz / akşam (regular evening) / gece (regular night) / dönen (rotating). **Eşik-saat:** ≥41 sa/hafta uzun, >60 sa/hafta ekstrem (FLSA-merkezli). **Dönüm noktası:** CPS-2004 (%3.1 öz-bildirimli düzenli-gece) → NHIS-2015 (%14.2 herhangi-gece/30-gün): görünür sıçrama TANIM-KIRILMALI (aşağıda uyarı). Obezite-kırılma karşılaştırması makalede YOK.

| Sonlanım | Değer (ağırlıklı % ± %95 CI) | Mutlak ölçek | Kaynak (Fig/Tab) |
|---|---|---|---|
| Gece-çalışması, tüm çalışanlar 2015 | 14.2 (13.5–15.0) | 2779 / 19.386; ~21.137.000 kişi | Tablo 1 |
| Olağan-gece bildiriminde gece-çalışması | 77.6 (72.8–82.0), PR=11.67 (10.54–12.92, ref=gündüz) | 557 kişi; ~4.406.000 | Tablo 3 |
| Dönen-vardiyada gece-çalışması | 30.4 (28.2–32.6), PR=4.56 (4.08–5.10) | 1083 kişi; ~7.877.000 | Tablo 3 |
| Akşam-vardiyada gece-çalışması | 20.5 (16.7–24.8), PR=3.09 (2.49–3.82) | 193 kişi; ~1.580.000 | Tablo 3 |
| Gündüz-bildiriminde gece-çalışması | 6.7 (6.1–7.3, referans) | 942 kişi; ~7.249.000 | Tablo 3 |
| Haftalık-saat ≤20 / 21–40 / 41–60 / >60 sa | 8.2 / 11.3 (ref) / 20.7 / 35.8 (31.3–40.4), PR>60=3.18 (2.74–3.68) | 180 / 1283 / 1011 / 305 kişi | Tablo 3 |
| Sektör: Ulaştırma+Depolama | 30.2 (26.7–33.9), PR=2.22 (1.90–2.58) | 221 kişi; ~1.670.000 | Tablo 4 |
| Sektör: Kamu-hizmetleri (utilities) | 24.6 (18.2–32.0), PR=1.74 (1.17–2.58) | 45 kişi; ~267.000 | Tablo 4 |
| Sektör: Tarım/Ormancılık/Balıkçılık | 21.7 (16.9–27.3), PR=1.54 (1.13–2.09) | 66 kişi; ~416.000 | Tablo 4 |
| Sektör: İmalat | 19.3 (17.1–21.6), PR=1.41 (1.24–1.61) | 350 kişi; ~2.981.000 | Tablo 4 |
| Sektör: Kamu-güvenliği | 19.9 (17.4–22.6), PR=1.43 (1.20–1.70) | 186 kişi; ~1.449.000 | Tablo 4 |
| Sektör: Sağlık+sosyal-yardım | 18.5 (16.7–20.4), PR=1.36 (1.22–1.51) | 499 kişi; ~3.586.000 | Tablo 4 |
| Sektör: Konaklama+yiyecek | 18.2 (15.7–20.9), PR=1.31 (1.10–1.55) | 222 kişi; ~1.873.000 | Tablo 4 |
| Meslek: Koruma-hizmetleri | 47.4 (41.5–53.4), PR=3.49 (2.92–4.16) | 156 kişi; ~1.347.000 | Tablo 5 |
| Meslek: Ulaştırma+malzeme-taşıma | 28.8 (25.7–32.0), PR=2.15 (1.88–2.46) | 305 kişi; ~2.391.000 | Tablo 5 |
| Meslek: Sağlık-uygulayıcı/teknik | 26.3 (23.3–29.5), PR=1.95 (1.71–2.22) | 293 kişi; ~2.269.000 | Tablo 5 |
| Meslek: Üretim (production) | 21.3 (18.6–24.2), PR=1.54 (1.33–1.79) | 248 kişi; ~1.927.000 | Tablo 5 |
| Meslek: Kurulum/bakım/onarım | 20.5 (17.1–24.2), PR=1.46 (1.17–1.82) | 113 kişi; ~1.013.000 | Tablo 5 |
| CPS-tarih-zinciri (metin-düzeyi, TANIM-FARKLI): 2004 düzenli-gece %3.1 (E 3.5 / K 2.6); NHANES-2005–10 %17 (17:00–08:00); Presser-1991 sabit-gece tanımı (haftanın çoğu günü saatlerin ≥yarısı 00:00–08:00) | — | — | Discussion P57–58 + Intro P10 (CPS-1991/1997/2004 atıfları) |

- **Dağılım ölçüsü:** ağırlıklı % (%95 CI, Korn-Graubard) ; PR (%95 CI) ; global Rao-Scott p
- **Baz değer (baseline) ve mutlak ölçek:** (K8) baz = kategori-içi çalışan nüfusu (ağırlıklı); mutlak ölçek = ~21.1M gece-çalışanı / ~149M çalışan (14.2%'den türetilir, raporda toplam verilmedi)
- **Doz–yanıt (K4):** doz yok; saat-gradıyanı: 11.3 → 20.7 → 35.8 (monotonik ARTAN, Tablo 3)
- **Zaman seyri:** tek-kesit (2015); tarih-karşılaştırma metin-düzeyi
- **Etki büyüklüğü (standardize):** hesaplanmadı (PR'lar tabloda)
- **Dropout / kayıp veri:** yanıt-oranı %55.2 (NHIS-2015); gece-sorusu yanıtsız N=35 çıkarıldı; ≤30 yanıtsız hücreler raporlanmadı (NCHS-kuralı)
- **Raporlanan ama tabloda olmayan:** erkek-gece %17.9 / kadın %10.4 (Discussion P58; Tablo 1'de %17.8/%10.3 — metin-tablo 0.1 puan farklı, Tablo esas alındı); çok-işli %19.5 vs tek-işli %13.8 (PR=1.42, Tablo 3)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2015'te ABD çalışanlarının %14.2'si ayda ≥1 kez 01:00–05:00 çalıştı; yük dönen-vardiya (%30.4), uzun-saat (>60 sa: %35.8) ve ulaştırma/koruma/sağlık sektörlerinde yoğunlaştı. CPS-2004 (%3.1 düzenli-gece) ile yan-yana konduğunda 2004→2015'te BÜYÜK sıçrama görünür — ANCAK tanımlar farklı (öz-bildirimli "düzenli gece" vs 30-günde-herhangi-gece), yazarlar da uyarır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** %3.1→%14.2 "5-kat ARTIŞ" DEMEK DEĞİLDİR (tanım-kırılması; yazarlar "kısmen gerçek artış, kısmen tanım" der). Tek-kesit NEDENSELLİK veya eğim VERMEZ. Sektör-sıralaması (ulaştırma > koruma-hizmetleri vs) anket-sorusu ve kod-şemasına (NORA/Census) bağlıdır; önceki CPS çalışmalarında koruma-hizmetleri öndeydi (Discussion P65).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** müdahale yok; kesitsel prevalans + tarih-serisi yan-karşılaştırması
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** yok (doğrudan ABD çalışan popülasyonu)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "2015 gece-çalışması tahmini 2004'ün ~5 katı; standart-dışı programlar küreselleşme/bilişim/7-24-talep ile arttı; gece-çalışması güvenlik/sağlık sonuçlarıyla ilişkili olduğundan bu büyüyen nüfusu koruyacak politika/program gerekir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** "5-kat" sayısal oranı TANIM-FARKLI iki anketin bölünmesidir (yazarlar Discussion'da tanım-farkını kabul eder, P57); "artış" yönü NHANES-2005–10 (%17, daha GENİŞ pencere) ile birlikte okunduğunda 2015'in %14.2'si sıçramadan çok TANIM-ETKİSİ izlenimi verir — ana oturumun dikkatine.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-kesit (2015; güncel değil — yazarlar: aynı NIOSH-eki tekrarlanmadı); 30-günlük öz-bildirim (hatırlama-yanlılığı → küçük-tahmin uyarısı, P66); CPS-serisiyle birebir-karşılaştırılamaz tanım; ek-iş/gündüz-bildirimli-gece (%6.7) maruziyet-sızıntısı gösterir.
- **İstatistik sorunları:** çok-sayıda tabaka-PR (düzeltmesiz çoklu-karşılaştırma); küçük-hücre baskılama (≤30 yanıtsız raporlanmaz).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** yazarlar çıkar çatışması beyan etmedi (P71); fon bilgisi çıkarılmadı.
- **Tekrarlanabilirlik (K10):** NHIS-2015 eki tekrarlanmadığı için AYNI-tanımlı tekrar YOK; NHANES-2005–10 (%17, geniş-tanım) yön-uyumlu komşu-ölçüttür.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — YAZILMADI; ana oturum hükmeder)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (YAZILMADI)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Presser CPS-1991/1997 sabit-gece serisi (refs 18–19,22–23); Beers-2000 + McMenamin-2007 MLR CPS-1997/2004 düzenli-vardiya tabloları (refs 20–21,24); BLS flex2 2017–18 olağan-vardiya dağılımı (~%16 gündüz-dışı; yazar atfı); NHANES-2005–10 gece-çalışması %17 çalışması (ref 54).
- **Açtığı veri açığı:** 2004-sonrası sınıf-ayrışmalı CPS zincirinin AYNI-tanımla devamı yok (2015 NHIS-eki tekil); 2015-sonrası ABD gece-trendi tanımsız.
