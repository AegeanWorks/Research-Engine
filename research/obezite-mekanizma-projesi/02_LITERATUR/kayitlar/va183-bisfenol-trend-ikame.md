# VA-183 — Bisfenol metabolit-trendi + ikame-analizi + eklemli-seri taraması

## KÜNYE
- Tarih: 2026-11-04
- Alt-tur: VA-183 trend (tek arama-dizesi görevi)
- Arama dizesi: `TITLE_ABS:(bisphenol OR BPA OR BPS OR "bisphenol A") AND TITLE_ABS:(trend OR "time series" OR NHANES OR urine) AND TITLE_ABS:(decline OR decrease OR substitution OR replacement)`
- Kanallar: Europe PMC REST + web (PubMed/PMC/ACS Omega/Environ Res)
- Europe PMC sorgu-iz: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(bisphenol%20OR%20BPA%20OR%20BPS%20OR%20%22bisphenol%20A%22)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22%20OR%20NHANES%20OR%20urine)%20AND%20TITLE_ABS:(decline%20OR%20decrease%20OR%20substitution%20OR%20replacement)&format=json&pageSize=25&resultType=core`
- Birincil trend kaydı: Ye X, Wong LY, Kramer J, Zhou X, Jia T, Calafat AM. Urinary Concentrations of Bisphenol A and Three Other Bisphenols in Convenience Samples of U.S. Adults during 2000–2014. Environ Sci Technol. 2015;49(19):11834-11839. DOI:10.1021/acs.est.5b02135 — PMID:26360019, PMCID:PMC7948051
- Destek-ikame kaydı: Lehmler HJ, Liu B, Gadogbe M, Bao W. Exposure to Bisphenol A, Bisphenol F, and Bisphenol S in U.S. Adults and Children: NHANES 2013–2014. ACS Omega. 2018;3(6):6523-6532. DOI:10.1021/acsomega.8b00824 — PMID:29978145, PMCID:PMC6028148
- Destek-trend kayıtları (özet-düzeyi, TASLAK): Gyllenhammar I vd. Environ Res. 2017;153:48-54 — PMID:27898309 (Uppsala 2009–2014); van Woerden I vd. Environ Res. 2019;176:108515 — PMID:31195292 (NHANES 2003–2014 emerging-adult)
- PMID doğrulama (Europe PMC REST `EXT_ID:<PMID>`, `resultType=core`): `26360019` hitCount=1, inEPMC=Y, inPMC=Y, PMCID:PMC7948051; `29978145` hitCount=1, inEPMC=Y, inPMC=Y, PMCID:PMC6028148, isOpenAccess=Y; `27898309` + `31195292` ikili-çekim hitCount=2, her ikisi inEPMC=N, inPMC=N (abonelik-duvarı)
- Geri çekme taraması: Dört PMID'in REST kaydında `commentCorrectionList`/retraction bayrağı YOK; Europe PMC `citedByCount` 321 (26360019) / 401 (29978145) / 94 (27898309) / 26 (31195292); retracted/retraction kaydı bulunamadı

## SINIFLANDIRMA
- D (tasarım kanadı): D-trend — tekrarlı-kesitsel popülasyon trendi + tek-nokta NHANES kesiti (longitudinal birey takibi değil)
- E (kanıt yönü): E-gözlemsel — idrar bisfenol düzeyi zaman serisi + ikame-kompozisyonu
- Katman: Katman-2 (maruziyet-trendi; hastalık-sonlanımı yok)
- H: H-omurga dışı — OMURGA KİLİDİ: H-kartı omurgası yeniden okunmadı, mevcut H-senteze ekleme/çıkarma yapılmadı
- Rakip: R-trend-ikamesi — düşen BPA'ya karşılık BPS/BPF artışı (ikame); "BPA düşüşü = bisfenol yükü bitti" okuması rakip-ikame tarafından yasaklanır
- K1: Tek-spot idrar + kesitsel tasarım nedensellik kuramaz; yalnızca popülasyon-düzeyi maruziyet değişimi okunur
- İKAME-TAVANI: "BPA-free" = risksiz-değil; BPS/BPF östrojenik + preadiposit-farklılaşma sinyali taşır, toplam-bisfenol tavanı aşılamaz
- EKLEMLİ≠AYRI KURALI: Aynı-popülasyonda bisfenol-trendi × adipozite-joint model/Fig/Tab yoksa kesitsel bisfenol×obezite çalışmaları eklemli sayılmaz
- Erişim: Birincil (Ye) + destek (Lehmler) açık erişim (PMC7948051 author-manuscript / PMC6028148 OA); kapalı tam-metinler TASLAK sayılıp K12f işletildi (aşağıya bakınız)

## TASARIM
- Kaynak popülasyon (birincil): ABD yetişkin convenience-örneklemi, 2000–2014 arası 8 zaman noktası, n=616 arşiv idrarı (Ye vd. 2015, CDC NCEH analizi)
- Kaynak popülasyon (destek-kesit): ABD genel popülasyonu, NHANES 2013–2014, n=2676 (yetişkin n=1808 + çocuk n=868; Lehmler vd. 2018)
- Kaynak popülasyon (destek-trend, TASLAK): Uppsala ilk-kez-anne kohortu 2009–2014 (Gyllenhammar 2017, özet-düzeyi; n tam-metin duvarı arkası) + NHANES 2003–2014 emerging-adult (18–25) vs 26+ karşılaştırması (van Woerden 2019, 6 döngü; n özet-dışı TASLAK)
- Örnek: Tek-spot idrar; toplam (serbest+konjuge) BPA/BPS/BPF/BPAF; HPLC-izotop-dilüsyon-MS/MS; LOD: BPA 0.2 / BPF 0.2 / BPS 0.1 µg/L (Lehmler); Ye döneminde BPS/BPF LOD ≤0.1 µg/L
- İstatistik (birincil): Dönem-içi GM + deteksiyon-sıklığı; 2010→2014 BPA düşüş + BPS artış eğilim-testi (p=0.04, β=0.15, sayısal-okuma ile); BPF'te belirgin eğilim YOK
- TEK-SPOT-TAVANI: Kısa-yarı ömürlü bisfenoller için tek-spot bireysel kronik maruziyeti temsil etmez; yalnızca döngü-düzeyi GM/deteksiyon trendi yorumlanır, birey-doz çıkarımı YOK

## VERİ
- Dönem (baz→uç): Birincil 2000 (baz) → 2014 (uç), 8 nokta; destek NHANES kesiti 2013–2014; dış-trend 2009–2014 (Uppsala) + 2003–2004 → 2013–2014 (NHANES emerging-adult)
- n (toplam + kırılım): Ye n=616 (8 nokta toplamı); Lehmler N=2676 (yetişkin 1808 + çocuk 868); Casey NHANES 2003–08 tamamlayıcısı N=4658 (1455 / 1498 / 1705 döngüleri, BPA-ortanca izi için)
- Mutlak + baz ifadesi (K8):
  - Ye GM-aralığı (8 nokta): BPA 0.36–2.07 µg/L (deteksiyon %74–99) | BPF 0.15–0.54 µg/L (%42–88) | BPS <0.1–0.25 µg/L (%19–74) | BPAF <%3 (seyrek)
  - BPS deteksiyon artışı: 2000'de %25 → 2014'te %74 (+49 puan; ~3 kat); GM 2010'de hesaplanamaz-düzeyden 2014'te 0.25 µg/L'ye
  - Lehmler NHANES 2013–14 mutlak medyan: yetişkin BPA 1.24 / BPF 0.35 / BPS 0.37 µg/L; çocuk BPA 1.25 / BPF 0.32 / BPS 0.29 µg/L; deteksiyon BPA %95.7 / BPS %89.4 / BPF %66.5
  - NHANES-BPA-düşüş izi (Casey 2013, 2003–08): ortalama 4.78 → 4.16 → 3.76 ng/mL (03-04→07-08 −%21.3 kayıt-hesabı); ortanca 2.8 → 2.1 → 2.0 ng/mL (−%28.6 kayıt-hesabı); van Woerden 2003-04→2013-14 emerging-adult'ta daha dik BPA düşüşü (kreatinin-dahil β=-0.051, p=0.002; hariç β=-0.071, p=0.001)
  - Uppsala yönü (TASLAK, sayı yok): BPA-aşağı + BPF-yukarı (Gyllenhammar özet-cümlesi; tam-metinsiz sayı çıkarılmadı)
- Fig/Tab sayımı: Birincil Ye — Figür 1 (A: GM-trend eğrisi, 8 nokta, n=616) + Tablo 1 (yıl×bileşik GM + deteksiyon-%, N=616) = 1 Fig + 1 Tab; destek Lehmler — kesit Tab 2–3 + Fig 1–2 (n=2676, trend-eğrisi DEĞİL, ikame-kompozisyon kanıtı); tamamlayıcı Casey — Figür 1 boxplot (n=4658, BPA-ortanca düşüş-eğrisi)
- İkame-bağı (neden ikame okunur): Termal-fiş üreticisinin 2006'dan itibaren BPA→BPS geçişi (Ye tartışma) + Lehmler 2013–14'te BPS/BPF'in ~%66–89 deteksiyonla neredeyse-ubikiter oluşu; BPF'te monoton trend YOK (hardal-gıdası doğal-kaynak karışımı notu)

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (ham-veri okuması): 2000→2014 ABD convenience-penceresinde BPA GM/deteksiyon yüksek-bazdan 2010-sonrası-aşağı döndü; aynı pencerede BPS deteksiyonu %25→%74'e ve GM <0.1→0.25 µg/L'ye yükseldi (p=0.04); BPF dalgalı-seyirli, trendsiz. NHANES 2013–14 kesiti ikameyi doğrular: BPA medyanı (~1.24 µg/L) BPS+BPF toplamına (~0.7 µg/L) hâlâ üstündür ama BPS/BPF artık örneklemin çoğunluğunda saptanır. NHANES 2003–08→2013–14 BPA-ortanca düşüşü (−%29 bandı) emerging-adult'ta daha diktir.
- K7 (yorum-katmanı, K1+İKAME-TAVANI ile): Bu, popülasyon-düzeyi maruziyet-kompozisyonu değişimidir; "BPA düştü → obezojen-yük düştü" çıkarılamaz. BPS/BPF'in östrojenik + adipojenik sinyali (in-vitro preadiposit + çocuk-kesit BPS-obezite OR'ları AYRI-kanıt) toplam-bisfenol risk-tavanını korur; "BPA-free = risksiz" okuması YASAK. Aynı-bireyde eklemli nedensellik kurulamaz.
- K8 kontrolü: baz (2000 GM-aralığı + 2003–04 NHANES ortanca 2.8 ng/mL) + dönem (→2014 / →2013–14) + n (616 + 2676 + 4658-kırılım) + mutlak iz (GM-aralıkları + medyanlar + deteksiyon-%ler) birlikte verildi.

## YAZAR İDDİASI
- Ye vd. 2015: "BPA-kullanımı azalırken ikamelerin kullanımı artabilir; GM değişimleri maruziyetin BPA'da azaldığına / BPS'te arttığına işaret eder; ulusal-temsili veri doğrulanmalıdır." (nedensel atıf yok; termal-kâğıt BPS-geçişi örnek-hipotez)
- Lehmler vd. 2018: "BPF/BPS üretiminde BPA-ikamesi sürüyor; genel ABD popülasyonunda ikame-maruziyeti neredeyse-ubikiter; demografik/yaşam-tarzı farkları var, daha fazla maruziyet-kaynak çalışması gerekir." (risk-sıralaması yok)
- Gyllenhammar vd. 2017 (özet): "Regüle ftalat/BPA-aşağı + ikame (BPF/DiNCH)-yukarı ıraksak-trend; önlemler maruziyeti kaydırdı." (nedensellik iddiası yok)
- Kayıt notu: Yazar-iddiaları K6'dan ayrık tutuldu, üstüne ek yorum eklenmedi.

## ZAYIFLIKLAR
- TEK-SPOT-TAVANI (yapısal): Tek-spot idrar + kısa-yarı ömür; Haines/Christensen-uyarısı (kreatinin-düzeltmesi BMI ile sahte ilişki) trendi hastalıkla birleştirmeyi yasaklar — van Woerden'de BPA×BMI ilişkisi kreatinin-dahilken null (β=0.031, p=0.747), hariçken pozitif (β=0.528, p<0.001); metrik-kırılganlığı kanıtı.
- Tasarım: Ye convenience-örneklem (aynı-donörün farklı-yıllarda tekrarı dışlanamaz, arşiv-degradasyon tartışmalı ama toplam-ölçümle sınırlandı); tekrarlı-kesitsel, birey-takibi yok; LOD-değişimi kalıntı-karışım.
- Kapsam: 2000–2014 penceresi; 2014-sonrası (BPS/BPF-yaygınlık dönemi) bu kayıtta yok; üretim/ürün-içerik verisi eksik (yazarın kendisi belirtiyor).
- K12f: Gyllenhammar + van Woerden tam-metni kapalı → TASLAK sayıldı, sayısal GM/LOD-tablosu çıkarılmadı; yalnızca özet-yönü + van Woerden β/p (özette açık) alındı. Kapalı-tam-metne ihtiyaç duyulursa TASLAK sayılıp sayısal çıkarım yapılmaz.

## BAĞLANTILAR
- EKLEMLİ-arama sonucu: BULUNAMADI. Sorgu-iz (yukarıdaki Europe PMC dizesi) + web taramasında aynı-popülasyonda bisfenol-trendi × adipozite-joint analizi (trend-eğrisinin BMI/WC/obezite ile aynı modelde/aynı Fig/Tab'da birleştirildiği çalışma) Fig/Tab düzeyinde çıkarılamadı.
- EKLEMLİ≠AYRI KURALI işletildi — aşağıdakiler AYRI kanıt sayıldı, eklemli sayılmadı:
  - (a) Liu vd. Lancet Planet Health 2017 (NHANES 2013–14, yetişkin kesit): BPA Q4/Q1 genel-obezite OR 1.78 (%95 GA 1.10–2.89, p-trend=0.04), abdominal-obezite OR 1.55 (1.04–2.32); BPF/BPS null (medyan BPA 1.3 vs BPF 0.3 / BPS 0.4 ng/mL notuyla). Kesitsel → eklemli DEĞİL.
  - (b) Jacobson/Trasande vd. J Endocr Soc 2019 (NHANES 2013–16, n=1831, 6–19y): ln-BPS → genel-obezite OR 1.16 (1.02–1.32), abdominal-obezite OR 1.13 (1.02–1.27); BPF-deteksiyon → abdominal-obezite/kilo-Z pozitif. Kesitsel → eklemli DEĞİL.
  - (c) Zhang vd. ESPR 2024 (NHANES 2011–16, n=2669): BPS-üst-kvartil → BMI +1.63 (0.61–2.65), WC +3.19 (0.64–5.73), kadınlarda daha güçlü; BPA/BPF null. Kesitsel + cinsiyet-tabakalı → eklemli DEĞİL.
  - (d) van Woerden 2019 BMI-modeli: BPA×BMI yalnızca kreatinin-hariç anlamlı (yukarıda) → metrik-uyarısı olarak kayıtta, eklemli DEĞİL.
- Omurga kilidi: Bu kayıt H-omurgasını değiştirmez; sentez/defter/ledger/Z-skoruna dokunulmadı.
