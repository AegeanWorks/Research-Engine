# ÇALIŞMA KAYDI

> VA195 — bireysel-düzey dinamik kilo modeli uyumları (sorgu damgası: 2026-11-04).
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** A simple model predicting individual weight change in humans
- **Yazarlar / yıl / dergi:** Thomas DM, Martin CK, Heymsfield S, Redman LM, Schoeller DA, Levine JA / 2011 / J Biol Dyn 5(6):579–599
- **DOI / PMID:** 10.1080/17513758.2010.508541 / PMID 24707319 (Europe PMC ile doğrulandı; PMCID PMC3975626)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Fig 1–6 okundu)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA195 alt-oturum (toplayıcı; hüküm ana oturumun)

## SINIFLANDIRMA
- **D kodu:** D2 (öneri — gerekçe: insan RCT verisinin ikincil kullanımı; CALERIE Faz I randomize + DXA/DLW objektif ölçüm, ancak serbest-yaşam uyum sorunu var ve model testi post-hoc; ward koşulu yok) · nihai hüküm ana oturumun
- **E kodu:** E4 (öneri — gerekçe: maruziyet ajanı/doz yok; model parametreleri fizyolojik aralıkta sabit: cl=1100, cf=9500 kcal/kg, a=0.02) · nihai hüküm ana oturumun
- **İlgili katman(lar):** L1 (organizma düzeyi enerji akışı: I, RMR, DIT, PA, SPA)
- **İlgili hipotez kartı/kartları:** ana oturum belirleyecek (VA195)
- **Rakip model bağlantısı:** M-EBM (enerji dengesi tek-boyutlu ODE; Chow-Hall 1B modeli ile kafa-kafaya karşılaştırma içerir)

## TASARIM
- **Model sistemi:** insan; 3 ayrı kilo-değişim çalışmasının bireysel verisiyle model testi (1: CALERIE Faz I kalori kısıtlaması; 2: Racette diyet-kompozisyon çalışması; 3: Levine aşırı besleme çalışması)
- **n:** CALERIE Faz I: CR+LCD kollarında 24 kayıtlı, **analiz edilen 19** (DXA/DLW tam verili); Racette: 13 (yüksek-yağ veya düşük-karbonhidrat kolu); aşırı besleme: 22 · **biyolojik replikat** = birey; teknik replikat yok
- **Süre:** CALERIE Faz I 24 hafta (168 gün); Racette 12 hafta (Fig 4); aşırı besleme 8 hafta (+1000 kcal/gün)
- **Maruziyet / müdahale:** (a) CR: bazalin %25 altı; LCD: 890 kcal/gün; (b) Racette: yüksek-yağ / düşük-karbonhidrat diyeti; (c) aşırı besleme: bazal gereksinimin ~1000 kcal/gün üstü (%98 uyumlu)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** model-test çalışması; kontrol kolu yok (her bireyin kendi bazal ölçümü referans)
- **Randomizasyon:** CALERIE Faz I kolları randomize (ikincil kullanım) · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** bireysel final vücut ağırlığı (model tahmini vs ölçülen)
- **Ölçüm yöntemi:** tartı (vücut ağırlığı) + DXA (vücut kompozisyonu → R hesabı) + DLW (E ölçümü → I = R+E ile alım kestirimi)
- **Kayıt (registry) no ve protokol uyumu:** orijinal çalışmaların kaydı bu makalede belirtilmemiş; model test protokolü önceden kayıtlı değil

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — bu bölüm uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| CALERIE Faz I 24-hf final ağırlık, ölçülen (grup) | — | 72.6 kg (grup ort; n=19) | — | — | — | §4.1 metin |
| CALERIE Faz I 24-hf final ağırlık, Heymsfield/Thomas model (grup) | — | 73.9 kg (grup ort) | +1.3 kg bias | ~+%2 | — | §4.1 metin |
| CALERIE Faz I bireysel MAE, Thomas model (ölçülen-uyumlu I) | — | 1.8 ± 1.3 kg (MAE ± SD) | — | — | — | §4.1 metin, Fig 2 |
| CALERIE Faz I bireysel MAE, Thomas model (%100-ilk-28-gün I varsayımı) | — | 1.5 ± 1.6 kg | — | — | — | §4.1 metin, Fig 3 |
| CALERIE Faz I bireysel MAE, Chow-Hall 1B model | — | 4.5 ± 3.3 kg (ilk I) / 4.6 ± 2.7 kg (revize I) | — | — | — | §4.1 metin |
| CALERIE Faz I maksimum bireysel mutlak hata | Thomas model 4.3 kg | Chow-Hall 12 kg (9 birey Thomas maksının üstünde) | −7.7 kg (maks hata farkı) | ~−%64 | — | §4.1 metin |
| Racette 12-hf final ağırlık, Chow-Hall grup ort | — | 85.3 ± 9.3 kg ("grup ortalaması doğru") | — | — | — | §4.2 metin, Fig 4 |
| Racette bireysel MAE, Thomas model | — | 1.7 ± 1.2 kg | — | — | — | §4.2 metin, Fig 4 |
| Racette bireysel MAE, Chow-Hall 1B | — | 2.9 ± 3.0 kg | — | — | — | §4.2 metin, Fig 4 |
| Racette maksimum bireysel mutlak hata | Thomas model 4.3 kg | Chow-Hall 11.1 kg | −6.8 kg | ~−%61 | — | §4.2 metin |
| Aşırı besleme 8-hf final ağırlık MAE, Thomas model | — | 2.5 ± 1.6 kg | — | — | — | §4.3 metin, Fig 5 |
| Aşırı besleme 8-hf final ağırlık MAE, Chow-Hall 1B | — | 5.5 ± 2.1 kg | — | — | — | §4.3 metin |
| Üç çalışma toplu: ölçülen vs tahmin final ağırlık | — | Fig 6 saçılım (bireysel noktalar; R²/RMSE sayısal verilmedi) | — | — | — | Fig 6 |

- **Dağılım ölçüsü:** MAE'nin SD'si (mutlak hataların standart sapması); SEM değil, çeviri gerekmez
- **Baz değer (baseline) ve mutlak ölçek:** örn. Fig 1 simülasyon bireyi: 77 kg, 172 cm, 44 yaş, hedef 2200 kcal/gün; CALERIE grup baz ağırlıkları Tab 3–5'te (bireysel tablo)
- **Doz–yanıt (K4):** uygulanamaz (tek reçete seviyesi + uyum varyasyonu; doz-yanıt eğrisi yok)
- **Zaman seyri:** ilk 4 haftada modelin öngördüğünden hızlı ilk düşüş (uyum ölçümünden sapma); infeeding bitiminden (12 hf) sonra ~haftalarca evde uyum sürmesi
- **Etki büyüklüğü (standardize):** raporlanmadı
- **Dropout / kayıp veri:** CR+LCD 24 kayıtlı → 19 analizli (5 eksik DXA/DLW; ele alınışı belirtilmemiş); CR+egzersiz kolu (n=12) analiz dışı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 (19 bireyin 24-hf ölçülen vs iki model tahmini), Fig 3 (tek bireyde 3 farklı I varsayımının yörüngesi), Fig 4 (13 Racette bireyi), Fig 5 (aşırı besleme yörüngeleri), Fig 6 (3 çalışma toplu final ağırlık saçılımı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (1) Grup ortalamasını iki model de doğru tuttururken (CALERIE 72.6'ya karşı 73.9/72.6; Racette ~85.3), bireysel MAE Thomas modelinde ~2–2.5 kat düşük ve SD'si dar (1.2–1.6'ya karşı 2.1–3.3) — grup-k + bireysel-rezidü örüntüsünün tipik örneği. (2) Maksimum bireysel hata Thomas modelinde 4.3 kg'da sabit (3 veri seti), Chow-Hall'da 11–12 kg — bireysel-kestirim güvenilirliği farkı. (3) RMSE raporlanmadı; MAE±SD var, kapsama (coverage) aralığı yok.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bireysel k (hız sabiti) dağılımı göstermiyor — modelde bireye özgü fit edilen parametre yok; tüm parametreler evrensel (s=0.67 kısıtlama / 0.56 aşırı besleme; a=0.02). "Bireysel model" iddiası, bireysel bazal veri + ölçülen alım ile çalıştırılan grup-parametreli modeldir. Ayrıca I girdisi aynı bireylerin DLW/DXA'sından türetildiği için kilo öngörüsü tam bağımsız değildir (kısmi döngüsellik).
- **Nedensellik etiketi (K6):** KORELE (uyum/öngörü geçerliliği; nedensel müdahale testi değil) · **Gerekçe:** model-kestirim vs ölçüm karşılaştırması; maruziyet randomize edilmedi (ikincil veri)
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil
- **İnsana çeviri mesafesi:** doğrudan insan verisi; ancak I girdisi DLW/DXA gerektirir (sahada ölçülemez), klinikte reçete-uyumu bilinmez

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Maksimum mutlak bireysel hata ~%60 azaldı; bireysel kilo değişimini güvenilir tahmin eden ilk model; diyete uyumu belirlemede kullanılabilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** grup-ortalama doğruluğu ile bireysel güvenilirlik metinde iç içe sunuluyor; bireysel 95% öngörü aralığı/kapsama hiç verilmedi; I girdisinin aynı bireylerden ölçülmesi (uyum biliniyor varsayımı) klinik "uyum testi" kullanımındaki döngüselliği tartışılmıyor; RMSE yok

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) I girdisi aynı çalışmanın DLW/DXA ölçümlerinden türetildi → kilo tahmini, alım ölçümüne koşullu; bağımsız prospektif öngörü değil. (2) Önceden kayıtlı analiz planı yok; %100-ilk-28-gün I varsayımı post-hoc uyum açıklaması (MAE 1.8→1.5). (3) 24→19 kayıp verinin ele alınışı belirtilmemiş. (4) RMSE, R², Bland-Altman limitleri yok; yalnızca MAE±SD.
- **İstatistik sorunlar:** çoklu karşılaştırma düzeltmesi yok; n küçük (13–22); alt-grup analizi yok; Fig 6 saçılımına sayısal uyum ölçüsü eşlik etmiyor
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bir yazar Merck & Co. (Heymsfield) — bildirildi
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu makalede yok; ancak aynı model Guo 2018'de (VA195 kaydı) bağımsız CALERIE Faz II verisinde test edildi

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** iddia-defteri satır no — ana oturum işleyecek
- **Bu çalışmanın zayıflattığı iddia(lar):** grup-ortalama doğruluğun bireysel doğruluğa genellenmesi — zayıflatır (Chow-Hall örneği)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Guo 2018 (VA195 kaydı var); Thomas 2014 AJCN uyum-plato modeli (PMID 25080458); Hall & Chow 2011 AJCN serbest-yaşam EI güven aralığı (PMID 21562087)
- **Açtığı veri açığı:** bireysel k/ε hız-sabiti dağılımı hiçbir çalışmada kestirilmedi; RMSE + nominal kapsama raporlayan bireysel fit çalışması yok (`veri-aciklari.md` satırı ana oturumda)
