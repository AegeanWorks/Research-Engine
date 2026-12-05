# ÇALIŞMA KAYDI — Zhao 2024, WIC 2–4y şiddetli obezite REBOUND 2016–2020

> Karşı-kanıt kaydı (va192-k5b). WIC düşüşünün 2009 paket revizyonuna atfını zayıflatır.

---

## KÜNYE

- **Başlık:** Trends in Severe Obesity Among Children Aged 2 to 4 Years in WIC: 2010 to 2020
- **Yazarlar / yıl / dergi:** Zhao L, Freedman DS, Blanck HM, Park S / 2024 / Pediatrics 153(1):e2023062461
- **DOI / PMID:** 10.1542/peds.2023-062461 / PMID 38105679 (PMCID PMC10863498; Europe PMC ile doğrulandı 2026-11-04)
- **Tam metne erişildi mi:** evet (PMC açık erişim tam metin)
- **Supplement okundu mu:** hayır (PMC sayfasında ek dosya görülmedi; tüm sayılar ana metin Tablo 1/2/3 ve Fig 1'den)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va192-k5b (karşı-kanıt alt-ajanı)

## SINIFLANDIRMA

- **D kodu:** D9 (idari program sensüsü, zaman serisi; nedensel ayrıştırma yok)
- **E kodu:** E1 · **Gerekçe:** repo önceli (2017-freedman-wic-bebek.md) ile tutarlı — eğitimli WIC personeli ölçümü (1/4 libre, 1/8 inç, standart CDC sürvey protokolü, geçerliği test edilmiş); NOT: çocuk-başına paket-dozu nicelenmedi, bu E-belirsizliği ZAYIFLIKLAR'da işaretli
- **İlgili katman(lar):** L1 (fenotipik gözetim; mekanik düğüm yok — popülasyon prevalans verisi)
- **İlgili hipotez kartı/kartları:** H— (numara sentez ekibince eşleştirilecek; krş. 2017-freedman-wic-bebek.md §BAĞLANTILAR — WIC-2009 paket revizyonu açıklama kartına ALEHTE veri olarak işlenmeli)
- **Rakip model bağlantısı:** politika/gıda-çevresi açıklama hesabına karşıt veri; mekanik M-kodu yok (en yakın kısmi örtüşme M-UPF, ancak test edilen düğüm politika etkisidir)

## TASARIM

- **Model sistemi:** WIC Participant and Program Characteristics (WIC-PC) sensüsü; 2–4 yaş; 50 eyalet + DC + 5 teritorideki WIC ajansları
- **n:** toplam 16.557.172 (2010: 3.307.442; 2016: 2.818.594; 2020: 1.646.747 — kayıt yarıya düştü, seçim tehdidi)
- **Süre:** 2010, 2012, 2014, 2016, 2018, 2020 (iki-yıllık dalgalar; Joinpoint düğümü 2016)
- **Maruziyet / müdahale:** takvim dönemi (2010→2016 vs 2016→2020); şiddetli obezite = CDC BMI-yaş ≥ %95'in %120'si veya BMI ≥ 35
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok; yaş (ay), cinsiyet, ırk-etnisite ayarlı lojistik regresyon (APD = 100 × ortalama marjinal etki)
- **Randomizasyon:** yok · **Körleme:** yok
- **Birincil sonlanım (önceden belirlenmiş):** şiddetli obezite prevalans trendi 2010–2020 (Joinpoint ile düğüm arama + dönem APD'leri)
- **Ölçüm yöntemi:** ölçülmüş ağırlık/boy → CDC 2000 BMI-yaş persentili
- **Kayıt (registry) no ve protokol uyumu:** yok (idari sensüs; K9 yok)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | 2010 | 2016 | 2020 | Mutlak fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Şiddetli obezite, ham prevalans (genel) | %2.12 (%95 GA 2.10–2.13) | %1.84 (1.83–1.86) | %2.03 (2.01–2.05) | 2010→2016 APD −0.19; 2016→2020 APD **+0.23** | +0.23 GA 0.21–0.26, p<.001 | Tablo 2 |
| 4 yaş | — | — | — | APD +0.35 (en büyük yaş artışı) | GA 0.28–0.42 | Tablo 2 |
| Hispanik | — | — | — | APD +0.41 (en büyük grup artışı) | GA 0.36–0.46 | Tablo 2 |
| AI/AN 2016→2020 | — | — | — | APD −0.01 (değişim yok) | GA −0.27–0.25, ad | Tablo 2 |
| Beyaz (non-Hisp) 2016→2020 | — | — | — | APD +0.03 (değişim yok) | GA −0.01–0.07, ad | Tablo 2 |
| Ajans düzeyi 2016→2020 | — | — | — | 56 ajansın 21'inde anlamlı artış; yalnızca Alaska'da anlamlı düşüş (APD −0.59); en büyük artış California APD +0.54 | p<.05 (ajans lojistik) | Tablo 3 |
| 2020 örneklem kaybı | 3.307.442 (2010) | 2.818.594 (2016) | 1.646.747 | 2020 kayıtlarının ~%15.8'i (Mart–Nisan 2020, COVID veri kalitesi) dışlandı | — | Metot + Tablo 1 |

- **Dağılım ölçüsü:** % + %95 GA (ham); APD %95 GA (ayarlı)
- **Baz değer (baseline) ve mutlak ölçek (K8):** 2010 %2.12; 2020 %2.03 — on yıllık net değişim ≈ −0.09 puan (~sıfır); ara düşüşün tamamı geri alındı
- **Doz–yanıt (K4):** yok (dönem trendi; Joinpoint tek düğüm: 2016)
- **Zaman seyri:** düşüş yalnızca 2010–2016; 2016 düğümünden sonra tüm cinsiyet/yaş/gelir alt gruplarında ve AI/AN + beyaz hariç tüm etnik gruplarda anlamlı artış
- **Etki büyüklüğü (standardize):** APD +0.23 puan ≈ 2016 düzeyine göre ~%12.5 göreli artış
- **Dropout / kayıp veri:** cinsiyet/ağırlık/boy eksik veya biyolojik anlamsız 206.912 + Mart–Nisan 2020 sertifikalı 308.091 dışlandı; kayıt 2010→2020 yarıya indi (seçim/kompozisyon kayması)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 panel eğrileri (A: cinsiyet, B: yaş, C: ırk-etnisite, D: gelir) — tüm panellerde 2016 sonrası yukarı dönüş görsel olarak doğrulanır

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** 2010–2016 düşüşü 2016–2020'de TERSİNE DÖNDÜ; 2020 düzeyi (%2.03) 2010 düzeyine (%2.12) geri yaklaştı. Paket revizyonu yürürlükteyken şiddetli obezite ARTTI — kalıcı paket-etkisi hesabıyla uyumsuz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** artışın nedenini göstermez (paket-etkisizliği de kanıtlanmaz; COVID dönemi, kayıt kompozisyonu, ajans-uygulama farkları karışır). 2020 COVID dışlaması seçim yanlılığı yaratır.
- **Nedensellik etiketi (K6):** KORELE (trend) · **Gerekçe:** idari sensüs; politika ayrıştırması yok, kontrol grubu yok
- **Ters nedensellik (K7):** uygulanabilir değil (dönem etkisi); AMA kompozisyon değişimi (enrollment %50 düşüş) karıştırıcıdır — kayıt fakirleştiyse prevalans artışı sahte olabilir
- **İnsana çeviri mesafesi:** doğrudan insan; evren kısıtı (düşük gelirli WIC, non-tribal) not edilmeli

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** "declining trends … have been reversed. The upward trends are concerning"; düşüşe katkıda bulunan faktör olarak 2009 paket revizyonu + federal/eyalet girişimleri sayılıyor, ancak 2016 sonrası artış "mevcut popülasyon-düzeyi önleme çabalarının tam etkili olmayabileceği" şeklinde yorumlanıyor.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yazarlar düşüşü pakete yorarken artış için paket-dışı açıklamaları açık bırakıyor — asimetrik atıf; 2016 düğümünde paket politikasında değişiklik yok, oysa trend yön değiştirdi

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** evren WIC ile sınırlı (tüm gelirler genellenemez; tribal programlar hariç — AI/AN eğilimi temsil sorunu); eyaletler arası ölçüm-uygulama farkı; 2020 COVID dışlaması + enrollment çöküşü (3.31M→1.65M) seçim kayması riski (yazarların kendi itirafı: "residual confounding … may remain").
- **İstatistik sorunları:** n devasa → küçük APD'ler anlamlı; pratik okuma mutlak puanla yapılmalı (+0.23 puan küçük AMA yön-tersineliği esas hasar).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** intramural CDC + USDA/FNS verisi; çıkar çatışması bildirilmedi.
- **Tekrarlanabilirlik (K10):** Pan 2018 aynı evrende 2010–2014 düşüşünü bağımsız doğruluyor; NHANES aynı-tanımlı serilerde anlamlı trend yok (ulusal null) — WIC-özgüllüğü destekler ama paket-nedenselliğini değil.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** (sentez ekibi satır eşleştirecek)
- **Bu çalışmanın zayıflattığı iddia(lar):** "WIC 2–4y obezitesindeki düşüş 2009 paket revizyonunun kalıcı etkisidir" hesabı — 2016–2020 rebound (APD +0.23, Tablo 2; 21/56 ajans artışı, Tablo 3) doğrudan aleyhte veri
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Pan L ve ark. 2018 JAMA Pediatr (2000–2014 şiddetli obezite serisi); Daepp MIG ve ark. 2019 Pediatrics (paket-atıf lehte hesap — karşılaştırma için)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı sentez ekibince) — 2016 düğümünü açıklayan paket-dışı mekanizma (COVID, kompozisyon, ajans-uygulama heterojenliği) ayrıştırması
