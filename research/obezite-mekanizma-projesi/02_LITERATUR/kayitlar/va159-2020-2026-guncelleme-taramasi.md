# TARAMA KAYDI — VA-159 pitolisant/H3 kilo-ekseni 2020–2026 güncelleme taraması (T242-dışı eksen)

> VA-159 / T242 tamamlayıcı: T242'nin 2026-10-30 TITLE_ABS ağırlıklı taramasını tekrarlamaz — YENİ eksen: (i) genis H3 + kilo TITLE_ABS kesişimi, (ii) pitolisant-odaklı daraltma, (iii) FDA/EMA etiketi + PASS + 2024–2026 derlemeleri, (iv) Plazzi-2025-sonrası gerçek-dünya + meta-analiz + H3×GLP-1 sinyali. T242 omurgası yeniden okunmadı, yalnızca bağlandı.

---

## KÜNYE
- **Başlık:** VA-159 pitolisant/H3 kilo-ekseni 2020–2026 güncelleme taraması (T242-dışı eksen)
- **Tarama tarihi / kaydeden:** 2026-11-04 / VA-159 güncelleme
- **Tam metne erişildi mi:** kısmen — Europe PMC REST (core metadata) + FDA/EMA etiket PDF'leri + açık özetler; Plazzi 2025, Yang 2025, Zhao 2026 tam Fig/Tab'larına erişilemedi (subscription / hasSuppl N)
- **Supplement okundu mu:** hayır (Jiang 2024 PMC10765455 eki bu kayıtta satır-satır okunmadı — Fig/Tab düzeyi sayı çıkarılmadı)
- **Kayıt dili:** Türkçe

## SINIFLANDIRMA
- **D kodu:** D4 (tarama/güncelleme kaydı; birincil kilo-sonlanımlı veri üretmez; K12f tavanı)
- **E kodu:** E3 · **Gerekçe:** maruziyet = literatür-arama + etiket/farmakovijilans sinyali; insanda ölçülen bireysel pitolisant-doz ↔ kg eşleşmesi bu kayıtta yok; yön doğrulanmamış tavanında kalır
- **İlgili katman(lar):** L-kilo sonlanımı (insan advers-olay + gerçek-dünya kohortu + PET mekanizması)
- **İlgili hipotez kartı/kartları:** VA-159 H3-kilo ekseni (kart sonucu tekrar okunmadı)
- **Rakip model bağlantısı:** yok (tarama kaydı)

## TASARIM
- **Sorgu dizeleri (verbatim):**
  - `S1-genis: TITLE_ABS:(pitolisant OR enerisant OR bavisant OR "H3" OR "histamine H3") AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity OR "fat mass") AND (PUB_YEAR:[2020 TO 2026])`
  - `S2-dar: TITLE_ABS:pitolisant AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity OR "fat mass") AND PUB_YEAR:[2020 TO 2026]`
  - `S3-dogrulama: EXT_ID:<pmid>` (her aday için tekil; `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:<pmid>&format=json`)
  - `S4-web: pitolisant weight adverse event FDA label EMA PASS final report 2024 2025 2026 / pitolisant weight gain loss BMI human trial Plazzi 2025 PASS real-world / enerisant bavisant weight obesity trial human 2020 2026 / histamine H3 GLP-1 combination obesity weight 2024 2025 2026`
- **Tarihler:** Europe PMC REST 2026-11-04; web taraması 2026-11-04; pencere 2020–2026
- **Filtreler:** Europe PMC `resultType=core`, `pageSize=100` (S1) / `25` (S2); yıl filtresi sorgu-içi `PUB_YEAR:[2020 TO 2026]`; dil filtresi yok; T242 omurga makaleleri dahil-ama-yeniden-okunmadı
- **Dönen / dahil sayıları:**
  - S1-genis: **dönen hitCount=344**, sayfa-getirilen=100 (ilk sayfa); "H3" kısaltması gürültüsü yüksek (B7-H3, H3K18, CDR-H3 vb. dahil) — tarama değeri düşük, aday seçimi S2 + manuel eleme ile yapıldı
  - S2-dar (pitolisant): **dönen hitCount=13**, getirilen=13; insan kilo-sonlanımlı RCT/meta-analiz = 0
  - S3-dogrulama: 4/4 PMID Europe PMC'de tekil eşleşti (aşağıda); geri çekme (retraction) işareti = 0
  - S4-web: FDA etiketi (06/2024) + EMA SmPC + HAS/CT-20766 PASS özeti + Jiang 2024 + Plazzi 2025 özeti + enerisant/bavisant + H3×GLP-1 derlemeleri tarandı
  - **Dahil (Fig/Tab düzeyinde insan kg-verisi): 0** — bulunamadı kaydı (bu da bulgudur, K1/K12f)

## VERİ ⟵ *yalnızca Fig/Tab/supplement sayıları; abstract sayıları tabloya girmez (K1)*

| Aday | Fig/Tab kg-verisi | Baz + mutlak (K8) | Kaynak | Erişim |
|---|---|---|---|---|
| Plazzi 2025 PASS interim (PMID 39978240) | **yok — çıkarılamadı** | — (abstract baz obezite BMI≥30 %31,9 tabloya girmez) | Fig/Tab erişilemedi (inEPMC N, hasSuppl N, subscription) | Europe PMC core 2026-11-04 doğrulandı |
| Jiang 2024 farmakovijilans (PMID 38174838) | **yok — bu kayıtta çıkarılmadı** (PMC10765455 eki okunmadı) | — | Supplement okunmadı | Europe PMC core 2026-11-04 doğrulandı, OA |
| Yang 2025 H3-PET BMI (PMID 40938339) | **yok — çıkarılamadı** (tam metin subscription) | — | Fig/Tab erişilemedi | Europe PMC core 2026-11-04 doğrulandı |
| Zhao 2026 PVT-H3R (PMID 41671083) | **insan kg-verisi yok** (fare + UK Biobank mekanizması) | — | — | Europe PMC core 2026-11-04 doğrulandı |
| Enerisant faz-2 / Bavisant | **kilo-sonlanım yok** | — | Enerisant n=46+53 ESS/MWT; bavisant 2022'de durduruldu | Web özeti |
| H3×GLP-1 kombinasyonu | **insan kombinasyon sinyali yok** | — | Yalnızca indirekt mekanizma derlemesi + fare kombinasyonu (lorcaserin+betahistine kilo-null) | Web özeti |
| FDA/EMA etiketi | **RKÇ kg-verisi değil; etiket frekansı** (aşağıda not) | — | FDA 06/2024 + EMA SmPC | PDF okundu |

- **Dağılım ölçüsü:** yok (Fig/Tab verisi yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Fig/Tab düzeyinde baz+mutlak verilemedi — K8 karşılanamadı, bu nedenle D4/E3 tavanı korunur
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** yok
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** Plazzi PASS'ta 131/370 (%35,4) bıraktı bilgisi abstract düzeyindedir — K1 gereği tabloya girmez, yalnızca iz notu
- **Raporlanan ama tabloda olmayan / yalnızca abstractta kalan sayılar (K1 gereği tablo-dışı iz):** Plazzi n=370 (364 ≥1 doz), obezite %31,9; Jiang FAERS 526 rapor/1695 olay, kilo-altgrubu n=152 ort 81,3±22,8 kg; FDA Table 1'de kilo-terimi yok, iştah-azalması %3 (152'de) vs %0 (114'te); EMA SmPC kilo-artışı %0,9 / kilo-azalması %0,09; Harmony III kilo-artışı %7,8 (T242 omurgası, yeni değil)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** S1+S2 izi şunu gösteriyor — 2020–2026 penceresinde pitolisant/H3 × kilo kesişiminde **Fig/Tab düzeyinde yeni insan kilo-sonlanımlı RKÇ/meta-analiz bulunamadı**. En yakın insan verileri: (i) Plazzi-2025 PASS gerçek-dünya kohortu kilo-değişimini Fig/Tab sonlanımı olarak raporlamıyor (baz obezite yalnızca kovaryat), (ii) Jiang-2024 FAERS kovaryat-kilo dağılımı veriyor ama doz-kilo nedenselliği kurmuyor, (iii) Yang-2025 PET'te BMI ile H3R-VT korelasyonu yok (n=24, tam-Fig erişilemedi). H3×GLP-1 insan kombinasyon sinyali yok; mevcut tek kombinasyon verisi farede kilo-null yönünde.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** FAERS kilo-artışı/azalışı sayımları nedensellik göstermez; PASS'taki %31,9 obezite prevalansı pitolisant-etkisi değildir (baz); etiketlerdeki %0,9 / postmarketing "weight increased" ifadesi insidans değildir; Zhao-2026 fare PVT-H3R mekanizması insan kg-etkisi değildir.
- **Nedensellik etiketi (K6):** DOĞRULANMADI (tarama) · **Gerekçe:** Fig/Tab düzeyinde maruziyet-sonuç eşleşmesi yok; K1 karşılanamadı
- **Ters nedensellik kontrolü (K7):** uygulanamaz — veri yok; narkolepsi-kohortunda kilo; uyku-bölünmesi, komedikasyon (oksibat/stimülan/antidepresan), iştah ve baz-BMI ile karışır; PASS politerapisi (%69 kombine) ayrıştırmaz
- **İnsana çeviri mesafesi:** insan verisi var ama kilo-sonlanımı Fig/Tab düzeyinde erişilemedi; fare mekanizması (Zhao) çeviri kurmaz; PET-null (Yang) n=24 ve 2K/22E dengesizliğiyle zayıf

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- Plazzi-2025: pitolisant genel olarak güvenli/iyi-tolere, EDS/katapleksi/Yaşam-kalitesinde iyileşme; kilo-iddiası yok.
- Jiang-2024: sinyaller genelde hafif/kısa-süreli; yaş/dozda fark yok, cinsiyet/kiloda hafif varyasyon; kardiyak/solunumsal izlem vurgusu; kilo-nedensellik iddiası yok.
- Zhao-2026: PVT-H3R uyku-kaybı → yağ-aşırı-tüketimi dönüştürücüsü; terapötik hedef önerisi (fare).
- Yang-2025: H3R-VT yaşla azalır, BMI ile korele değil (n=24).
- FDA-2024/EMA: kilo-artışı postmarketing/seyrek ADR; şiddetli obezitede dikkat + anlamlı kilo-değişiminde yeniden-değerlendirme.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** S1 "H3" terimi B7-H3/H3K18/CDR-H3 gürültüsü taşır (hitCount 344 şişik); S2 13'e indirger ama kilo-RKÇ vermez; FAERS gönüllü-bildirim (seçim/tekrar-bildirim — Jiang'ta 2022-Ç2 yığılması), kontrolsüz; PASS açık-etiketli, %35 bırakma, %69 politerapi.
- **İstatistik sorunları:** Fig/Tab yokluğunda CI/p verilemez; abstract yüzdeleri K1/K12f gereği tablo-dışıdır.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Plazzi PASS Bioprojet-destekli (yazarlarda Bioprojet affiliations: Causse/Collin/Lecomte); Jiang NSFC/Zhejiang destekleri.
- **Tekrarlanabilirlik (K10):** sorgu dizeleri + EXT_ID URL'leri yukarıda verbatim; yeniden-koşulabilir. Geri çekme taraması: 4 PMID'de Europe PMC `publicationStatus:ppublish`, retraction kaydı yok (Yang'da yalnızca preprint-eşleşme notu `PPR853395`, geri çekme değil).

## BAĞLANTILAR
- **T242 omurgası (yeniden okunmadı, yalnızca bağ):** Takahashi / Malmlöf / Yoshimoto / Chiba / Clapp / Kotańska / Dauvilliers (Harmony III dahil) / Plazzi / Tokita / Díaz / Zhao-2026 — bu taramada yeni okuma yapılmadı; yukarıdaki "yeni değil" notları T242'ye aittir.
- **950 / Ç-33'e bağ:** yeni Fig/Tab kilo-verisi gelmediğinden 950/Ç-33 yönü değişmez; D4/E3 "yön, doğrulanmamış" tavanında kalır (K12f).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (yeni RKÇ yok); Jiang PMC10765455 supplementi Fig-düzeyi merak edilirse gelecekte tek-kayıt olarak okunabilir.
- **Açtığı veri açığı:** (1) Plazzi PASS finalinde (5-yıllık) kilo-değişimi Fig/Tab sonlanımı raporlanacak mı? (2) 2024–2026 pitolisant derlemelerinde kilo-meta-analizi yok; (3) H3×GLP-1 insan kombinasyonu boş küme; (4) Jiang-ekindeki kilo-altgrup Fig'leri bu kayıtta açılmadı.

---
- **Birim:** tarama kaydı (insan kg-sonlanımı yok) · **Evren:** Europe PMC 2020–2026 + FDA/EMA etiketi + PASS/farmakovijilans izi · **Dönüm:** yeni RKÇ yok (S1 344 / S2 13 / Fig-düzeyi dahil 0)
- **Arama damgası:** S1+S2+S3+S4 yukarıda verbatim, 2026-11-04; PMID doğrulamaları: 39978240 ✓ / 38174838 ✓ / 41671083 ✓ / 40938339 ✓ (Europe PMC EXT_ID, geri çekme yok)
