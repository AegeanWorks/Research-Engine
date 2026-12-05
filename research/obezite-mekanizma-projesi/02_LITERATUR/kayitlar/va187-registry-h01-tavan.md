# ÇALIŞMA KAYDI — VA-187 Registry + H01-Tavanı (TASLAK)

> KURAL K1: Aşağıdaki VERİ sayılarla değil, registry-kayıt alanları + başlık/özet tavanıyla doldurulmuştur → kayıt TASLAK, iddia üretmez.

---

## KÜNYE
- **Başlık:** VA-187 registry + H01-tavanı: ClinicalTrials.gov düşük-GI/GL kilo-birincil RKÇ + insülin-clamp + H01/UPF-ayarı + FFQ-tavanı + SES/diyet konfounder iskeleti (tek arama ailesi)
- **Yazarlar / yıl / dergi:** Yok (birincil çalışma değil; registry + başlık/özet tavan kaydı). Tarama: 2026-11-04. Kaydeden: T350 VA-187 swarm (K6c kolu).
- **DOI / PMID:** Yok (tarama kaydı). Registry-no doğrulaması ClinicalTrials.gov API v2 tekil çekme ile yapıldı (2026-11-04). Sonuç-yayın PMID'leri yalnızca registry `referencesModule` alanında geçenler (başlık-düzeyi, tam metin okunmadı).
- **Tam metne erişildi mi:** hayır (yalnızca registry alanları + registry özeti + web başlık/özet → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır (uygulanamaz)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T350-VA-187-registry kolu

## SINIFLANDIRMA
- **D kodu:** D-taslak (registry-varlık + birincil-sonlanım sınıflaması; etki-büyüklüğü yok — GUIDELINE §3.1'e göre kodlanamaz)
- **E kodu:** E0 — maruziyet-doz karşılaştırması yok · **Gerekçe:** registry alanında GI/GL dozu standardize değil; insanda ölçülen aralık çıkarılmadı
- **İlgili katman(lar):** L-insan-klinik (bakılan katman; bulgu taşınmadı)
- **İlgili hipotez kartı/kartları:** H05 (rafine-karbonhidrat/GL) · H01 (UPF-bağımlılık-tavanı) · H36 (mTORC1/insülin-izin-verici)
- **Rakip model bağlantısı:** M-UPF (H01) — GI-etkisi H01/ED/protein/lif-ayarlanmadan bağımsız-sürücü sayılmaz

## TASARIM
- **Model sistemi:** İnsan registry kayıtları (ClinicalTrials.gov API v2) + başlık/özet tavanı. Tam metin okunmadı.
- **n:** 8 registry satırı (R1–R6 GI/GL-kilo ekseni + R7–R8 insülin-clamp ekseni). Toplam katılımcı registry-beyanı toplamı ≈ 626 (200+43+32+18+300+23+36+30; planlanan+tamamlanan karışık — güç hesabı DEĞİL, yalnızca kayıt-büyüklüğü).
- **Süre:** Registry `startDate / primaryCompletionDate` alanları tabloda; izlem-etkinliği yorumu yok.
- **Maruziyet / müdahale:** Düşük-GI/GL diyeti vs yüksek-GI/karşılaştırıcı diyet (R1–R6); pankreatik-clamp / HEC insülin-duyarlılığı (R7–R8). Doz standardize değil.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** Her satırda registry `armGroups` kısa adı; makro-bileşim farkı H01-tavanı sütununda işaretli.
- **Randomizasyon:** Tümü registry-beyanıyla randomize (detay okunmadı) · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __ (registry `maskingInfo` kısa kodu tabloda; TASLAK)
- **Birincil sonlanım (önceden belirlenmiş):** Registry `outcomesModule.primaryOutcomes.measure` verbatim alındı; kilo-birincil mi ayrıca işaretlendi (K9-sonlanım-kayması bu kayıtta tutulmadı — yalnızca kayıt-ifadesi).
- **Ölçüm yöntemi:** Registry-beyanı (tartı / BIA / DEXA / CGM / clamp-tracer); yöntem-validasyonu yapılmadı.
- **Kayıt (registry) no ve protokol uyumu:** (K9) Protokol-uyum beyanı YOK — yalnızca kayıt-ifadesi listelendi; sonuç-yayın uyumu kontrol edilmedi (K12f).

### Tasarım kontrol listesi
- Hayvan/hücre maddeleri uygulanamaz (insan registry).
- İnsan-registry ek kontrolleri: [x] birincil-sonlanım verbatim alındı · [x] kilo-birincil ayrımı işaretlendi · [x] H01/UPF-ayarı arandı (kayıt alanında) · [x] diyet-ölçüm yöntemi (sağlanan-yemek / danışmanlık+günlük / FFQ) not edildi · [x] SES-bildirimi arandı · [ ] tam-metin doğrulaması (YOK — TASLAK)

## VERİ  ⟵ *sayılar yok; registry-alanları + tavan-etiketleri var; yorum yok*

### Tablo R — Registry (doğrulanmış API-v2 tekil çekme; 2026-11-04; TASLAK + K12f)

| No | Kayıt (URL + tarih) | Müdahale (registry kısa) | Birincil sonlanım (kayıttaki ifade) | Durum + n + tarih | Kilo-birincil mi? | H01-TAVANI (her satırda) | FFQ-TAVANI (her satırda) |
|---|---|---|---|---|---|---|---|
| R1 | NCT00230919 — https://clinicaltrials.gov/study/NCT00230919 (API v2 doğrulandı 2026-11-04; last-update 2011-07-01) | Düşük-GL diyet (%25-30 prot / %35-40 yağ / %30-35 KH) vs düşük-yağ diyet (%15 prot / %25-30 yağ / %55-60 KH); 9 diyet-danışmanlığı; −500 kcal/gün önerisi | "one-year change in body weight" (1-yıllık kilo-değişimi) | COMPLETED; n=200 (BMI K 28-35 / E 28-40 + metabolik-sendrom-bileşeni); 2004-04→2006-11 | EVET — kilo-birincil | TAVAN-AŞILAMAZ: protein+yağ+kilo-kısıtlaması GI ile konfounde; UPF/ED/lif-ayarı kayıt alanında YOK → bağımsız-GI kanıtı DEĞİL | TAVAN: danışmanlık + bireysel-enerji-reçetesi; FFQ-yok-ama öz-bildirim-uyum; D3z-tavanını aşamaz; H01-tavanıyla birlikte okunur |
| R2 | NCT00324090 — https://clinicaltrials.gov/study/NCT00324090 (API v2 doğrulandı 2026-11-04; last-update 2009-01-21) | Yüksek-GI vs düşük-GI karbonhidratlı gıdalar (düşük-yağ <%30E, yüksek-KH %>55E zeminde; KH-alımının ~%75'i kontrol); ad-libitum serbest-kısım + 7-gün tartılı-diyet-kaydı | "Body weight" + "Fat mass and fat-free mass" + "Food intake" (üçlü-birincil) | COMPLETED; n=43 (hafif-kilolu kadın, BMI 25-30, 20-40y); 2002-03→2002-07 (10 hf) | EVET — kilo + yağ-kütlesi + alım birincil | TAVAN-AŞILAMAZ: düşük-yağ-yüksek-KH zemin + test-gıdası GI-farkı; UPF/ED/protein/lif-ayarı kayıt alanında YOK → bağımsız-GI kanıtı DEĞİL | TAVAN: 7-gün tartılı-kayıt (wk0/5/10) + günlük-tartı-günlüğü + idrar-lityum-uyum-işareti (wk4-5); FFQ'dan güçlü AMA öz-bildirim + kısa-süre (10 hf); D3z-tavanını aşamaz |
| R3 | NCT01737034 — https://clinicaltrials.gov/study/NCT01737034 (API v2 doğrulandı 2026-11-04; last-update 2012-11-30) | 4-kol GI-değişimi: düşük/düşük, düşük/yüksek, yüksek/düşük, yüksek/yüksek (3-hf yarı-açlık + 2-hf refeeding; normal-kilolu erkek) | "Changes in body composition and energy metabolism after 3 weeks of underfeeding and 2 following weeks of refeeding" (BODPOD/QMR/BIA + indirekt-kalorimetri) | COMPLETED; n=32 (erkek, BMI 20-24, 20-40y); 2011-01→2012-08 | KISMEN — vücut-kompozisyonu + enerji-metabolizması birincil (kilo-paylaşımı/catch-up-fat bağlamı) | TAVAN-AŞILAMAZ: GI-dışı makro/enerji-dengesi refeeding ile iç-içe; UPF/ED-ayarı kayıt alanında YOK → bağımsız-GI kanıtı DEĞİL | TAVAN: kontrollü-deneysel-besleme (kısa-süreli); FFQ-yok; AMA n=32 + normal-kilolu + 5-hf pencere → popülasyon-kapanışı YOK; D3z-tavanı aşılamaz |
| R4 | NCT00422630 — https://clinicaltrials.gov/study/NCT00422630 (API v2 doğrulandı 2026-11-04; last-update 2011-10-13) | DASH vs düşük-GI (%40 KH / %30 prot / %30 yağ; rafine-tahıl/patates/tatlı kısıtlı) vs ortalama-Amerikan-diyeti; ~13 hf tüm-yemek-sağlanan + 8-hf %50-kalori-kısıtlı poliklinik-fazı | "Change in insulin sensitivity over time" (Baseline, inpatient 1-19 gün, final 2 hf) — kilo SEkonder: "Change in body weight" | COMPLETED; n=18 (tahmini kayıt; BMI ≥27, 18-45y, insülin-dirençli); 2007-10→2010-02 | HAYIR — insülin-duyarlılığı-birincil; kilo ikincil (bu dosyada clamp-köprüsü olarak tutulur) | TAVAN-AŞILAMAZ: DASH-vs-düşük-GI makro/lif/potasyum/sodyum farkları GI-özgüllüğünü bozar; UPF-ayarı kayıt alanında YOK → bağımsız-GI kanıtı DEĞİL | TAVAN: inpatient + tüm-yemek-sağlanan (FFQ-tavanını kısmen kaldırır) AMA n≈18 + kısa-süre + seçili-IR-popülasyon; serbest-yaşam FFQ'suna genellenemez |
| R5 | NCT07726615 — https://clinicaltrials.gov/study/NCT07726615 (API v2 doğrulandı 2026-11-04; first-post 2026-07-24) | Ana-gıda (staple) yarıya-indirme + app-egzersiz vs erken-TRE (07:00-15:00) + app-egzersiz vs app-egzersiz-tek başına; 12-hf müdahale + 12-hf izlem | Çift-birincil: "Change in body weight from baseline to week 12" + "Change in CGM-derived glucose exposure and time in range" | NOT_YET_RECRUITING; n=300 planlanan (BMI ≥28, 18-50y, bozulmuş-glukoz/diyabet; 5-merkez Çin); 2026-07→2027-04 (tahmini) | EVET — kilo-birincil (CGM-eş-birincil ile) | TAVAN-AŞILAMAZ: staple-azaltma rafine-tahıl-vekilidir AMA TRE/egzersiz/app-davranış ile paket; UPF/ED-ayarı kayıt alanında YOK → bağımsız-GI kanıtı DEĞİL (VA-187 rafine-tahıl-vekil tavanı) | TAVAN: sonuç YOK (henüz-alım-yok); diyet-anketi + aktivite/uyku/iştah-anketi planlı → başlarsa FFQ/öz-bildirim-tavanı geçerli; D3z-tavanını aşamaz |
| R6 | NCT02926118 (GLOW) — https://clinicaltrials.gov/study/NCT02926118 (API v2 doğrulandı 2026-11-04; last-update 2017-10-19) | Düşük-GL vs yüksek-GL öğünler (kahvaltı/öğle/akşam × 3 gün; crossover) | "Post prandial glucose concentration" (3-öğün iAUC 0-120 dk, kombine-miks-model) | COMPLETED; n=23 (BMI 25-35, 50-70y, sağlıklı); 2017-04-27→2017-10-18 | HAYIR — glukoz-birincil (kilo-birincil DEĞİL; GL-maruziyet/CGM-yöntem köprüsü) | TAVAN-AŞILAMAZ: 3-günlük GL-maruziyeti kilo-sonlanımı taşımaz; UPF/ED-ayarı YOK → bağımsız-GI kanıtı DEĞİL | TAVAN: 3-günlük sağlanan-öğün + CGM + venöz-kan; FFQ-yok AMA süre 3-gün → kilo-tavanı SIFIR; yalnızca maruziyet-belirteci |
| R7 | NCT06558422 — https://clinicaltrials.gov/study/NCT06558422 (API v2 doğrulandı 2026-11-04; last-update 2026-02-06) | Pankreatik-clamp çapraz-geçiş: hiperinsülinemiyi-koruma (MH) vs %50-insülin-indirgeme (RE); glukoz ~140 mg/dL-kenetli + stabil-izotop (D2-glukoz/13C-asetat) | DNL (mutlak+%inkorporasyon) + EGP/HGP (Steele) + kenet-sırası glukoz/insülin (6.5-saat) | NOT_YET_RECRUITING; n=36 planlanan (BMI 27-50 + IR + MASLD F0-F2); 2027-01→2029-02 (tahmini) | HAYIR — DNL/HGP-birincil (insülin-nedensellik-köprüsü; kilo-birincil DEĞİL) | TAVAN-AŞILAMAZ: clamp insülin→DNL/HGP mekanizmasını test eder; GI/UPF-maruziyeti YOK → H05-bağımsız-sürücü kanıtı DEĞİL (izin-verici-mekanizma tavanı) | TAVAN: clamp-tracer objektif (FFQ-tavanı bu satırda UYGULANAMAZ — diyet-öz-bildirimi yok); AMA akut 6.5-saat → kronik-kilo-tavanı SIFIR |
| R8 | NCT07137585 — https://clinicaltrials.gov/study/NCT07137585 (API v2 doğrulandı 2026-11-04; last-update 2026-09-29) | RO7204239 (GYM329) Q4W SC × 24 hf vs plasebo (T2D + fazla-kilolu/obez) | "Change From Baseline in M-value in a Hyperinsulinemic Euglycemic Glucose Clamp (HEC) at Week 24" — kilo SEkonder: "Change From Baseline in Body Weight at Weeks 12 and 24" | ACTIVE_NOT_RECRUITING; n=30 tahmini (BMI 27-45, T2D); 2025-09-30→2027-02-28 (tahmini) | HAYIR — M-değeri-birincil; kilo ikincil (ilaç-clamp köprüsü) | TAVAN-AŞILAMAZ: ilaç-etkisi GI/UPF-etkisi DEĞİL; kilo ikincil + küçük-n → GI-bağımsız-kanıt DEĞİL | TAVAN: HEC-M objektif (FFQ-tavanı bu satırda UYGULANAMAZ); kilo-ikincil kısa-süreli + ilaç-karfışımlı → D3z-diyet-tavanı bu satıra taşınmaz |

- **Dağılım ölçüsü:** Yok (etkililik sayısı alınmadı; K12f tavanı gereği Fig-sayısı taşınmadı) ← *(SEM ise SD'ye çevir kuralı bu kayda uygulanmadı — sayı yok)*
- **Baz değer (K8):** Yok — mutlak + baz karşılanmadı (K8); sayı-yorumu yapılamaz
- **Doz–yanıt (K4):** Yok — GI/GL dozu registry'de standardize değil; monotoniklik değerlendirilemedi
- **Zaman seyri:** Yok (registry-tarihleri izlem-etkinliği değildir)
- **Etki büyüklüğü (standardize):** Yok (TASLAK)
- **Dropout / kayıp veri:** Yok (registry-alanı bu taramada çekilmedi → TASLAK + K12f)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Yok (Fig-sayısı K12f tavanı gereği alınmadı)

### Tablo C — Konfounder iskeleti (başlık/registry-düzeyi; TASLAK; Fig-sayısı YOK)

| Konfounder | VA-187'deki mekanizma (iskelet) | Kilo-sinyalini açıklama yönü | Dayanak (doğrulama durumu) |
|---|---|---|---|
| H01/UPF-ED-protein-lif | Düşük-GI/GL kolları aynı-anda daha-yüksek-protein/yağ, daha-düşük-ED, daha-fazla-lif/tam-gıda içerir (R1/R2/R4 açık-makro-farkı); UPF-ayarı hiçbir registry-kolunda kayıtlı değil | GI-lehine kilo-sinyalini açıklar (diyet-kompozisyonu-etkisi, GI-özgüllüğü değil) | R1/R2/R4 `detailedDescription` makro-farkı (API v2 2026-11-04 doğrulandı) — başlık/registry-düzeyi; tam-metin okunmadı — TASLAK |
| FFQ / öz-bildirim (D3z-tavanı) | R1 danışmanlık+reçete, R2 tartılı-kayıt+günlük, R5 anket-planı → serbest-yaşam uyumu öz-bildirime dayanır; R4/R6 sağlanan-yemek kısa-süreli | Uyum-abartısı GI-etkisini şişirir veya seyreltir; yön-önceden-bilinemez → sayı-yorumu YOK | R1/R2/R4/R5/R6 registry `descriptionModule` (API v2 2026-11-04) — TASLAK |
| SES / diyet-erişimi | Danışmanlık-sıklığı (R1: 9-seans), sağlanan-yemek (R4/R6), app-egzersiz (R5) SES-seçilimi yaratır; hiçbir kayıtta SES-tabakası kayıtlı değil | Yüksek-SES/uyumlu-alt-grup kilo-kaybını açıklar (seçim-yanlılığı) | Registry `eligibilityModule` + `armsInterventionsModule` taraması (2026-11-04); SES-alanı bulunamadı — TASLAK + K12f |
| İnsülin-clamp-köprüsü | R4 (kilo-çalışması-içi clamp) + R7 (pankreatik-clamp DNL/HGP) + R8 (HEC M-değeri) insülin→DNL/HGP mekanizmasını test eder; GI-maruziyeti ile kilo-arası köprü DEĞİL | İnsülin-izin-verici-mekanizmayı açıklar; GI-bağımsız-sürücü kanıtı üretmez | R4/R7/R8 `outcomesModule` (API v2 2026-11-04 doğrulandı) — TASLAK |
| Süre/popülasyon-tavanı | R2 10-hf kadın, R3 5-hf normal-kilolu-erkek, R4 n≈18 IR-seçili, R6 3-gün, R5/R7/R8 henüz-tamamlanmadı | Kısa-süre + seçili-popülasyon → popülasyon-kapanışı YOK | Registry `enrollmentInfo` + `designModule` (2026-11-04) — TASLAK |

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-04 taramasında düşük-GI/GL ekseninde kilo-birincil registry kaydı VAR (R1, R2, R5; R3 kısmen-vücut-kompozisyonu). İnsülin-clamp köprüsü registry-düzeyinde mevcut (R4 içi-clamp + R7 pankreatik-clamp + R8 HEC). Hiçbir satırda UPF/ED/protein/lif-ayarlı bağımsız-GI analizi kayıtlı değil.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu tablo GI-etkisi BÜYÜKLÜĞÜ göstermez (sayı alınmadı). R5/R7/R8 henüz-sonuçsuzdur; "bekleyen-kayıt = gelecek-pozitif" okunamaz. R6 (3-gün CGM) kilo-kanıtı değildir.
- **Nedensellik etikesi (K6):** N/A — uygulanamaz (maruziyet-sonuç çifti test edilmedi; registry-varlık + birincil-sonlanım sınıflaması nedensellik kurmaz; konfounder iskeleti yalnızca alternatif-açıklama listeler).
- **Ters nedensellik kontrolü (K7):** Açık — değerlendirilemedi (etkililik verisi yok; kohort-tasarımı bu kayıtta yok; clamp-satırları akut-mekanizma, ters-yönü dışlamaz).
- **İnsana çeviri mesafesi:** Uzak — kısa-süreli/seçili-popülasyon + sağlanan-yemek/danışmanlık + sonuçsuz-büyük-kayıt (R5) → serbest-yaşam popülasyon-kapanışı için önce tamamlanmış-kayıt + ayarlı-analiz gerekir.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Bu kayıt bir tarama kaydıdır; yazar-iddiası yok. Registry-sponsor özet cümleleri veri olarak alınmadı (K1 — registry-özet cümlesi veri değildir).
- **Veriyle uyumlu mu:** değerlendirilemedi (TASLAK) · **Fark nerede:** tam-metin okunmadan uyum-değerlendirmesi yapılmaz.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) ClinicalTrials.gov API `query.term` gevşek-eşleşme yapar; bu dosya tekil-NCT çekmelerine dayanır, tam-Boolean havuz-eşdeğeri birebir koşturulmadı — eksik-kapsama riski (TASLAK+K12f). (2) Yalnızca ClinicalTrials.gov bakıldı; ICTRP/EU-CTIS/EudraCT taranmadı. (3) Başlık/özet-tavanı: tam-metinler okunmadı; makro-kompozisyon, UPF-ayarı, SES-t analytical-detayı çıkarılmadı. (4) KOL-kapsamı tek-aileyle sınırlı (registry+H01-tavanı); prospektif-kohort/RKÇ-meta bu dosyada YOK (diğer kollara taşma yok).
- **İstatistik sorunları:** Güç/örneklem hesabı yok (varlık-taraması). Registry-n toplamı (≈626) güç-toplamı değildir; planlanan+tamamlanan karışık. Çoklu-kayıt, alt-grup, test-uygunluğu değerlendirilmedi.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Sponsor bilgisi tablo-dışı bırakıldı (Unilever-R3-endoüstri, Danone/Masterfoods-R2-gıda, Roche-R8-ilaç sponsorluğu kayıt-beyanında mevcut; çıkarım yapılmadı — TASLAK).
- **Tekrarlanabilirlik (K10):** Sorgu NCT-listesi + erişim-tarihi (2026-11-04) yukarıda; aynı `/api/v2/studies/{NCT}` çağrılarıyla tekrarlanabilir. API indekslemesi zamanla değişir; `totalCount`/durum anlıktır. Bağımsız tekrar yok; etki-büyüklüğü tekrarı bu kaydın konusu değil.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** Yeni iddia üretilmedi (TASLAK kuralı). Zincir T271/Ç-61'e varırsa iddia-no 1091'e bağlanır — yeniden-okuma ve yeniden-çıkarım yazılmadı.
- **Bu çalışmanın zayıflattığı iddia(lar):** Yeni iddia üretilmedi (TASLAK kuralı).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Yok (görev tek-arama-ailesiyle sınırlı; yeni Fig-sayısı taşıyan kaynaklar K12f tavanı gereği çıkarıldı). Registry-`referencesModule` PMID'leri (19502017, 22889406, 21775528, 18175742) yalnızca kayıt-içi-atıf olarak listelenir, okuma-önerisi değildir.
- **Açtığı veri açığı:** (1) ICTRP/EU-CTIS'te düşük-GI kilo-birincil ek-kayıt var mı? (2) Tamamlanmış R1/R2/R4 kayıtlarında UPF/ED/protein/lif-ayarlı yeniden-analiz mevcut mu? (3) R5 tamamlanınca staple-azaltma kilo + SES-tabakalı sonuç verecek mi? (4) R7/R8 clamp-sonuçları H05-izin-verici-mekanizmayı GI-bağımsız test edecek mi?
- **Doğrulama URL'leri (erişim 2026-11-04):** https://clinicaltrials.gov/api/v2/studies/NCT00230919 · https://clinicaltrials.gov/api/v2/studies/NCT00324090 · https://clinicaltrials.gov/api/v2/studies/NCT01737034 · https://clinicaltrials.gov/api/v2/studies/NCT00422630 · https://clinicaltrials.gov/api/v2/studies/NCT07726615 · https://clinicaltrials.gov/api/v2/studies/NCT02926118 · https://clinicaltrials.gov/api/v2/studies/NCT06558422 · https://clinicaltrials.gov/api/v2/studies/NCT07137585
