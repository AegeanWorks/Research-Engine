# ÇALIŞMA KAYDI — S01.14 T300-L2 makro-dağılım TEK-dize taraması (VA-196 turu)

> Tur-300 L2 (VA-196) TEK arama-dizesi taraması · Soru: S01.14 makrobesin tercihi dağılımı (tirzepatid/semaglutid) · şablon: `99_SABLONLAR/calisma-kaydi.md` · kural: figürler + supplementler kanıt sayılır, abstract asla kanıt sayılmaz; bireysel-dağılım (SD/range/waterfall/IPD) raporlayan öne çıkarılır, raporlamayan **ölçülmemişlik** diye işaretlenir (null DEĞİL — K12f); sayı uydurulmaz.

---

## KÜNYE
- **Başlık:** S01.14 T300-L2 TEK-dize taraması: TITLE_ABS üç-kavram kesişimi (ilaç × makro × dağılım/bireysel) — 7 aday tarandı, 2'si tam-metin figür düzeyinde doğrulandı
- **Yazarlar / yıl / dergi:** Bu kayıt birincil çalışma değildir, taramadır. Adaylar (yıl / ilk yazar / dergi): 2026 Sawada / Endocrinol Diabetes Metab; 2026 Jansson / Obes Rev; 2026 Kemmotsu / JCEM Case Rep; 2025 Ponzo / Nutrients; 2023 Geisler / Diabetes Obes Metab; 2024 Bacus / Obes Pillars; 2021 Aaseth / Biomed Pharmacother. Detay aday listesinde.
- **DOI / PMID:** Sorgu-hitleri: PMID 42552642; PMID 41491340; PMID 41971636; PMID 41228390; PMID 36054312; PMID 39416284; PMID 34082399 (DOI'ler aday listesinde)
- **Tam metne erişildi mi:** kısmen evet — 2 OA insan-beslenme çalışması tam-metin figür düzeyinde okundu (Sawada PMC13437943 Fig 1–2 + Tab 1–4; Ponzo PMC12610383 Tab 1–3 + Fig 1–4 metni). Diğer 5 aday abstract-seviyesinde tarandı (Jansson derleme, Kemmotsu olgu, Geisler hayvan, Bacus 7-olgu serisi, Aaseth derleme); figür doğrulaması yapılmadı → bu 5 satır iddia üretmez, yalnızca tarama-notudur.
- **Supplement okundu mu:** kısmen — Sawada Suppl Tab S1–S2 atıfları metinden görüldü, hücre indirilmedi; Ponzo Table S1 + Fig S1–S2 atıfları görüldü, hücre taşınmadı. Supplementten sayı uydurulmadı.
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-196 turu T300-L2 arama ajanı

## SINIFLANDIRMA
- **D kodu:** D0 (bu kayıt için — tarama kaydı, birincil kanıt üretmez; adayların kendi D'leri aday listesinde ayrı yazılır)
- **E kodu:** — (taramada doz yok) · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat → E-hükmü aday kayıtlarına bırakıldı, bu taramada verilmedi
- **İlgili katman(lar):** L1 (organizma-düzeyi enerji/makro akışı), L3 (ödül/davranış: tercih/craving bağlamı)
- **İlgili hipotez kartı/kartları:** S01.14 (Ö1 bireysel heterojenite / Ö4 sıkı-null-dağılım); VA-196 (bireysel makro-%E Δ SD/range/waterfall + wanting-intake eşleşmesi + süre-tabakası)
- **Rakip model bağlantısı:** M-OBS (gözlemsel adaylar için bağlam), M-EBM (alım-kolu arka-planı); bu tarama model testi yapmaz

## TASARIM
- **Model sistemi:** Europe PMC REST `search` üzerinde TITLE_ABS üç-kavram kesişimi; insan + hayvan + derleme + olgu karışık döndü (tür ayrımı aday listesinde)
- **n:** hitCount **7** ; döndürülen **7/7** (pageSize 25 ilk dilim, tamamı tarandı; relevance-sıralı değil, Europe PMC dönüş sırası)
- **Süre:** Filtre `FIRST_PDATE:[2020-01-01 TO 2026-12-31]` (2020–2026); sorgu tarihi 2026-11-04
- **Maruziyet / müdahale:** TEK sorgu dizesi (değiştirilmeden):
  `TITLE_ABS:(tirzepatide OR semaglutide) AND TITLE_ABS:(macronutrient OR carbohydrate) AND TITLE_ABS:(distribution OR waterfall OR "individual")`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** Kapsam-dışı eleme: non-food reward, farmakovijilans, saf-farmakoloji (başlık/özet S01.14 makro-dağılım içermiyorsa elendi — aşağıda gerekçeli)
- **Randomizasyon:** yok (tarama) · **Körleme:** katılımcı — / uygulayıcı — / analiz — (taramada uygulanamaz)
- **Birincil sonlanım (önceden belirlenmiş):** Her adayda `bireysel-dağılım raporlandı mı (SD/range/waterfall/IPD)` + `wanting-intake birlikte mi`; S01.14 Ö1/Ö4 kapanır mı
- **Ölçüm yöntemi:** TITLE_ABS kesişimi + tam-metin Fig/Tab taraması (Sawada FFQg + BIA; Ponzo FFQ + MDS + WinFood; diğerleri abstract-seviyesi)
- **Kayıt (registry) no ve protokol uyumu:** (K9) Taramada protokol yok; aday registry'leri aday satırında (Sawada etik 2021245NI; Ponzo CS/662; diğerleri bildirilmedi/aranmadı)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi — Geisler 2023 sıçan/fare choice-paradigması bu taramada insan-dağılıma taşınmadı (E-tavanı + tür-mesafesi)
- [ ] Diğer hayvan-kontrolleri bu taramada hüküm üretmez (tek hayvan aday, düşük öncelik)

Hücre çalışması ise (§3.4):
- Hücre adayı yok — uygulanamaz

İnsan taraması ek kontrolleri:
- Üçüncü kavram (`distribution OR waterfall OR "individual"`) pratikte çoğunlukla özet-içi `individual/individuals/individualized` kelimesiyle eşleşti; gerçek waterfall/IPD anlamı taşımaz → hitCount kanıt sayılmaz
- Abstract-only hüküm vermez (§6.2); aşağıda figür-doğrulanmış 2 aday dışındaki sayısal cümleler ön-nottur

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| A1. Sawada 2026 oral-semaglutid Japon-T2D prospektif gözlemsel (n=25 analiz; 33 onam, 8 dışlama: kesme 4 + takip-kaÇırma 3 + BIA-eksik 1) — makro-%E DAĞILIMI | Bazal %E: KH %52.5±1.3; protein %15.5±0.5; yağ %32.1±0.9 (mean±SE) | 3-ay %E: KH %53.7±1.3; protein %15.9±0.4; yağ %30.4±1.0 (mean±SE) | +%1.2 / +%0.4 / −%1.7 %E-puanı | — | hepsi ns (paired t / Wilcoxon) | Tab 3 + Fig 2 (means-only bar; SD/range/waterfall/IPD YOK) |
| A1-enerji (mutlak, %E DEĞİL — karıştırma uyarısı) | 2032.5±152.4 kcal/gün; KH 250.9±23.6 g; protein 76.6±4.6 g; yağ 71.4±4.8 g (mean±SE) | 1618.2±90.0 kcal/gün; KH 203.6±12.6 g; protein 63.6±3.1 g; yağ 54.9±3.6 g (mean±SE) | −414.3 kcal; −47.3 g; −13.0 g; −16.5 g | ~−%20 enerji | p<0.01 (hepsi) | Tab 3 (Glass's Δ −0.54/−0.40/−0.57/−0.69) |
| A1-cinsiyet tabakası (dağılım yerine geçmez) | Erkek baz: KH %51.8±2.4; yağ %32.8±1.6 / Kadın baz: KH %53.1±1.5; yağ %31.4±1.0 | Erkek 3-ay: KH %55.7±1.9 ns; yağ %28.8±1.3 p<0.05 / Kadın 3-ay: KH %51.8±1.6 ns; yağ %31.9±1.5 ns (mean±SE) | — | — | Tab 4'teki p'ler aynen | Tab 4 |
| A2. Ponzo 2025 kesitsel T2D Torino (n=103; 52 GLP-1RA vs 51 diğer oral) — makro-%E DAĞILIMI | Diğer-ilaç: enerji 1568±294 kcal; KH 183±36.8 g (%44); protein 60.1±13.9 g (%15); yağ 67.9±18.2 g (%39) (mean±SD) | GLP-1RA: enerji 1514±353 kcal; KH 176±48.5 g (%44); protein 60.5±17.1 g (%16); yağ 67.3±20.5 g (%40) (mean±SD) | Δ ~−54 kcal; −7 g; +0.4 g; −0.6 g | — | enerji/makro ns (yalnız MUFA p=0.03) | Tab 2 (SD'li; range/waterfall/IPD YOK) |
| A2-MDS (dağılım-figürü VAR ama makro-Δ DEĞİL) | Diğer-ilaç MDS 4.39±1.60, medyan 4 [2–9] | GLP-1RA MDS 4.31±1.39, medyan 4 [2–7] | −0.08 puan | — | p=0.78 (mean) / p=0.82 (medyan) | Tab 1 + Fig 2 (MDS skor-dağılımı; bireysel waterfall DEĞİL) |
| A2-süre tabakası (<1y n=11 / 1–2y n=19 / >2y n=22) | — | enerji 1511±270 / 1488±318 / 1538±424 kcal (mean±SD) | gruplar-arası fark YOK | — | ns (ANOVA/Kruskal-Wallis) | Tab 3 + Fig 3 |
| A3. Jansson 2026 sistematik derleme (41 RKÇ, N=50690) — birincil dağılım | ölçülmemişlik (derleme; 2 çalışma dışında diyet-raporu YOK) | ölçülmemişlik | hesaplanamaz | — | — | Abstract + kayıt (§3; tam-metin borcu; sayı taşınmadı) |
| A4. Kemmotsu 2026 olgu (23y kadın, nonobez, non-diyabetik, tirzepatid 2.5 mg ×2) — ketoasidoz | ölçülmemişlik + kapsam-dışı (n=1 olgu; makro-dağılım ölçülmedi) | ölçülmemişlik | hesaplanamaz | — | — | Abstract-seviyesi ön-not; Fig borcu yok |
| A5. Geisler 2023 kemirgen choice-paradigması (fare+sıçan, TZP/GIPR/GLP-1R) — yağ-seçici baskı | chow/palatable paralel ölçüm (grup-ort) | tirzepatid altında palatable-baskı, chow-korunur; Crisco-lipid selektif ↓ (grup-ort) | sayı taşınmadı (hayvan; S01.14'e taşınamaz) | — | — | Abstract-seviyesi ön-not; Fig borcu açılmadı |
| A6. Bacus 2024 7-olgu retrospektif (GLP-1RA + MRP Optifast) — kombine seri | ölçülmemişlik (figür-doğrulanmadı; n=7) | ölçülmemişlik | hesaplanamaz | — | — | Abstract-seviyesi ön-not; tam-metin Fig borcu VA'ya kalır |
| A7. Aaseth 2021 derleme (diyet+ilaç güncelleme) — arka-plan | ölçülmemişlik (derleme; birincil IPD yok) | ölçülmemişlik | hesaplanamaz | — | — | Abstract-seviyesi ön-not; kayıt açılmadı |

- **Dağılım ölçüsü:** Sawada mean±SE (SEM → SD'ye çevrilmedi, grup-SD verilmedi); Ponzo mean±SD (SD VAR ama kesitsel grup-SD, bireysel-Δ SD DEĞİL); hiçbir adayda bireysel Δ(karb-%E) SD/range/waterfall/IPD-tablosu YOK → **7/7 ölçülmemişlik (K12f)** bireysel-dağılım için
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Sawada mutlak baz+takip mean±SE Tab 3'te tam; Ponzo kesitsel mutlak mean±SD Tab 2'de tam; diğer 5 adayda mutlak-baz bu taramada aranmadı (sayı uydurulmadı)
- **Doz–yanıt (K4):** değerlendirilemedi — Sawada %76 3 mg + %20 7 mg + %4 14 mg ama doz-tabakalı makro-%E YOK; Ponzo doz-aralıklı (sema 0.25–1 mg) ama doz-tabakası YOK; diğerlerinde doz-dağılım ilişkisi kurulmadı
- **Zaman seyri:** etki günü/saati YOK — Sawada tek 3-ay penceresi; Ponzo kesitsel + süre-alt-grubu ns; süre-gradyanı (6/24/60 hf) bu sorguyla KAPANMADI
- **Etki büyüklüğü (standardize):** Sawada Glass's Δ raporlu (enerji −0.54, tuz −0.71 vb. — Tab 3'ten aynen); Ponzo post-hoc güç protein-%E %81 (metinden); bireysel-Δ için standardize etki hesaplanamaz (payda yok)
- **Dropout / kayıp veri:** Sawada %24.2 (33→25); Ponzo kesitsel (kayıp-yok, seçim-yanlılığı: GLP-1RA BMI 30.0 vs diğer 26.1, p<0.01); diğerlerinde bu taramada aranmadı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Sawada Fig 2 = yalnızca ortalama-%E bar (bireysel nokta YOK — waterfall yok); Ponzo Fig 1 = kılavuz-karşılama % bar + Fig 2 = MDS skor-dağılımı + Fig 3 = süreye-göre makro-% + Fig 4 = haftalık porsiyon (bireysel-Δ waterfall DEĞİL); Fig'lerden sayı okunmadı, dijitleme yapılmadı

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Bu TEK-dize 7 vuruşun 2'si S01.14'e doğrudan komşudur ve İKİSİ de aynı grup-ortalama hükmünü verir: **mutlak alım paralel-küçülür, makro-%E seçici-kayma göstermez** (Sawada 3-ay %E ns; Ponzo gruplar-arası %E ns + süre-alt-grubu ns). Grup-SD düzeyinde dağılım VERİSİ kısmen vardır (Ponzo SD'li Tab 2; Sawada SE'li Tab 3–4 + cinsiyet-tabakası), AMA **bireysel Δ(karb-%E) SD/range/waterfall/IPD-şekli 7/7'de raporlanmamıştır** → Ö1/Ö4 bireysel-düzeyde bu sorguyla test EDİLEMEZ. Üçüncü kavramın (`distribution/waterfall/individual`) vuruşların çoğunda özet-içi `individual(s)/individualized` kelimesiyle geldiği doğrulandı; gerçek dağılım-verisi sanılmamalıdır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (1) `hitCount 7 = 7 dağılım-kanıtı` DEĞİLDİR (5'i olgu/hayvan/derleme/arka-plan). (2) Sawada'daki −414 kcal + Ponzo'daki grup-null, bireysel-karb-kayması kanıtı DEĞİLDİR (K12e: ortalama ≠ birey). (3) Ponzo Fig 2 MDS-dağılımı + Fig 1 kılavuz-barları makro-%E waterfall DEĞİLDİR. (4) Geisler'deki kemirgen yağ-seçiciliği insan-%E'ye taşınamaz (tür + doz + choice-bağlam tavanı). (5) Kemmotsu n=1 ketoasidoz S01.14 heterojenite-kanıtı DEĞİLDİR. (6) Jansson/Aaseth derlemelerindeki boşluk-tespiti birincil IPD yerine KONAMAZ.
- **Nedensellik etiketi (K6):** etiket YOK (tarama kaydı; aday-bazında: Sawada KORELE pre-post + ko-müdahale, Ponzo KORELE kesitsel, Geisler hayvan, diğerleri etiketsiz) · **Gerekçe:** bu dosyada maruziyet-sonlanım çifti kurulmadı
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil — taramada ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** Sawada doğrudan insan + klinik doz (oral sema, çoğunluk 3 mg; Japon-T2D, n=25, 3-ay); Ponzo doğrudan insan + klinik doz (sema/dula T2D-dozu, İtalyan-T2D, kesitsel); çeviri-mesafesi DOZDA değil SORUDADIR (bireysel-dağılım sorulmadı/raporlanmadı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Sawada: oral-semaglutid toplam-enerji + yağ-% + tuz-azalışı ile %E-dağılımı değişmeden korundu, el-kavrama korundu; Ponzo: GLP-1RA/diğer gruplar benzer kötü-diyet-kalitesi + düşük-MDS, tedavi-süresiyle değişmedi; Jansson: RKÇ'lerde diyet-değişimi raporlama-boşluğu; Geisler: tirzepatid kemirgende yağ-tercihini selektif baskılar; Bacus: MRP+GLP-1RA kombinasyon deneyimi; Aaseth: LC + GLP-1 yardımı + lif-vurgusu; Kemmotsu: nonobez bireyde tirzepatid-ilişkili öglisemik ketoasidoz. Yazar cümleleri veri sayılmaz.
- **Veriyle uyumlu mu:** Sawada + Ponzo grup-ortalama cümleleri Fig/Tab ile uyumlu (bu kayda taşınan sayılarla sınırlı) · **Fark nerede:** hiçbir yazar bireysel makro-%E waterfall/IPD iddiası kurmaz; bu taramanın `ölçülmemişlik` hükmü yazar-iddialarıyla ÇELİŞMEZ (eksiklik, çelişki değil)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) TITLE_ABS üç-kavram daralması SURMOUNT/STEP/CRAVE/faz-1 dağılım-eklerini YAKALAMAZ (başlıkta `distribution/waterfall/individual` geçmediği için) → bu sorgunun yokluğu yokluk-kanıtı DEĞİLDİR (VA-196 T281/T300-P2/P3 kayıtlarıyla birlikte okunmalı). (2) Sawada: tek-merkez, n=25, yapılandırılmış diyet-danışmanlığı + DPP-4i-kesme/SGLT2-artışı ko-müdahaleleri ayrıştırılmadı; FFQg geri-çağırma + BIA dolaylı. (3) Ponzo: kesitsel + seçim-yanlılığı (GLP-1RA daha obez) + öz-bildirim FFQ + düşük-enerji-bildirimi şüphesi + küçük süre-alt-grupları. (4) Diğer 5 aday S01.14 birincil-kayıt standardında okunmadı.
- **İstatistik sorunları:** Sawada çoklu-karşılaştırma düzeltmesiz + SE-raporlama (SD'ye çevrilmedi); Ponzo güç-hesabı post-hoc (protein-%E) + alt-grup güçsüz; bireysel-dağılım için güç/test YOK (ölçüm yok); Fig'lerden görsel-tahminle sayı çıkarılmadı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Sawada hastane-içi (çıkar-beyanı yok); Ponzo fonlamasız + çıkar-beyanı yok; Jansson OSF-kayıtlı; Geisler/Bacus/Aaseth bu taramada çıkar-taranmadı (kayıt-açılmadığı için).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu taramada test EDİLMEDİ; S01.14 ortalama-null yönü T281 12-kayıt + T300-P2 ile aynı yöndedir (bu dosya yeni tekrar sayılmaz).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no Stage 3'te ana-oturum verir — buraya numara uydurulmadı): grup-ortalama `makro-%E seçici-kayma-YOK` yönü (Sawada 3-ay ns + Ponzo gruplar-arası ns) — ORTALAMA-null hanesine malzeme; bireysel-haneye malzeme YOK
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (ölçülmemişlik zayıflatma DEĞİLDİR — K12f: `ortalama-raporlama ≠ null`; bu sorguda bireysel-dağılım lehine/aleyhine hüküm kurulamaz)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Bacus 2024 tam-metni (n=7 bireysel-seyir var mı — Fig borcu); Geisler 2023 tam-metni (Fig choice-dağılımı — hayvan, düşük öncelik); Jansson 2026 tam-metni (2 diyet-raporlayan RKÇ'nin kimliği — L3 hedefli); T281 L1 Fig-borçları (faz-1/CRAVE/SURMOUNT ekleri bu sorguya takılmaz, ayrı künye gerekir)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı Stage 3'te numaralanır): VA-196 aynen açık — bireysel makro-%E Δ (SD/range/waterfall/IPD) + wanting-intake BİREYSEL eşleşmesi + süre-tabakası bu 7 vuruşun hiçbirinde YOK; prospektif tartımlı-makro + VAS-batarya + IPD-waterfall ihtiyacı sürer (sema≠tirz ajan-ayrı)

## TEKRAR-ÜRETİM
```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(tirzepatide OR semaglutide)
         AND TITLE_ABS:(macronutrient OR carbohydrate)
         AND TITLE_ABS:(distribution OR waterfall OR "individual")
         AND FIRST_PDATE:[2020-01-01 TO 2026-12-31]
  &format=json&pageSize=25&resultType=core
# Tarih damgası: 2026-11-04 · hitCount: 7 · Döndürülen: 7/7 tarandı
# PMID'ler: 42552642, 41491340, 41971636, 41228390, 36054312, 39416284, 34082399
```

(End of file — T300-L2 TEK-dize taraması; figür-doğrulanmış 2 aday + 5 abstract-ön-not; bireysel-dağılım 7/7 ölçülmemişlik, K12f.)
