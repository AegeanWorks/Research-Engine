# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Shift work schedule and night work load: Effects on body mass index — a four-year longitudinal study
- **Yazarlar / yıl / dergi:** Buchvold HV, Pallesen S, Waage S, Bjorvatn B / 2018 / Scandinavian Journal of Work, Environment & Health
- **DOI / PMID:** 10.5271/sjweh.3702 / 29487940 (Europe PMC doğrulandı; inPMC:N)
- **Tam metne erişildi mi:** evet (yayıncı sayfası + CC-BY 4.0 PDF, 2026-11-04: sjweh.fi makale sayfası ve "Article (PDF)" bağlantısı; Europe PMC "Subscription required" etiketi yayıncı-açık-erişimini geçersiz kılmaz)
- **Supplement okundu mu:** evet/hayır — ayrı suplement dosyası yok (Europe PMC hasSuppl:N); yayıncı sayfası Özet + PDF Tablo 1–2 okundu
- **Kayıt tarihi / kaydeden:** 2026-11-04 / literatür alt-ajanı (VA-169 k5a turu; atama sorgusu Europe PMC REST, hitCount=382, tam-metin taramasıyla seçildi)

## SINIFLANDIRMA
- **D kodu:** (öneri) D3 — prospektif boylamsal kohort (4 yıl), sonuç HESAPLANMIŞ (anket öz-bildirim boy/kilo → BMI değişimi) → z-cap yok. Nihai kod ana oturum kararı.
- **E kodu:** (öneri) E4 — deneysel doz yok; gerçek-dünya vardiya-çizelgeleri (gündüz / iki-vardiya / üç-vardiya / yalnızca-gece / geceye-geçen / geceden-uzaklaşan) + yıllık-ortalama-gece-sayısı (sürekli doz), insanda gözlenen aralık içinde · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat (deneysel doz çalışması değil; doldurulamaz)
- **İlgili katman(lar):** (L1–L10 — §4) (ana oturum atar)
- **İlgili hipotez kartı/kartları:** (H##) (ana oturum atar)
- **Rakip model bağlantısı:** M-CIRC (vardiya → BMI-değişimi yolu; DOZ-YOK dilimiyle sınar — pozitif-kontrol + null-doz aynı çalışmada)

## TASARIM
- **Model sistemi:** insan popülasyonu; Norveç hemşireleri (SUSSH kohortu); yaş/cinsiyet dağılımı yayıncı özetinde tabakalı değil (regresyonda yaş + cinsiyet kovaryat)
- **n:** toplam 2965 (çizelge-alt-grupları: gündüz / iki-vardiya / üç-vardiya / yalnızca-gece / geceye-geçen / geceden-uzaklaşan; alt-grup n'leri PDF Tablo 1'de)
- **Süre:** 4 yıl prospektif izlem (çizelge + yıllık-gece-sayısı maruziyetiyle BMI-değişimi)
- **Maruziyet / müdahale:** vardiya sınıfı = çizelge-tipi (gündüz-sadece referans; iki-vardiya = gündüz+akşam; üç-vardiya = gündüz+akşam+gece; yalnızca-gece; geceye-geçen; geceden-uzaklaşan) + sürekli DOZ = yıllık-ortalama-gece-vardiyası-sayısı. Sınıf: gece-içeren çoklu-çizelge + gece-yükü dozu
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** gündüz-sadece hemşireleri (BMI-değişimi anlamsız grup; regresyonda referans)
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok (anket öz-bildirim) / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** BMI-değişimi (4-yıllık fark; bazal-BMI ayarlı)
- **Ölçüm yöntemi:** HESAPLANMIŞ — anket öz-bildirim boy/kilo → BMI (ölçüm ekipmanı yok; paired-t + çoklu-lineer-regresyon)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması var mı?) ön-kayıt bildirilmemiş; SUSSH anket kohortu; ayar-seti: bazal-BMI + cinsiyet + yaş + medeni-durum + evde-çocuk + mezuniyetten-beri-yıl

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): (uygulanamaz — insan kohortu)

Hücre çalışması ise (§3.4): (uygulanamaz — insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| 4-yıllık BMI-değişimi, grup-içi (paired-t) | gündüz: anlamsız kazanç (ns) | yalnızca-gece MD 1.30 (0.70–1.90); iki-vardiya MD 0.48 (0.20–0.75); üç-vardiya MD 0.46 (0.30–0.62); geceden-uzaklaşan MD 0.57 (0.17–0.84); geceye-geçen MD 0.63 (0.20–1.05) | — | — | tüm vardiya-grupları p<0.01; gündüz ns | Özet + PDF Tab 1 |
| Ayarlı BMI-değişim farkı vs gündüz (bazal-BMI + cinsiyet + yaş + medeni-durum + evde-çocuk + mezuniyet-yılı ayarlı) | gündüz [ref] | yalnızca-gece B=0.89 (0.06–1.72) | +0.89 kg/m² | — | p<0.05 | Özet + PDF Tab 2 |
| DOZ-sonlanımı: yıllık-ortalama-gece-sayısı → BMI-değişimi (aynı ayarlı model) | — | eğim ≈ 0 (anlamlı değil) | — | — | ns ("did not find any significant association") | Özet + PDF Tab 2 (regresyon tablosu) |
| Doz-yokluğu bağlamı: her çizelge-tipi kazançlı ama doz-eğrisi düz | gündüz ns (en düşük) | tüm vardiya-çizelgeleri anlamlı kazançlı (0.46–1.30) AMA gece-sayısı eğimi ns | — | — | grup-etkisi var / doz-etkisi yok ayrışması | Özet |

- **Dağılım ölçüsü:** ortalama-fark MD (%95 GA) paired-t; regresyon katsayısı B (%95 GA); doz-terimi ns
- **Baz değer (baseline) ve mutlak ölçek:** (K8) bazal-BMI regresyonda kovaryat (sayısal bazal-ortalamalar PDF Tablo 1'de; özet-dışı); 4-yıllık MD'ler 0.46–1.30 kg/m² bandında
- **Doz–yanıt (K4):** SÜREKLİ doz (yıllık-ortalama-gece-sayısı) + 6 çizelge-düzeyi ; monotonik DEĞİL (doz-eğimi ns iken grup-etkisi var) ; eğri şekli düz (flat)
- **Zaman seyri:** 4-yıllık tek-izlem-aralığı (ara-yıl kırılımı özet-dışı)
- **Etki büyüklüğü (standardize):** pozitif-kontrol B=0.89 (GA alt-sınırı 0.06 — sıfıra-dayalı, kırılgan); doz-etkisi ~0
- **Dropout / kayıp veri:** izlem-kaybı/eksik-veri-ele-alımı özet-dışı (PDF Yöntem'de; bu kayda alınmadı — ana oturum PDF'ten tamamlayabilir)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** doz-teriminin noktasal B/SH/p-değeri özette SAYISAL DEĞİL (yalnızca "no significant association" cümlesi + Tablo 2 atfı); figür yok

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** aynı ayarlı modelde ÇELİŞKİLİ İKİLİ: (i) yalnızca-gece vs gündüz pozitif-kontrol B=0.89 anlamlı; (ii) yıllık-gece-sayısı dozu BMI-değişimini ÖNGÖRMÜYOR (ns). Monoton doz-yanıt BEKLENTİSİ BOZULUYOR — "daha çok gece = daha çok BMI-artışı" veride yok.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "gece-vardiyası BMI'yı artırır" nedenselliği DEĞİL — öz-bildirim BMI + diyet/uyku/fiziksel-aktivite ayar-DIŞI (ayar-setinde yok); geceden-uzaklaşanların da anlamlı kazançlı olması (MD 0.57) kalıcılık/seçim-karıştırmasını akla getirir; B=0.89'un GA alt-sınırı 0.06 (sınırda anlamlılık).
- **Nedensellik etiketi (K6):** KORELE (doz-dilimi NULL) · **Gerekçe:** prospektif ama gözlemsel; doz-terimi ayarlı-ns; grup-etkisi ↔ doz-etkisi ayrışması monoton-nedenselliği zayıflatır
- **Ters nedensellik kontrolü (K7):** kısmen uygulanabilir; bazal-BMI ayarlı (entry-BMI kontrolü VAR) ama çıkış/tenure-seçimi (geceye-geçen/geceden-uzaklaşan alt-grupları) yön-analiziyle modellenmemiş
- **İnsana çeviri mesafesi:** doğrudan insan verisi ama ÖZ-BİLDİRİM BMI + tek meslek/tek ülke (Norveç hemşireleri) + özet-dışı kovaryatlar (uyku/diyet) yok

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "After adjusting for possible confounders, BMI increased significantly more among night workers compared to day workers" (doz-cümlesi: "We did not find any significant association between average number of yearly night shifts and BMI change")
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yazar-özeti pozitif-kontrolü (B=0.89) öne çıkarıyor; doz-YOKLUĞU aynı özette tek cümleyle geçiyor ama monoton-sürücü iddiasını bozan ana bulgu olarak çerçevelenmiyor

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** öz-bildirim boy/kilo (ölçüm yanlılığı); diyet/uyku/aktivite ayar-DIŞI; alt-grup n'leri + izlem-kaybı özet-dışı (PDF'te); tek ülke/tek meslek
- **İstatistik sorunları:** B=0.89 GA (0.06–1.72) sıfıra-dayalı (kırılgan anlamlılık); çoklu-grup karşılaştırmasında düzeltme bildirilmemiş; doz-teriminin noktasal tahmini özette yok (seçici-raporlama riski — PDF Tablo 2'den tamamlanmalı)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** fon: NordForsk 74809 (Europe PMC grantsList); çıkar çatışması özet-dışı
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var ___ ; etki büyüklüğü tekrarda ___ (ana oturum doldurur)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no) (ana oturum işler)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum işler — örn. "gece-yükü monoton BMI-artışı üretir" doz-iddiası; bu kayıt o iddiayı zayıflatır, grup-etki iddiasını değil)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** SUSSH-kohortunun kesitsel kardeş-çalışması Buchvold 2015 (PMID 26558686, PMC4642677 — gece-yükü↔BMI pozitif, β=0.055) — aynı kohortta kesitsel-pozitif ↔ longitudinal-doz-null çelişkisi izlenmeli
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı) (ana oturum işler — doz-terimi noktasal B/SH/p PDF Tablo 2'den çekilecek)
