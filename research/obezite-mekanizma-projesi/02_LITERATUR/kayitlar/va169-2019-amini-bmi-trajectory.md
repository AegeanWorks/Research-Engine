# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Application of multiple-group latent growth model to determine the effect of shift work on body mass index among petrochemical industries staff
- **Yazarlar / yıl / dergi:** Amini M, Zayeri F / 2019 / Medical Journal of the Islamic Republic of Iran
- **DOI / PMID:** 10.34171/mjiri.33.109 / 31934569 (Europe PMC doğrulandı; PMCID: PMC6946924)
- **Tam metne erişildi mi:** evet (Europe PMC fullTextXML, 2026-11-04)
- **Supplement okundu mu:** evet/hayır — ayrı suplement dosyası yok; ana metin Tablo 1–4 okundu
- **Kayıt tarihi / kaydeden:** 2026-11-04 / literatür alt-ajanı (VA-169 turu)

## SINIFLANDIRMA
- **D kodu:** (öneri) D3 — boylamsal kohort (2012–2015 yıllık), sonuç ÖLÇÜLMÜŞ (kalibre terazi + metalsiz boy ölçer) → z-cap yok. Nihai kod ana oturum kararı.
- **E kodu:** (öneri) E4 — deneysel doz yok; gerçek-dünya rotasyonlu vardiya (4 sabah + 4 akşam + 4 gece, saat yönünde) vs 08:00–16:00 gündüz, insanda gözlenen aralık içinde · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat (deneysel doz çalışması değil; doldurulamaz)
- **İlgili katman(lar):** (L1–L10 — §4) (ana oturum atar)
- **İlgili hipotez kartı/kartları:** (H##) (ana oturum atar)
- **Rakip model bağlantısı:** M-CIRC (sirkadiyen bozulma → BMI yörüngesi yolu)

## TASARIM
- **Model sistemi:** insan popülasyonu; İran Mahshahr petrokimya personeli; %97 erkek (3574E/112K), yaş 24–66 (ortalama 41.18 ± 8.63)
- **n:** toplam 3686 ; grup başına: vardiya 1814 + gündüz 1872 ; **biyolojik replikat** yok / teknik replikat yok (gözlemsel kohort; birey-içi yörünge LGC ile)
- **Süre:** 4 yıllık periyot, yıllık ölçüm (2012, 2013, 2014, 2015; yükler 0,1,2,3 lineer model — CFI 1.000, TLI 1.000, RMSEA 0.000; kuadratik reddedildi)
- **Maruziyet / müdahale:** rutin saat-yönünde rotasyon (4 sabah + 4 akşam + 4 gece) vs 08:00–16:00 gündüz. Sınıf: gece içeren rotasyonlu vardiya
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** gündüz çalışanları (N=1872)
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** BMI yörüngesi (başlangıç düzeyi = intercept + yıllık değişim = slope)
- **Ölçüm yöntemi:** ÖLÇÜLMÜŞ — yıllık periyodik muayenede standart teknik/ekipman (ayakkabısız metal boy ölçer, hafif giysiyle kalibre terazi)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması var mı?) işyeri sağlık merkezi kayıtları; ön-kayıt yok; örnekleme yok (merkeze başvuran tüm personel)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): (uygulanamaz — insan kohortu)

Hücre çalışması ise (§3.4): (uygulanamaz — insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI intercept (başlangıç düzeyi) | 26.222 (SE 0.096) | 25.903 (SE 0.124) | −0.319 kg/m² | — | p<0.001 (her ikisi de >0'dan farklı) | Tab 4 |
| BMI slope (yıllık değişim) | 0.203 (SE 0.020)/yıl | 0.347 (SE 0.034)/yıl | +0.144 kg/m²/yıl | — | fark p<0.001 (metin) | Tab 4 + metin |
| Genel ortalama intercept / slope (tüm personel) | 26.10 (SE 0.09) / 0.26 (SE 0.02)/yıl | — | — | — | p<0.001 | Tab 3 |
| Yaş (karıştırıcı adayı) | 43.33 ± 8.35 | 38.96 ± 8.35 | −4.37 yıl | — | p<0.001 | Tab 1 |
| Cinsiyet dağılımı | gündüz 102K/1770E | vardiya 10K/1804E | — | — | p<0.001 | Tab 1 |

- **Dağılım ölçüsü:** LGC yol katsayıları SE ile; tanımlayıcılar SD
- **Baz değer (baseline) ve mutlak ölçek:** (K8) genel intercept 26.10 (fazla kilolu bantta başlangıç); vardiya başlangıçta DAHA ZAYIF (25.90 vs 26.22) — entry-BMI farkı mevcut
- **Doz–yanıt (K4):** 1 düzey (vardiya evet/hayır) ; monotonik ___ ; eğri şekli lineer (kuadratik model reddedildi: CFI 0.903, RMSEA 0.209) ___
- **Zaman seyri:** yıllık 4 nokta; eğim farkı tüm periyoda yayılmış (ara-kırılım yok)
- **Etki büyüklüğü (standardize):** 4 yılda birikmiş fark ≈ 0.58 kg/m² (~1.7 kg @1.75 m); slope varyansı vardiyada belirgin büyük (1.733 vs 0.274) — bireyler-arası heterojenlik yüksek
- **Dropout / kayıp veri:** raporlanmamış (merkeze başvuranların verisi; kayıp/izlem-oranı, eksik-veri ele alımı belirtilmemiş)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** figür yok; tüm sayılar Tab 3–4 + metinde

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** ölçülmüş BMI ile vardiyalıların yıllık BMI eğimi gündüzcülerden ~0.14 kg/m² daha dik; vardiya grubu daha genç olmasına RAĞMEN daha hızlı kilo alıyor (yaş-karıştırıcısı etkinin aleyhine çalışıyor yönünde ham kanıt)
- **Ne göstermiyor (sık yapılan aşırı-okuma):** modelde HİÇBİR kovaryat ayarı yok (yaş, tenure, yaşam tarzı) — yazarlar da kısıt olarak yazmış; eğim farkı ayarlı etki DEĞİL; nedensel "cause overweight" dili veriyi aşıyor; tek şirket, %97 erkek
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** gözlemsel boylamsal; ayarsız grup karşılaştırması; artık-karıştırma dışlanamaz
- **Ters nedensellik kontrolü (K7):** zayıf uygulanabilir; entry-BMI raporlanmış (vardiya daha zayıf başlıyor — ters-seçim lehine değil) ancak çıkış/tenure analizi YOK
- **İnsana çeviri mesafesi:** doğrudan insan verisi + ölçülmüş sonuç; ancak İran tek-şirket petrokimya, erkek-ağırlık, genellenebilirlik kısıtlı

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "vardiya programı petrokimya personelinde fazla kiloya NEDEN olabilir (can cause overweight)"; ayarlı Morikawa/Suwazono çalışmalarıyla uyumlu olduğu öne sürülüyor
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yön uyumlu ama "neden" dili ayarsız modelle desteklenmez; yazarlar kısıtlarda yaş/tenure ayarının "imkânsız" olduğunu kabul ediyor

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** kovaryat ayarı yok (yazar-beyanlı); yaşam tarzı/diyet/fiziksel aktivite ölçülmemiş; BMI-artış nedeni bilgisi yok; tek şirket (genellenemez); kadın %3
- **Seçim analizleri (kayıt zorunluluğu):** (i) entry-BMI: RAPORLANMIŞ (vardiya 25.90 < gündüz 26.22; + yaş farkı 38.96 vs 43.33) ancak modele alınmamış; (ii) exit-direction: YOK (bırakma/değiştirme analizi yok); (iii) tenure: YOK ("history of work" ayarı imkânsız — yazar beyanı); (iv) dropout: RAPORLANMAMIŞ; (v) sağlıklı-çalışan tartışması yok
- **İstatistik sorunları:** çok-grup LGC'de parametreler kısıtsız tahminlenmiş (gruplar-arası fark testi istatistiği raporda yok, yalnızca metinde p<0.001); intercept–slope kovaryansı standartlaştırılmış raporlanmış ama grup-fark anlamlılığı test edilmemiş
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** çıkar çatışması beyan edilmemiş ("declare no competing interests"); veri izni: Dr. Hassanzade
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var ___ ; etki büyüklüğü tekrarda ___ (ana oturum doldurur)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no) (ana oturum işler)
- **Bu çalışmanın zayıflattığı iddia(lar):** (ana oturum işler)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Suwazono 2008 (Obesity 16:1887–93, PMID 18535539 — Japon erkek vardiya→kilo alımı, ayarlı) + Morikawa 2007 (ayarlı Japon kohortu) — ikisi de tam metin kapalı (inPMC:N), erişim gerekir
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı) (ana oturum işler)
