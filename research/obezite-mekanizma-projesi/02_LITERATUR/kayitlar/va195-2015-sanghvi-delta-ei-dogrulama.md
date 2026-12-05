# ÇALIŞMA KAYDI

> VA195 — bireysel-düzey dinamik kilo modeli uyumları (sorgu damgası: 2026-11-04).
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Validation of an inexpensive and accurate mathematical method to measure long-term changes in free-living energy intake
- **Yazarlar / yıl / dergi:** Sanghvi A, Redman LM, Martin CK, Ravussin E, Hall KD / 2015 / Am J Clin Nutr 102(2):353–358
- **DOI / PMID:** 10.3945/ajcn.115.111070 / PMID 26040640 (Europe PMC ile doğrulandı; PMCID PMC4515869)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Fig 1–3 + Tab 1 okundu)
- **Supplement okundu mu:** hayır (belirsizlik analizi ve MATLAB kodu supplementte; ana metin özetliyor)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA195 alt-oturum (toplayıcı; hüküm ana oturumun)

## SINIFLANDIRMA
- **D kodu:** D2 (öneri — gerekçe: CALERIE randomize kontrollü insan verisi + objektif DLW/DXA referansı, ancak serbest-yaşam koşulu ve uyum değişkenliği; model testi ikincil) · nihai hüküm ana oturumun
- **E kodu:** E4 (öneri — gerekçe: maruziyet ajanı/doz yok; model parametreleri önceden sabit: ρ=8840±450 kcal/kg, ε=25.8±1.0 kcal/kg/gün) · nihai hüküm ana oturumun
- **İlgili katman(lar):** L1 (organizma düzeyi enerji akışı; ΔEI = ΔEE + ΔES/Δt ters-çözümü)
- **İlgili hipotez kartı/kartları:** ana oturum belirleyecek (VA195)
- **Rakip model bağlantısı:** M-EBM (NIDDK/Hall enerji-dengesi modelinin lineerleştirilmiş ters-kullanımı; Thomas tipi bireysel modelle tamamlayıcı)

## TASARIM
- **Model sistemi:** insan; CALERIE 2-yıllık kalori kısıtlaması çalışması, serbest yaşayan yetişkinler (21–51 yaş, BKİ 21–29, kadın+erkek)
- **n:** toplam 140 (ΔEI hesaplanabilen: 0–26 hf n=135; 26–52 hf n=125; 52–78 hf n=117; 78–104 hf n=115; 2 yılı tam verili n=112) · **biyolojik replikat** = birey / teknik replikat yok
- **Süre:** 2 yıl; 4 zaman aralığı (26'şar hafta); DLW 6/12/18/24. aylarda, DXA bazalda 2 kez + 6/12/18/24. aylarda, tartı 1/3/6/9/12/18/24. aylarda
- **Maruziyet / müdahale:** reçete %25 kalori kısıtlaması (gerçekleşen: üstel azalan ΔEI zaman seyri; uyum değişken)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** CALERIE kontrol kolu bu analizde kullanılmadı; her bireyin bazal ölçümü referans (ΔEI değişimi)
- **Randomizasyon:** CALERIE randomize (ikincil kullanım) · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** 4 aralıkta ΔEI: model (demografi + tekrar tartı) vs DLW/DXA alım-dengesi yöntemi
- **Ölçüm yöntemi:** tartı + DLW (EE; her ölçümde %5 CV varsayımı) + DXA (yağ kütlesi; %1 CV varsayımı) + NIDDK modeli
- **Kayıt (registry) no ve protokol uyumu:** NCT00427193; kayıp veri aralık-bazında (n düşüşü raporlu, ITT/per-protocol etiketi yok)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — bu bölüm uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| ΔEI 0–26 hf: DLW/DXA (referans) | — | −480 ± 20 kcal/gün (ort ± SEM) | — | — | — | Tab 1 |
| ΔEI 0–26 hf: model | — | −455 ± 14 kcal/gün | 25 kcal/gün | — | p=0.14 (eşli t) | Tab 1 |
| ΔEI 26–52 hf: DLW/DXA vs model | −274 ± 19 | −257 ± 11 kcal/gün | 17 kcal/gün | — | p=0.34 | Tab 1 |
| ΔEI 52–78 hf: DLW/DXA vs model | −224 ± 21 | −203 ± 10 kcal/gün | 21 kcal/gün | — | p=0.32 | Tab 1 |
| ΔEI 78–104 hf: DLW/DXA vs model | −208 ± 22 | −171 ± 10 kcal/gün | 37 kcal/gün | — | p=0.11 | Tab 1 |
| Bireysel RMS sapma (tüm aralıklar, overall) | — | 215 kcal/gün | — | — | — | Abstract + §Results |
| Bireysel RMS sapma (aralık-bazında) | — | 191 / 199 / 227 / 246 kcal/gün (0–26 / 26–52 / 52–78 / 78–104 hf) | — | — | — | Tab 1 |
| Uyum limitleri (ort fark ± 1.96 SD) | — | (−348, 397) / (−373, 407) / (−424, 466) / (−442, 514) kcal/gün | aralık genişliği ~745–956 kcal/gün | — | — | Tab 1 |
| Bireysel ΔEI Pearson r (model vs DLW/DXA) | — | 0.57 / 0.41 / 0.24 / 0.19 (aralık sırasıyla; p<0.0001, <0.0001, <0.01, =0.05) | zamanla azalan korelasyon | — | — | Tab 1 |
| Spearman-düzeltmeli r_s (ölçüm belirsizliği için) | — | 0.69 (0.54–0.82) / 0.59 (0.36–0.78) / 0.36 (0.09–0.60) / 0.28 (0–0.54) | — | — | — | Tab 1 |
| Bireysel ΔEI fark dağılımı (tüm aralık değerleri) | — | çoğu ±132 kcal/gün içinde; dörtte-üçü ±250 içinde | — | — | — | Fig 3A + metin |
| Birey-ortalamalı ΔEI fark dağılımı | — | çoğu ±158 kcal/gün içinde; dörtte-üçü ±230 içinde | — | — | — | Fig 3B + metin |
| Fig 1 örnek birey (66 kg, 45 y kadın): model vs DLW/DXA %95 GA | — | GA'lar örtüşüyor; her iki yöntemin GA genişliği "birkaç yüz kcal/gün" | — | — | — | Fig 1B + metin |

- **Dağılım ölçüsü:** SEM (grup ortalamaları), SD (uyum limitleri = ±1.96×farkların SD'si), RMSD (bireysel)
- **Baz değer (baseline) ve mutlak ölçek:** bazal EE DLW ile ölçüldü (mutlak EI değil, ΔEI raporu); bazal fiziksel aktivite düzeyi ~1.6 varsayımı
- **Doz–yanıt (K4):** uygulanamaz (tek reçete; uyum-zaman seyri üstel)
- **Zaman seyri:** model-referans korelasyonu zamanla düşüyor (r 0.57→0.19); RMSD büyüyor (191→246); model tüm aralıklarda ortalama azalımı hafif eksik tahmin etti (sistematik yön: fiziksel aktivite düşüşü modelde küçük)
- **Etki büyüklüğü (standardize):** raporlanmadı
- **Dropout / kayıp veri:** 140 → aralık-bazında 135/125/117/115; 112 tam-2-yıl; ele alış yöntemi (ITT/per-protocol) belirtilmemiş
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 (tek bireyde ΔEI zaman seyri + iki yöntemin %95 GA bandı), Fig 2 (112 tam-verili bireyin ortalama kilo + ortalama ΔEI seyri), Fig 3 (bireysel RMSD frekans + kümülatif % eğrileri)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (1) Grup-k + bireysel-rezidü örüntüsünün en temiz örneği: grup ortalaması tüm aralıklarda <40 kcal/gün ve anlamsız farkla tutarken, bireysel RMSD 215 kcal/gün ve uyum-limit aralığı ~800–1000 kcal/gün. (2) Bireysel k dağılımı YOK: model parametreleri grup-sabitli (ρ, ε); bireye özgü fit edilen hız sabiti yok — VA195 sorusundaki "bireysel k" bu çalışmada kestirilmedi. (3) Doğrulama tasarımı güçlü: tüm parametreler önceden sabit, ΔEI verisine ayarlanmadı ("no parameters were adjusted") → bağımsız ölçüm modalitesine (DLW/DXA) karşı prospektif-benzeri dış doğrulama; holdout/çapraz-doğrulama yok ama parametre-kilitli tasarım aşırı-uyumu dışlar.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bireysel ΔEI kestiriminin "doğru" olduğunu göstermiyor — yazarların kendisi "her bireysel ΔEI değeri dikkatle yorumlanmalı; model DLW/DXA'nın yerini her amaçla tutamaz" diyor. Obez bireylerde geçerlilik gösterilmedi (CALERIE BKİ 21–29; yazarlar kabul ediyor).
- **Nedensellik etiketi (K6):** KORELE (yöntem-uyum geçerliliği; nedensel müdahale testi değil) · **Gerekçe:** model çıktısı vs referans ölçüm karşılaştırması
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil
- **İnsana çeviri mesafesi:** doğrudan insan; kısıt: obez popülasyona genellenmedi, mutlak EI (bazal) için DLW gerekir, yalnızca ΔEI verir

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "DLW/DXA ile karşılaştırılabilir doğru ve ucuz ΔEI kestirimi; geriye dönük her tartı-verili çalışmada kullanılabilir; gerçek-zamanlı uyum geri-bildirimi potansiyeli."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** grup-ortalama doğruluğu bireysel kesinlikten ayrı tutulmadan "doğru" vurgusu; bireysel GA'ların birkaç yüz kcal/gün olduğu ve obezlerde doğrulanmadığı yazarlarca kabul ediliyor ancak başlık iddiası ("accurate") grup düzeyine ait

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Referans yöntemin kendisi belirsiz: DLW 6-ay pencerede 2 haftalık ölçüm, ara dönemler enterpole; DXA 2-bölmeli hidrasyon varsayımı kilo kaybında bozulabilir (yazarlar kabul ediyor). (2) Obez yok (BKİ ≤29). (3) Holdout/çapraz-doğrulama yok (tasarım parametre-kilitli olduğu için kabul edilebilir, ancak raporlanmalı). (4) Kayıp veri ele alınışı belirtilmemiş.
- **İstatistik sorunlar:** aralık-bazında 4 ayrı eşli t-testi, çoklu karşılaştırma düzeltmesi yok (hepsi ns olduğu için sonuç değişmez); Pearson r ölçüm-belirsizliğiyle sönümleniyor (Spearman düzeltmesiyle ele alınmış — güçlü yan)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** KDH: NIH adına vücut-ağırlığı yönetimi için matematik-model patent başvurusu (bildirildi)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu makalede yok; model Guo 2018'de aynı CALERIE kohortunda kilo-yönünde test edildi (VA195 kaydı)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** iddia-defteri satır no — ana oturum işleyecek
- **Bu çalışmanın zayıflattığı iddia(lar):** "bireysel tartı eğrisinden bireysel alım hassas okunur" — zayıflatır (bireysel RMSD 215, limit aralığı ~±450)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Hall & Chow 2011 AJCN (bireysel ΔEI güven aralığı yöntemi, PMID 21562087); Thomas 2014 AJCN uyum-plato (PMID 25080458); Guo 2018 (VA195 kaydı var)
- **Açtığı veri açığı:** obez bireylerde tekrarlı DLW/DXA + tartı ile bireysel ΔEI doğrulaması yok (yazarların açık çağrısı); bireysel k/ε dağılımı yok (`veri-aciklari.md` satırı ana oturumda)
