# ÇALIŞMA KAYDI — Pan 2018, WIC 2–4y şiddetli obezite 2000–2014 (artış + cılız düşüş + ulusal null)

> Karşı-kanıt kaydı (va192-k5b). 2009 paket revizyonuna atfedilen düşüşün (a) revizyondan ÖNCE başlayan/çoğu tamamlanmış bir eğriye oturması, (b) artış fazının düşüş fazından büyük olması, (c) ulusal NHANES serisinde karşılığının olmaması yönleriyle pakete atfı zayıflatır.

---

## KÜNYE

- **Başlık:** Trends in Severe Obesity Among Children Aged 2 to 4 Years Enrolled in Special Supplemental Nutrition Program for Women, Infants, and Children From 2000 to 2014
- **Yazarlar / yıl / dergi:** Pan L, Park S, Slayton R, Goodman AB, Blanck HM / 2018 / JAMA Pediatr 172(3):232–238
- **DOI / PMID:** 10.1001/jamapediatrics.2017.4301 / PMID 29309485 (PMCID PMC5885862; DOI ilk arama isabetindeki Europe PMC kaydından)
- **Tam metne erişildi mi:** evet (PMC açık erişim tam metin)
- **Supplement okundu mu:** hayır (Europe PMC kaydında ek dosya yok — hasSuppl N; tüm sayılar ana metin Tablo 1/2 ve Figürden)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va192-k5b (karşı-kanıt alt-ajanı)

## SINIFLANDIRMA

- **D kodu:** D9 (WIC-PC idari sensüsü, zaman serisi; nedensel ayrıştırma yok)
- **E kodu:** E1 · **Gerekçe:** repo önceli ile tutarlı — eğitimli personel ölçümü, standart protokol (ağırlık 1/4 libre, boy 1/8 inç; ~%75 ölçüm rapor ayından önceki 6 ay içinde); NOT: çocuk-başına paket-dozu nicelenmedi
- **İlgili katman(lar):** L1 (fenotipik gözetim; mekanik düğüm yok)
- **İlgili hipotez kartı/kartları:** H— (sentez ekibince; WIC-2009 paket açıklama kartına ALEHTE veri)
- **Rakip model bağlantısı:** politika-açıklama hesabına karşıt veri; mekanik M-kodu yok

## TASARIM

- **Model sistemi:** WIC-PC sensüsü; 2–4 yaş; 50 eyalet + DC + 5 teritori (Hawaii 2002/2004 robust-regresyonla dışlandı, n=24.472)
- **n:** toplam 22.553.518 (2000: 2.352.648 … 2010: 3.307.442 … 2014: 3.016.487)
- **Süre:** 2000–2014 iki-yıllık dalgalar; Joinpoint düğümleri 2004 ve 2010 (üç dönem: 2000→2004, 2004→2010, 2010→2014)
- **Maruziyet / müdahale:** takvim dönemi; şiddetli obezite = CDC BMI-yaş ≥ %95'in %120'si (sınıf-II: ≥ %140)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok; yaş/cinsiyet/ırk-etnisite ayarlı log-binomial (APR) → APD = başlangıç × (APR − 1)
- **Randomizasyon:** yok · **Körleme:** yok
- **Birincil sonlanım (önceden belirlenmiş):** şiddetli obezite prevalans trendi + Joinpoint düğüm araması
- **Ölçüm yöntemi:** ölçülmüş ağırlık/boy → CDC 2000 BMI-yaş
- **Kayıt (registry) no ve protokol uyumu:** yok (idari sensüs; K9 yok)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | 2000 | 2004 | 2010 | 2014 | Dönem APD (%95 GA) | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Şiddetli obezite, ham prevalans (genel) | %1.80 | %2.11 | %2.12 | %1.96 | 2000→04: **+0.26** (0.23–0.28); 2004→10: **−0.05** (−0.07–−0.03); 2010→14: **−0.14** (−0.17–−0.12); üçü de p<.05 | Tablo 2 + Figür |
| Sınıf-II şiddetli obezite (≥%140) | %0.27 | %0.33 | %0.32 | %0.30 | aynı yön, daha küçük | Metin (Results) |
| Kızlar 2004→2010 | — | — | — | — | APD +0.01 (−0.02–0.04), **anlamsız (plato)** | Tablo 2 |
| 4 yaş 2004→2010 | — | — | — | — | APD +0.03 (−0.03–0.08), **anlamsız (plato)** | Tablo 2 |
| Beyaz 2004→2010 | — | — | — | — | APD −0.01 (−0.05–0.02), anlamsız | Tablo 2 |
| Hispanik 2004→2010 | — | — | — | — | APD −0.04 (−0.08–0.00), anlamsız | Tablo 2 |
| 2000→2004 en büyük göreli artışlar | — | — | — | 4 yaş APR 1.21; beyaz APR 1.22; AI/AN APR 1.19 | — | Tablo 2 |
| NHANES karşı-serisi (aynı tanım, 2–5y, tüm gelirler) | — | — | — | 1999–2014 **anlamlı değişim yok** (%2.2 1999–2006; %1.7 2011–14) | ad | Discussion (Skelton; Claire Wang atıfları) |

- **Dağılım ölçüsü:** % + APR/APD %95 GA
- **Baz değer (baseline) ve mutlak ölçek (K8):** 2000 %1.80; toplam artış (+0.31 ham, 2000→2004) > toplam düşüş (−0.16 ham, 2004→2014); 2014 düzeyi (%1.96) 2000'in ÜSTÜNDE
- **Doz–yanıt (K4):** yok (dönem trendi)
- **Zaman seyri:** düğümler 2004 ve 2010 — 2009 paket revizyonu NE bir düğüm NE bir kırılma yaratmıyor; 2010–2014 düşüşü 2004'te başlayan eğrinin devamı
- **Etki büyüklüğü (standardize):** 2010–2014 APD −0.14 puan ≈ %6.6 göreli düşüş — küçük
- **Dropout / kayıp veri:** Hawaii 2002/2004 (n=24.472) + ölçüm-tarihi/eksik/biyolojik-anlamsız ~195.588 dışlandı; duyarlılık analizi (dar WHO / geniş z-kesimleri) 2000→04 artış ve 2010→14 düşüş hızını değiştirmedi, AMA dar WHO kesiminde 2004→2010 değişimi anlamsızlaştı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Figür panelleri (A yaş, B cinsiyet, C ırk-etnisite) — 2004→2010 plato/2010→2014 hafif düşüş görsel olarak doğrulanır

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** (1) 2000→2004 artışı (+0.26), sonraki 10 yıllık toplam düşüşten (−0.19) BÜYÜK — "iyileşme" hâlâ 2000 bazının üstünde. (2) 2004→2010 düşüşü −0.05 puanla ihmal edilebilir; kızlar, 4-yaş, beyaz, Hispanik alt gruplarında 2004→2010 PLATO (anlamsız). (3) Aynı-tanımlı NHANES ulusal serisi 1999–2014'te null → WIC düşüşü ulusal-seküler değil, WIC-özgü KOMPOZİSYON/seçim işareti taşır. (4) Joinpoint düğümleri (2004, 2010) 2009 paket revizyonuyla hizalanmıyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** paketin etkisizliğini kanıtlamaz (ekolojik veri nedensellik kuramaz); düşüşün bir kısmı gerçek politika etkisi olabilir — ama zamanlama ve büyüklük pakete atfı DESTEKLEMEZ.
- **Nedensellik etiketi (K6):** KORELE (trend) · **Gerekçe:** kontrolsüz seri; yazarların kendi sonucu: "More evaluative research could determine whether the reversal may be attributable to … initiatives"
- **Ters nedensellik (K7):** uygulanabilir değil; kompozisyon kayması (Hispanik payı %38.7→%46.1, 2000→2014 Tablo 1) baş karıştırıcı
- **İnsana çeviri mesafesi:** doğrudan insan; evren kısıtı (WIC, non-tribal AI/AN temsil sorunu yazarlarca not edilmiş)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** "recent progress in reducing the prevalence of severe obesity"; düşüşe katkı olarak 2007 ara-kural/2009 paket revizyonu + CDC/IOM girişimleri sıralanıyor ("The explanation … is likely complex" kaydıyla).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yazarlar paketi "katkıda bulunanlardan biri" sayar ama (i) düğüm-paket uyumsuzluğunu, (ii) ulusal NHANES null'unu paket lehine yorumlamaz — atıf ihtiyatlı ama yönlü; bu kayıt atfın DAYANAĞININ zayıf olduğunu işaretler

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** WIC-dışı genellenemez; WIC-uygun çocukların yalnızca ~%50'si kayıtlı (tüm düşük gelirliler temsil edilmez); tribal programlar hariç; BMI adipozitenin kusurlu vekili (ırk-etnik yağ-dağılım farkları hesaba katılmadı — yazar itirafı).
- **İstatistik sorunları:** n ~22.6M → −0.05 puanlık farklar "anlamlı"; pratik anlamlılık mutlak puanla okunmalı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** intramural CDC + USDA; çıkar çatışması yok beyanı.
- **Tekrarlanabilirlik (K10):** Zhao 2024 aynı evrende 2016–2020 REBOUND buldu (bu serinin devamı niteliğinde dış doğrulama — düşüşün kalıcı olmadığı yönünde); PedNSS 1998–2010 serisiyle yön-tutarlı.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** (sentez ekibi satır eşleştirecek)
- **Bu çalışmanın zayıflattığı iddia(lar):** paket-atfı hesabı — üç hasar: (1) artış > düşüş, 2014 hâlâ 2000 üstü (Tablo 2); (2) 2004–2010 plato + paket-düğüm uyumsuzluğu (Tablo 2, Joinpoint); (3) ulusal NHANES null (Discussion) → WIC-özgüllük = seçim/kompozisyon şüphesi
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Pan 2016 MMWR (WIC 2–4y obezite 2000–2014); Skelton / Claire Wang NHANES şiddetli-obezite serileri (ulusal null doğrulaması için)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı sentez ekibince) — WIC kompozisyon kaymasının (etnisite, enrollment) trende katkısının nicelenmesi
