# ÇALIŞMA KAYDI

> VA195-K5b — bireysel-trajektori karşıtı delil (sorgu damgası: 2026-11-04).
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## ARAMA KÜNYESİ (VA195-K5b, 2026-11-04)

- **Görev sorgu dizesi (değiştirilmeden):**
  `TITLE_ABS:(plateau OR stall) AND TITLE_ABS:(weight OR "weight loss") AND TITLE_ABS:(noise OR "measurement error" OR artifact OR "scale fluctuation")`
- **Tarih damgası:** 2026-11-04
- **Veritabanı + uç:** Europe PMC REST `search?query=<yukarıdaki>&format=json&pageSize=100&resultType=core`
- **hitCount:** **14** — 14/14 başlık elendi, insan kilo-platosu isabeti 0 (bkz. turun 1. kaydı; dizge-sıfırı, absence-holding değil).
- **Bu kaydın seçimi:** hedefli tamamlayıcı çekiş — `EXT_ID:21562087` Europe PMC REST hitCount=1 (PMID 21562087, PMCID PMC3127505, ücretsiz tam metin). Yöntemin mucidinin kendi-kısıtı olduğu için en güçlü dahili karşı-kanıt olarak seçildi. Fig 1–6 + Methods/Appendix-A sayıları çıkarıldı.
- **Tekrar-üretim URL'si (görev dizesi):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28plateau%20OR%20stall%29%20AND%20TITLE_ABS%3A%28weight%20OR%20%22weight%20loss%22%29%20AND%20TITLE_ABS%3A%28noise%20OR%20%22measurement%20error%22%20OR%20artifact%20OR%20%22scale%20fluctuation%22%29&format=json&pageSize=100&resultType=core`
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE
- **Başlık:** Estimating changes in free-living energy intake and its confidence interval
- **Yazarlar / yıl / dergi:** Hall KD, Chow CC / 2011 / Am J Clin Nutr 94(1):66–74
- **DOI / PMID:** 10.3945/ajcn.111.014399 / PMID 21562087 (Europe PMC ile doğrulandı; PMCID PMC3127505, ücretsiz tam metin)
- **Tam metne erişildi mi:** evet (PMC tam metin; Fig 1–6 + Methods + Appendix-A okundu; 2026-11-04)
- **Supplement okundu mu:** kısmen ("Supplemental data" elektronik-tablo örneği metin-atfı; hücre sayıları çekilmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA195-K5b alt-oturum (toplayıcı; hüküm ana oturumun)

## SINIFLANDIRMA
- **D kodu:** D2 (öneri — insan, kontrollü-yatarak besleme verisi n=3 + doğrulanmış makrobölme-modelinden sanal-serbest-yaşam denekleri; yöntem-kısıt çalışması) · nihai hüküm ana oturumun
- **E kodu:** E4 (öneri — maruziyet ajanı/doz yok; model parametreleri sabit: ρ=9100 kcal/kg, ε=22 kcal/kg/gün; test-girdisi −500 kcal/gün basamak + %20 rastgele dalgalanma) · nihai hüküm ana oturumun
- **İlgili katman(lar):** L1 (organizma düzeyi enerji dengesi ters-çözümü / bireysel güven aralığı)
- **İlgili hipotez kartı/kartları:** ana oturum belirleyecek (VA195; bireysel-k / Hall-k yorumlanabilirliği)
- **Rakip model bağlantısı:** M-EBM (içeriden-kısıt — Hall'ın kendi yöntemi bireysel-kesinliğe sınır koyar)

## TASARIM
- **Model sistemi:** (a) 3 obez birey, yatarak-kontrollü ~800 kcal/gün zayıflama (günlük tartı); (b) sanal-serbest-yaşam denekleri: 90-kg erkek (PAL 1,5), 120-kg kadın (PAL 1,5), 70-kg aktif erkek (PAL 1,7) + egzersiz-eklenen koşu
- **n:** yatarak-faz n=3 (135-kg/107-kg kadınlar, 199-kg erkek); sanal-faz koşul-başına 10 tekrarlı-çalıştırma ; **biyolojik replikat** 3 insan + 3 sanal-profil / teknik replikat yok
- **Süre:** sanal-protokol: 28 gün enerji-dengesi + 240 gün −500 kcal/gün basamak + dengeye-dönüş; tartı-aralığı T=1 gün, pencere n=28 (t≈28 gün)
- **Maruziyet / müdahale:** −500 kcal/gün alım basamağı (sanal) + %20 EI/sodyum/karbonhidrat rastgele-dalgalanması + su-bölmesi yanıtı
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** sanal-fazda bilinen-gerçek-EI (model-gerçeği) referans; insan-fazasında ölçülen-diyet referansı
- **Randomizasyon:** yok (yöntem-doğrulama) · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** ΔEI (enerji-dengeli-değerden alım-değişimi) + %95 güven aralığı (CI)
- **Ölçüm yöntemi:** tartı (günlük) + doğrusal-en-küçük-kareler eğim (a) + Appendix-A varyans-formülü; başlangıç-vücut-kompozisyonu sabit-varsayımı
- **Kayıt (registry) no ve protokol uyumu:** kayıtlı protokol yok (yöntem-makalesi)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — bu bölüm uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Değer | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|
| Yöntem varsayımı: tartı dalgalanma SD (s) | ~0,5 kg (normal-dağılımlı) | — | Methods + ref 7–10 |
| Yöntem hesabı: n=28 günlük tartıda SD(ΔEI) | 180 kcal/gün | %95 CI ±350 kcal/gün | Methods (ρ=9100, ε=22 ile) |
| Eşik-hüküm: CI<%300 kcal/gün için gereken | >28 gün günlük-tartı | — | Abstract + Methods + Results |
| Sanal 90-kg erkek: rezidü %95 CI | 290 kcal/gün | ort-rezidü 90 kcal/gün (10 koşu) | Fig 3C + metin |
| Sanal 120-kg kadın: rezidü %95 CI | 290 kcal/gün | ort-rezidü 54 kcal/gün | Fig 4C + metin |
| Sanal aktif 70-kg erkek: rezidü %95 CI | 300 kcal/gün | ort-rezidü 120 kcal/gün | Fig 5C + metin |
| Bilinmeyen-egzersiz koşusu (90-kg erkek + ~240 kcal/gün koşu): ort-rezidü | −220 kcal/gün (egzersiz-maliyeti ~240) | gerçek-ΔEI yine de CI-içinde (ayırt-edilemedi) | Fig 6B–C + metin |
| Yatarak-faz (n=3, ~800 kcal/gün): erken-hızlı-kayıp | ΔEI büyüklüğü aşırı-tahmin edildi (su-kaybı yakalanamadı) | sonraki lineer-fazda ölçü + CI örtüştü (3/3) | Fig 1A–C + metin |
| Thomas-2010 model karşılaştırması (83,8-kg kadın, 6-ay) | basit-yöntem ≈ model-tahmini | tek-nokta hariç tamamı CI-içinde (n=3 nokta, T=14 gün) | Fig 2A–B + metin |
| Mutlak-EI tabanı belirsizliği (IOM denklemleri) | %95 CI >450 kcal/gün | — | Discussion + ref 11 |
| Mutlak-EI tabanı (1399 yetişkin DLW, 5-kg bantta) | SD ~500 kcal/gün (erkek+kadın) | — | Discussion + ref 31 |
| DLW-bazal bile olsa kalan taban SD | ~100 kcal/gün | ΔEI-varyansına eklenir | Discussion + ref 32 |
| Diyet-geçişleri (28./268. günler) | en-büyük sapmalar (akışkan-kayması, basit-modelde yok) | — | Fig 3B + metin |

- **Dağılım ölçüsü:** rezidü-CI (%95, ±1,96×SE); IOM/DLW-taban SD; sanal-koşu ort-rezidüleri
- **Baz değer (baseline) ve mutlak ölçek (K8):** sanal-bazlar 70/90/120 kg (FM 11,6/23/52,6 kg; PAL 1,5–1,7); yatarak-faz 107–199 kg; mutlak-EI tabanı yukarıdaki SD'lerle sınırlı
- **Doz–yanıt (K4):** tek-basamak (−500 kcal/gün) + %20 gürültü; eğri yok
- **Zaman seyri:** diyet-geçişi-günlerinde sapma-büyümesi; lineer-fazda yakınsama
- **Etki büyüklüğü (standardize):** raporlanmadı
- **Dropout / kayıp veri:** sanal-fazda kayıp yok; insan-fazı n=3 tam-seri
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 (3 panel tartı + ΔEI-CI), Fig 2 (eğim-regresyon + CI-bantları), Fig 3–6 (tartı-serisi + ΔEI-tahmini + rezidü-CI); Appendix-A denklem-türetimi

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Bireysel tartıdan bireysel enerji-açığı okumanın mucidi, sınırını sayılandırdı: **günlük-tartıyla bile >28 gün gerek** (CI<%300 için); tipik CI ±290–350 kcal/gün, mutlak-EI tabanı ±450–500 kcal/gün. Klinik-benzeri seyrek-tartı + ~0,5 kg su-gürültüsü + bilinmeyen-egzersiz (−220 kcal/gün yanlılık, CI-içinde gizli) koşullarında bireysel-k/Hall-k eğiminden "enerji-dengesi okundu" iddiası bu bandın altında kalır. Başlangıç-hızlı-kayıp su-fazı ΔEI'yi sistematik-aşırır (Fig 1).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Yöntemin işe-yaramaz olduğunu göstermiyor — grup-ortalamada ve 28+-gün günlük-tartıda ΔEI izlenebilir; vurulan şey **seyrek-verili, kısa-pencereli bireysel-hız (k) yorumudur.** Sanal-denekler gerçek-insan-değildir (dış-geçerlik sınırı).
- **Nedensellik etiketi (K6):** KORELE (yöntem-doğrulama uyumu; nedensel müdahale testi değil) · **Gerekçe:** kestirim-vs-bilinen-gerçek karşılaştırması
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil
- **İnsana çeviri mesafesi:** insan-yatarak n=3 (dar) + bağımsız-modelden sanal-serbest-yaşam (parametre-kilitli test güçlü-yan, insan-değil zayıf-yan)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Sık-tartı + uzun-süre ile bireysel serbest-yaşam ΔEI makul-doğruluk/kesinlikle kestirilebilir; grup-ortalamada kesinlik artar; mutlak-EI için başlangıç-belirsizliği sınırlayıcıdır; bilinmeyen-egzersiz ΔEI'yi kaydırır ama gerçek-değer CI-içinde kalır.
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yazar "izlenebilir" derken >28-gün günlük-tartı + ±300 CI koşulunu koyar; bu koşul sağlanmayan klinik-serilerde bireysel-k okuması yazar-kapsamı dışındadır. Bu kayıt o dış-kapsam kullanımını vurur, yöntemin özünü değil.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** insan-doğrulaması yalnızca n=3 yatarak-faz; serbest-yaşam kanıtı sanal (aynı-ekol model-ailesi riski — yazar bağımsız-model vurgulu); başlangıç-kompozisyon/PAL sabit-varsayımı duyarlılık-testli ama gerçek-belirsizlik taşınır; su-bölmesi basit-modelde yok
- **İstatistik sorunları:** sanal-koşu n=10 tekrar; çoklu-panel (Fig 1–6) düzeltmesiz — ana-hüküm CI-genişliği olduğu için şişme-lehte-değil
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH kurum-içi program; bildirilen COI yok
- **Tekrarlanabilirlik (K10):** bağımsız dış-kohort tekrarı bu makalede yok; Guo 2018 / Sanghvi 2015 zinciri kısmi-dış-doğrulama sağlar (repo-içi VA195 kayıtları)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** iddia-defteri satır no — ana oturum işleyecek
- **Bu çalışmanın zayıflattığı iddia(lar):** "seyrek/klinik tartı-serisinden bireysel-k/Hall-k ile bireysel enerji-açığı okunur" — zayıflatır (CI ±290–350 + taban ±450–500 + su-fazı aşırımı + egzersiz-karışması)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Sanghvi 2015 bireysel-RMSD 215 (repo-içi); Guo 2018 rezidü-SD 2,6–3,2 kg (repo-içi); Thomas 2010 hesaplamalı-model (Fig 2 karşı-ucu, PMID 20962159)
- **Açtığı veri açığı:** su-düzeltmeli + egzersiz-ölçümlü gerçek-serbest-yaşamda 28+-gün bireysel-ΔEI dış-doğrulaması (VA195 tasarım girdisi)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:21562087&format=json&resultType=core
# hitCount=1 · PMID 21562087 · PMCID PMC3127505
# Methods (s~0.5kg, n=28, SD 180, CI ±350) + Fig 1 (su-asirimi) + Fig 3C/4C/5C (CI 290/290/300)
# + Fig 6C (rezidu -220) + Discussion (taban >450 / SD~500 / DLW-taban ~100) bu kayda alindi
# Supplement e-tablo hucreleri BORC — sayi uydurulmadi
```
