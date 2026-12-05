# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

> Sorgu damgası: 2026-11-04 · Europe PMC REST + web: TITLE_ABS:("maternal obesity" OR GDM) AND TITLE_ABS:(offspring) AND TITLE_ABS:(genetic OR confounding OR "paternal") → 312 hit (Python urllib ile doğrulandı). Bu kayıt atanan sorgu-kümesi dışından web-tamamlayıcı olarak seçildi; çok-varyantlı MR null karşı-kanıtı olduğu için Europe PMC core-kayıt ile PMID/DOI doğrulandı. K5b adversarial havuz kaydı.

---

## KÜNYE
- **Başlık:** Using Genetic Variation to Explore the Causal Effect of Maternal Pregnancy Adiposity on Future Offspring Adiposity: A Mendelian Randomisation Study
- **Yazarlar / yıl / dergi:** Richmond RC, Timpson NJ, Felix JF, Palmer T, Gaillard R, McMahon G, Davey Smith G, Jaddoe VW, Lawlor DA / 2017 / PLoS Medicine 14(1):e1002221
- **DOI / PMID:** 10.1371/journal.pmed.1002221 / PMID 28118352 (PMCID PMC5261553; Europe PMC ile doğrulandı 2026-11-04, isOpenAccess=Y)
- **Tam metne erişildi mi:** evet (PMC5261553 fullTextXML; Abstract + Table 2 + metin okundu — sayı alıntısı abstract'tan değil)
- **Supplement okundu mu:** evet sayılır (S2 kohort-dağılımı + S3 konfounder-dağılımı + S4 R² + S5 F-istatistiği + S6/S7 detay + S14 allel-skor ayarlı gözlemseli metin-içi atıflarıyla)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va165-k5b (counter-evidence subagent)

## SINIFLANDIRMA
- **D kodu:** (öneri) D5 — çok-varyantlı iki-örneklem MR + maternal/offspring-allel-skor ayrıştırmalı IV + bağımsız-replikasyon (Generation R) + meta-analiz triangülasyonu · Nihai kod ana oturum kararı
- **E kodu:** (öneri) E1 · **Gerekçe:** kullanılan doz = per-1-SD maternal pre/erken-gebelik BMI (3.7 kg/m² eşdeğeri) ; insanda ölçülen aralık = aynı (ALSPAC/Generation R gebe dağılımı) ; oran = ~1 kat (gözlemsel-enstrümantal)
- **İlgili katman(lar):** L1 (fenotip: 7–18y BMI + 10–18y DXA yağ-kütle-indeksi FMI) + L9 (gelişimsel pencere: gebelik → çocukluk–ergenlik)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar)
- **Rakip model bağlantısı:** M-DEV (test edilen: maternal-gebelik-adipositesi intrauterin-etkisi → yavru adipositesi) + M-OBS (yöntem: pleiotropi/miras-karıştırması ayrışımı)

## TASARIM
- **Model sistemi:** insan popülasyonu; ALSPAC keşif (1991–92 İngiltere) + Generation R replikasyon (Hollanda) prospektif doğum kohortları
- **n:** ALSPAC yaşa-göre 2.521–3.720 (7–18y tekrarlı-ölçüm); Generation R replikasyon 2.337 (6y BMI); pooled 6.057 (ALSPAC-7y + GenR-6y); maruziyet-GWAS N=249.796'ya dayalı skorlar ; **biyolojik replikat** yok (gözlemsel-genetik) / teknik replikat yok
- **Süre:** maruziyet pre/erken-gebelik BMI → sonlanım 7–18y BMI + 10–18y FMI
- **Maruziyet / müdahale:** ağırlıklı BMI allel-skorları (32-SNP birincil + 97-SNP duyarlılık; Speliotes GWAS ağırlıklı, additif model); maternal-skor IV + offspring-skor ayarlaması (iletim-yolu kapatma, Fig 1); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** offspring-allel-skor ayarlaması (miras-karıştırma kontrolü) + paternal-BMI/maternal-sigara/parite konfounder-ayarlı gözlemseli; diyet kontrolü yok
- **Randomizasyon:** yok (Mendel-randomizasyonu enstrümantal, 2SLS TSLS) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** SD-biriminde yavru BMI (7–18y) + FMI (10–18y) per-1-SD maternal BMI
- **Ölçüm yöntemi:** kohort antropometrisi (BMI) + DXA FMI + GWAS-özet IVW/2SLS + Egger/medyan/mod duyarlılıkları + heterojenite/pleiotropi-testleri + bootstrap z-testi (gözlemsel-IV farkı)
- **Kayıt (registry) no ve protokol uyumu:** MR-protokolü; K9 ön-kayıt yok; maruziyet/sonlanım yaş-cinsiyet (+ maternal-yaş/offspring-yaş/cinsiyet) standardize; first-stage R²/F + konfounder-dağılım testli (S3–S5)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan MR-triangülasyonu — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

**Kademe tanımı (bu kayıt):** Kademe-1 = konfounder-ayarlı gözlemseli (multivariable); Kademe-2 = offspring-allel-skor ayarlı MR-IV (2SLS) + 97-SNP duyarlılığı; Kademe-3 = Generation R replikasyonu + pooled meta + pleiotropi/Egger duyarlılıkları.

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Baz: maternal SD | — | 1 SD = 3.7 kg/m² | — | — | — | Abstract + Table 2 |
| Enstrüman gücü | — | 32-SNP skor R² %2.2; min F=45 (tüm MR F>45) | — | — | S4–S5 | metin + S4–S5 |
| **ALSPAC 7y BMI: gözlemseli (kademe-1)** | — | **+0.25 SD per SD maternal BMI** | — | — | **%95 CI 0.21–0.29 (≈+0.56 kg/m²)** | **Abstract + Table 2** |
| **ALSPAC 7y BMI: MR-IV offspring-ayarlı (kademe-2)** | — | **+0.04 SD** | **gözlemselden −0.21 SD sapma (%84 sönüm)** | — | **%95 CI −0.21–0.30 (null)** | **Abstract + Table 2** |
| ALSPAC 18y BMI: gözlemseli | — | +0.33 SD (≈+0.76 kg/m²) | — | — | %95 CI 0.28–0.37 | metin + Table 2 |
| ALSPAC 18y BMI: MR-IV | — | −0.03 SD (özet 0.03 [−0.26–0.32] 18y) | −0.36 SD sapma | — | %95 CI −0.32–0.26 (null) | metin + Table 2 |
| FMI 10–18y: gözlemseli vs MR | gözlemseli BMI ile benzer | MR null (BMI ile benzer) | — | — | Table 2 | Table 2 |
| 97-SNP skor MR (ALSPAC) | — | 32-SNP ile benzer null | — | — | metin | metin |
| **Pooled (ALSPAC-7y + GenR-6y, n=6.057): gözlemseli** | — | **+0.22 SD** | — | — | **%95 CI 0.19–0.25** | **Abstract** |
| **Pooled MR (97-SNP ALSPAC + 32-SNP GenR)** | — | **+0.05 SD** | **−0.17 SD sapma (%77 sönüm)** | — | **%95 CI −0.11–0.21; gözlemseli-IV fark p=0.05** | **Abstract** |
| Konfounder-dağılımı | skor konfounderlardan bağımsız (tek zayıf paternal-eğitim −0.03 [−0.07–0.00]) | maternal-BMI konfounderlarla ilişkili | — | — | S3 Table | metin + S3 |
| Allell-skor ayarlı gözlemseli (post-hoc S14) | — | nokta-tahmin esas-değişmez | — | — | S14 | metin + S14 |

- **Dağılım ölçüsü:** MR-beta %95 CI (2SLS/IVW) + gözlemseli beta %95 CI + bootstrap z-testi + first-stage F/R²
- **Baz değer (baseline) ve mutlak ölçek:** (K8) SD-birimli (1 SD maternal 3.7 kg/m²; 7y +0.25 SD≈+0.56 kg/m², 18y +0.33 SD≈+0.76 kg/m²)
- **Doz–yanıt (K4):** lineer-IV varsayımı; doz-seviyesi yok (tek-enstrüman-demeti)
- **Zaman seyri:** 7→18y tekrarlı-ölçüm tüm yaşlarda null-MR; tek-pencere pooled 7y/6y
- **Etki büyüklüğü (standardize):** gözlemseli 0.22–0.33 vs MR 0.04–0.05 (pooled fark p=0.05); %77–84 sönüm
- **Dropout / kayıp veri:** yaşa-göre 2.521–3.720 (attrisyon; S2'de cinsiyet/doğum-ağırlığı benzer); GenR replikasyon küçük ama pooled dar-CI
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig-oran grafikleri (nokta + CI-bar); S6/S7 detay betalar + S14 ayarlı-gözlemseli bu kayıtta metin-özetli

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aynı-ilişkinin genetik-enstrümantal karşılığı tüm yaşlarda nulla-centrili dar-olmayan ama tutarlı-null veriyor (7y +0.04 [−0.21–0.30]; 18y −0.03 [−0.32–0.26]; pooled +0.05 [−0.11–0.21]); gözlemseli-MR farkı pooled'da sınırda-anlamlı (p=0.05). FMI de aynı-paternde — yağ-kütlesine özgü intrauterin-etki yok.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Maternal-BMI intrauterin-etkisi sıfırdır-kanıtlandı" göstermiyor — MR CI'ları küçük-orta-etkiyi dışlamaz (pooled üst-sınır +0.21 SD); paternal-genotip üçlüsü + daha güçlü-skorla dar-CI tekrarı gerekli (yazar-limiti).
- **Nedensellik etiketi (K6):** MR-NULL (öneri — ana oturum hükmeder) · **Gerekçe:** birincil-2SLS + 97-SNP + GenR-replikasyon + pooled + Egger/pleiotropi duyarlılıkları aynı-yönde null; gözlemseli-MR %77–84 sönüm
- **Ters nedensellik kontrolü (K7):** tasarım-gereği ayrışık (germline enstrüman; ters-yön olanaksız) + offspring-skor negatif-kontrol mevcut
- **İnsana çeviri mesafesi:** doğrudan insan-genetiği; evren Avrupa-köken ALSPAC/GenR → diğer-kökenlere genelleme-sınırlı; SD-birimi klinik-eşiğe çevrilmemiş

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Bulgular gebelikte artan maternal BMI'nın yavru-adipositesine güçlü-nedensel intrauterin-etkisini destekleyecek az-kanıt sağlıyor."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — yazar güç-sınırını + maternal/paternal/offspring-genotip üçlü-veri ihtiyacını açıkça yazıyor

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Avrupa-köken ağırlık; R² %2.2 zayıf-enstrüman (F>45 olsa da CI geniş); tek-zaman maternal-BMI (pre/erken-gebelik); paternal-genotip yok
- **İstatistik sorunları:** S-tabloları bu kayıtta özetli (tam-duyarlılık denetlenemedi); pooled-fark p=0.05 sınırda; FMI heterojenitesi S-tablolarında
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** MRC, Wellcome, BHF, NIH, ERC fonları; GDS PLOS-Med-editör (beyanlı)
- **Tekrarlanabilirlik (K10):** GenR-içi-replikasyon mevcut (yön-tutarlı); bağımsız-dış-tekrar bu kayıtta yok; Bond 2026 MCoTS %79–94 genetik-pay ile yön-uyumlu

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — yazılmaz; ana oturum hükmeder)
- **Bu çalışmanın zayıflattığı iddia(lar):** maternal-BMI → 7–18y BMI/FMI güçlü-intrauterin-etki iddiası: (i) 7y +0.25→+0.04 (Table 2), (ii) 18y +0.33→−0.03 (Table 2), (iii) pooled +0.22→+0.05 [−0.11–0.21], p_dif=0.05
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Lawlor 2008 FTO-IV (bu brifing eşi, tek-lokus öncülü); Tyrrell 2016 JAMA MR (maternal-BMI/glukoz→doğum-ağırlığı, doğumda-etki/çocuklukta-sönüm tamamlayıcısı); Warrington maternal/offspring-ayrıştırma yöntem-refi
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — yazılmaz) maternal+paternal+offspring üçlü-genotipli + doğum-uzunluğu-ayrıştırmalı ergenlik-sonrası MR tekrarı gerekli

---

*Uyarı-işleme özeti (tahmin-başı): Gözlemsel kademe-1 (konfounder-ayarlı) → MR kademe-2 (offspring-skor ayarlı 2SLS, 32-SNP birincil + 97-SNP) → kademe-3 GenR-replikasyon + pooled + pleiotropi. 7y +0.25 [0.21–0.29] → +0.04 [−0.21–0.30]; pooled +0.22 [0.19–0.25] → +0.05 [−0.11–0.21], p_dif=0.05. FMI aynı-patern.*
