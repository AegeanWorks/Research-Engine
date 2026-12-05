# ÇALIŞMA KAYDI ŞABLONU — VA-154 ENVANTER TARAMASI (VA-144 … VA-152)

> Kopya hedefi: `02_LITERATUR/kayitlar/2026-va154-T318-L1-envanter.md`
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer. Bu dosya birincil deney kaydı değil, repo-içi envanter taramasıdır (VA-154).

---

## KÜNYE
- **Başlık:** VA-154 envanter taraması: VA-144 … VA-152 kayıt-boşluğu — her VA'nın dayandığı makale(ler), iddia ve kayıt-dosyası durumu
- **Yazarlar / yıl / dergi:** Envanter derleyen: VA-154 turu (repo-içi tarama, birincil yazar yok)
- **DOI / PMID:** Yok (envanter; dayanak PMID'ler VERİ tablosunda VA başına listelidir)
- **Tam metne erişildi mi:** evet (tur dosyaları + iddia-defteri + veri-aciklari repo-içi okundu; kayıt dosyası araması `02_LITERATUR/kayitlar` içinde yapıldı)
- **Supplement okundu mu:** hayır (uygulanamaz)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-154 turu (T318-L1)

## SINIFLANDIRMA
- **D kodu:** D0 (birincil veri üretmez; repo-içi muhasebe/envanter taraması — GUIDELINE §3.1)
- **E kodu:** E4 (repo metin kanıtı) · **Gerekçe:** kullanılan doz = yok ; insanda ölçülen aralık = yok ; oran = yok (doz uygulanamaz)
- **İlgili katman(lar):** L1/L2 (hipotalamik arkuat, tanisit, C4S PNN, primer silia — VA-144…152 kapsamı)
- **İlgili hipotez kartı/kartları:** H31, H36
- **Rakip model bağlantısı:** M-OBS (gözlem-envanter; model testi değil)

## TASARIM
- **Model sistemi:** Repo-içi metin taraması (insan/deney yok)
- **n:** toplam 9 VA (VA-144 … VA-152) ; grup başına uygulanamaz ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** Tek tarama (2026-11-04)
- **Maruziyet / müdahale:** Yok (arama önekleri: `VA-14[4-9]`, `VA-15[012]`; taranan yollar: `02_LITERATUR/iddia-defteri.md`, `02_LITERATUR/iddia-defteri-0501-1000.md`, `01_SORULAR/tur-*.md`, `02_LITERATUR/veri-aciklari.md`, `02_LITERATUR/kayitlar/*.md`)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** Yok (envanter)
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz / uygulanamaz / uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** Her VA (144…152) için: VA-numarası, konu-başlığı, ilişkili iddia-numaraları, ilişkili PMID(ler), kayıt-dosyası-durumu (var/yok/borç) + dosya-satır kanıtı
- **Ölçüm yöntemi:** `grep` (regex) + `read` (dosya-satır doğrulama); `glob` (kayitlar listesi)
- **Kayıt (registry) no ve protokol uyumu:** VA-154 (`veri-aciklari.md` satır 50: "VA-144 … VA-152 kayıtlarının bu dosyaya geriye dönük işlenmesi"); bu dosya VA-154 çıktısıdır

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (envanter)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş (___ °C) — uygulanamaz
- [ ] Işık döngüsü / beslenme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — uygulanamaz

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — uygulanamaz
- [ ] Serum tipi/konsantrasyonu ___ — uygulanamaz
- [ ] O₂ gerilimi ___ % — uygulanamaz
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — uygulanamaz
- [ ] Hücre hattı + pasaj no ___ — uygulanamaz
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Tarama kapsamı (VA-144…152 = 9 VA) | Beklenen kanonik ev: `veri-aciklari.md` §A | Gözlenen: §A VA-143'te bitiyor; VA-144…151 §A'da yok; VA-152 yalnız §C satır 130'da | 9 VA'dan 8'i §A'da eksik | — | — | `02_LITERATUR/veri-aciklari.md:14` (VA-143'te bitiyor kaydı §C değil §A bağlamı), `:50` (VA-154 borç tanımı), `:130` (VA-152 §C satırı) |
| Arama isabeti | `01_SORULAR` taraması | 49 isabet (VA-14x/15x) | — | — | — | grep `01_SORULAR` limit 200 → 49 eşleşme (tur-229…240) |
| Arama isabeti | `02_LITERATUR` taraması | 11 isabet | — | — | — | grep `02_LITERATUR` limit 200 → 11 eşleşme (`iddia-defteri.md:1308,1317,1323`; `veri-aciklari.md:50,130`; `DUZELTME-2026-10-25-KIMLIK-DENETIMI-T229-T237.md:114,123,124`) |
| Arama isabeti | `02_LITERATUR/kayitlar` taraması | 0 isabet (VA-14x/15x) + 0 isabet (çekirdek 7 PMID) | 9/9 VA kayıtsız | %100 kayıtsız | — | grep `kayitlar` `VA-14[4-9]\|VA-15[012]` → 0 dosya; grep `39294371\|37366315\|23520469\|38452767\|35985340\|33887197\|41651333` → 0 dosya |
| VA-144 | Konu: Hipotalamik Arkuat PNN ve Retinoid Doğrudan Ölçüm Açığı | İddia: 886, 887, 888, 889, 890 (açılış); 891, 892, 893, 894, 895 (kapanış gerekçesi) · PMID: 16836633, 37599827, 26527258, 28166221, 36266547 (düzeltme; dosyada 36280787 şerhli), 21368206, 25943740, 23520469, 16034410, 16775236 · Kayıt: yok / borç | — | — | — | `01_SORULAR/tur-229-vitamin-a-retinoik-asit-hipotalamus-bag-dokusu-ve-pnn.md:8` (ilgili 886-890), `:162` (VA-144 tanımı); `01_SORULAR/tur-230-retinoid-hypomap-rbp4-stra6-agrp-c4s-ve-arsb.md:8` (ilgili 886-890), `:17` (VA-144 kapanış sayacı), `:171` (VA-144 KAPANDI); `02_LITERATUR/iddia-defteri.md:1280-1284` (891: `PMID 28166221, 36266547` şerhi; 893: `PMID 25943740`; 894: `PMID 23520469`) |
| VA-145 | Konu: İn vivo fare DIO modelinde icv veya intranazal rekombinant ARSB'nin AgRP insülin duyarlılığı, gıda alımı ve kilo kaybı üzerindeki doğrudan etkinlik testi | İddia: 891, 892, 893, 894, 895 (zemin); 896, 897, 898, 899, 900 (güncelleme; özellikle 894, 900) · PMID: 23520469, 22289849 · Kayıt: yok / borç | — | — | — | `01_SORULAR/tur-230-retinoid-hypomap-rbp4-stra6-agrp-c4s-ve-arsb.md:172` (VA-145 açılışı); `01_SORULAR/tur-231-c4s-c6s-sulfasyon-kodu-arsb-sumf1-fenretinid-ve-vad.md:8` (ilgili 886-895), `:139` (VA-145 GÜNCELLENDİ: IV elendi, intranazal/tanycytic yöne kaydı); `02_LITERATUR/iddia-defteri.md:1283-1284` (894: `PMID 23520469`), `:1289` (900: `PMID 22289849, 23520469`) |
| VA-146 | Konu: Tanycyt bazal uzantılardaki STRA6'nın fenretinid / RBP4-ligand disruptörü ile in vivo blokajının tanycytic insülin transcytosis hızı ve BOS insülin kinetiğine etkisi | İddia: 896, 897, 898 (özellikle 898), 899, 900 (zemin); 901, 902, 903, 904, 905 (transcytosis; özellikle 901, 902) · PMID: 21368206, 16034410, 19826103, 34931084, 39047908 · Kayıt: yok / borç | — | — | — | `01_SORULAR/tur-231-c4s-c6s-sulfasyon-kodu-arsb-sumf1-fenretinid-ve-vad.md:140` (VA-146 açılışı); `01_SORULAR/tur-232-tanisit-transsitoz-ve-intranazal-iletim-stratejileri.md:8` (ilgili 891-900), `:137` (VA-145+146 entegrasyonu); `02_LITERATUR/iddia-defteri.md:1281` (892: `PMID 21368206`), `:1287` (898: `PMID 16034410, 19826103`), `:1290-1291` (901: `PMID 34931084`; 902: `PMID 39047908`) |
| VA-147 | Konu: İntranazal mukoadhezif nano-taşıyıcıyla (kitosan/PEG) stabilize rekombinant ARSB'nin DIO farede hipotalamik C4S matriks eritme hızı ve BOS insülin duyarlılığı açma etkinliği | İddia: 901, 902, 903, 904 (özellikle 904), 905 (özellikle 905) · PMID: 11992114, 15262337, 33506526, 28462595 · Kayıt: yok / borç | — | — | — | `01_SORULAR/tur-232-tanisit-transsitoz-ve-intranazal-iletim-stratejileri.md:138` (VA-147 açılışı); `01_SORULAR/tur-233-hipotalamik-primer-silia-mc4r-adcy3-ve-pnn-etkilesimi.md:8` (ilgili 901-905); `02_LITERATUR/iddia-defteri.md:1293-1294` (904: `PMID 11992114, 15262337`; 905: `PMID 33506526, 28462595`) |
| VA-148 | Konu: İntranazal rekombinant ARSB (matriks açıcı) × CILK1 inhibitörü (silia uzatıcı) kombinasyonunun DIO farede MC4R tokluk duyarlılığı ve BAT termojenezini sinerjik geri kazanımı | İddia: 906, 907, 908 (özellikle 908), 909, 910 (özellikle 910) · PMID: 38452767, 24797473, 34142063, 29311635, 29311637 · Kayıt: yok / borç | — | — | — | `01_SORULAR/tur-233-hipotalamik-primer-silia-mc4r-adcy3-ve-pnn-etkilesimi.md:139` (VA-148 açılışı); `01_SORULAR/tur-234-hipotalamik-uc-katmanli-kilit-ve-ayar-noktasi-biyofizigi.md:8` (ilgili VA-145…148); `02_LITERATUR/iddia-defteri.md:1297-1299` (908: `PMID 38452767`; 910: `PMID 34142063, 39294371`; 906: `PMID 29311635, 29311637`) |
| VA-149 | Konu: Hipotalamik Kilit Kırıcı Test Protokolü — intranazal Galsulfase × CILK1 inhibitörü sinerjisi ve eşzamanlılık şartı | İddia: 919 (kanonik) + destek 880, 893, 894, 900, 904, 905, 910, 911, 915 · PMID: 39294371, 38452767, 23520469, 32895577 · Kayıt: yok / borç | — | — | — | `01_SORULAR/tur-234-hipotalamik-uc-katmanli-kilit-ve-ayar-noktasi-biyofizigi.md:145` (VA-149 açılışı); `01_SORULAR/tur-235-hipotez-h36-h31-revizyonu-ve-cok-olcekli-kilit-sentezi.md:32` (§Ö4 VA-149), `:88` (Grup 5 kombine), `:111-113` (İddia 919 + PMID dörtlüsü); `02_LITERATUR/iddia-defteri.md:1308` (919 satırı + `39294371, 38452767, 23520469, 32895577` + ilişkili `880, 893, 894, 900, 904, 905, 910, 911, 915`) |
| VA-150 | Konu: RYGB/VSG sonrası set-point düşüşünün tanycyte bariyeri, C4S nöromatriksi ve primer silia boyu üzerindeki etkisi; cerrahi resetlemenin biyofiziksel kilit kırma mekanizması | İddia: 921, 922, 923, 924, 925 (tur-236 §3; özellikle 921, 924) · PMID: 28685029, 31201362, 33887197, 41486179, 41651333, 28988823, 38381398, 34016595, 38452767, 37814324, 42010688, 25238021 · Kayıt: yok / borç | — | — | — | `01_SORULAR/tur-235-hipotez-h36-h31-revizyonu-ve-cok-olcekli-kilit-sentezi.md:145` (VA-150 açılışı); `01_SORULAR/tur-236-bariatrik-cerrahi-hipotalamik-resetleme-ve-uc-katmanli-kilit-cozulmesi.md:8` (ilgili VA-149…150), `:160` (VA-150 kapatıldı); `02_LITERATUR/iddia-defteri.md:1310-1314` (921: `28685029, 31201362`; 922: `33887197, 41486179`; 923: `41651333, 28988823`; 924: `38381398, 34016595, 38452767, 31201362`; 925: `37814324, 42010688, 25238021`) |
| VA-151 | Konu: Üçlü ko-agonistlerin (Retatrutide) cerrahinin safra asidi/TGR5 ve FGF19 hipotalamik yolaklarını taklit etme derecesi / eksik bıraktığı eksenler | İddia: 928 (kanonik) + destek 921, 922, 923, 924, 926 · PMID: 35985340, 33887197, 41651333, 28988823 · Kayıt: yok / borç | — | — | — | `01_SORULAR/tur-236-bariatrik-cerrahi-hipotalamik-resetleme-ve-uc-katmanli-kilit-cozulmesi.md:161` (VA-151 açılışı); `01_SORULAR/tur-237-uclu-ko-agonizm-retatrutide-vs-bariatrik-resetleme-ve-rebound-biyofizigi.md:8` (ilgili VA-149…151), `:69-77` (§2.3 VA-151 ayrışması), `:118-124` (İddia 928 + PMID dörtlüsü), `:160` (VA-151 kapatıldı); `02_LITERATUR/iddia-defteri.md:1317` (928 satırı + `35985340, 33887197, 41651333, 28988823` + ilişkili `921, 922, 923, 924, 926`) |
| VA-152 | Konu: İnkretin (Retatrutide/Tirzepatide) + eşzamanlı intranazal Galsulfase (ARSB) ile C4S desülfasyonu; ilaç kesilmesi sonrası rebound önleme ve kalıcı ayar noktası | İddia: 934 (kanonik; `iddia-defteri.md:1323`) = tur-239 §3'teki beş "936" bloğundan üçüncüsü (`tur-239.md:120-126`) + destek 880, 881, 911, 912, 919, 924, 926, 929 · PMID: 39294371, 37366315, 23520469 (+ `veri-aciklari.md:130` ek: 42076135) · Kayıt: yok / borç (kanonik §C satırı var, `kayitlar/*.md` yok) | — | — | — | `01_SORULAR/tur-237-uclu-ko-agonizm-retatrutide-vs-bariatrik-resetleme-ve-rebound-biyofizigi.md:161` (VA-152 açılışı); `01_SORULAR/tur-239-farmakoterapi-matriks-desulfasyonu-kombinasyonu-ve-rebound-frenleme.md:67-79` (§2.3 tasarım), `:120-126` (VA-152 içerikli "936" bloğu + `39294371, 37366315, 23520469`), `:162` (VA-152 kapatıldı); `02_LITERATUR/iddia-defteri.md:1323` (934 satırı + `39294371, 37366315, 23520469` + ilişkili `880, 881, 911, 912, 919, 924, 926, 929`); `02_LITERATUR/veri-aciklari.md:130` (VA-152 §C + `39294371, 37366315, 23520469, 42076135`) |

- **Dağılım ölçüsü:** uygulanamaz (envanter; SEM/SD çevrimi yok)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) 9 VA hedeflendi, 9 VA tur dosyalarında tanımlı bulundu, 0 VA tur-dışı yalnız bırakıldı
- **Doz–yanıt (K4):** uygulanamaz
- **Zaman seyri:** tek kesit tarama (2026-11-04)
- **Etki büyüklüğü (standardize):** uygulanamaz
- **Dropout / kayıp veri:** %0 (9/9 VA'ya tur-satır kanıtı üretildi; sayı uydurulmadı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Yok (yalnızca metin-satır kanıtı kullanıldı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 9/9 VA (VA-144…152) tur dosyalarında açık tanımla mevcuttur; hiçbiri "kayıp-arşiv adayı" değildir. Kanonik iddia karşılığı 9/9 VA için tur §3'te vardır (144: 886-895; 145: 894/900; 146: 892/898/901/902; 147: 904/905; 148: 906-910; 149: 919; 150: 921-925; 151: 928; 152: 934). `iddia-defteri.md` satır-kanıtı 9/9 için değil, 6/9 VA için doğrudan satır verir (144: 1280-1284; 145: 1283-1284+1289; 146: 1281+1287+1290-1291; 147: 1293-1294; 148: 1295-1299; 149/151/152: 1308/1317/1323); 150'nin kanonik karşılığı tur-236 §3 + defter 1310-1314 ile kapatılır. `veri-aciklari.md` §A'da VA-144…151 yoktur (borç VA-154'ün konusudur); VA-152 yalnız §C satır 130'da kapanan olarak yer alır. `kayitlar/*.md` içinde 9/9 VA için kayıt dosyası yoktur (grep 0/0).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Tur-tanımı varlığı ≠ `kayitlar/` kaydı varlığı; VA-149/151/152'nin "kanıtlı" statüsü, intranazal ARSB/CILK1i/Retatrutide-ARSB kombinasyonlarının in vivo test edildiği anlamına gelmez (tur metinleri "tasarım/protokol/rasyonel" olarak etiketler; VA-145/147/148/149/152 açıkça "henüz test edilmedi / tasarlanmalı" der).
- **Nedensellik etiketi (K6):** KORELE (envanter eşleşmesi; nedensellik iddiası yok) · **Gerekçe:** Eşleşme yalnızca metin-birlikteliktir (aynı tur/iddia bloğunda geçme), deneysel manipülasyon içermez.
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** Yok (envanter; çeviri mesafesi VA başına tur K5 notlarındadır, buraya taşınmadı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Bu dosya birincil makale değildir; "yazar cümleleri" yerine tur dosyalarındaki VA tanım cümleleri aynen alınmıştır: VA-144 (tur-229:162) "Retinoik asidin kortekste PNN olgunlaşmasını baskıladığı kanıtlıdır; ancak arkuat çekirdekteki AgRP C4S PNN yoğunluğunun lokal RA eksikliği veya agonistleri ile in vivo nasıl değiştiği henüz doğrudan ölçülmemiştir (çıkarım)"; VA-145 (tur-230:172) "in vivo fare DIO modelinde icv veya intranazal rekombinant ARSB uygulamasının AgRP insülin duyarlılığı, gıda alımı ve kilo kaybı üzerindeki doğrudan etkinlik testi literatürde henüz yapılmamıştır"; VA-146 (tur-231:140) "STRA6 blokajının tanycytic insülin transcytosis hızı ve BOS insülin kinetiğini nasıl etkilediği doğrudan ölçülmelidir"; VA-147 (tur-232:138) "mukoadhezif ARSB'nin C4S matriksini eritme hızı ve BOS insülin duyarlılığını açma etkinliği henüz test edilmemiştir"; VA-148 (tur-233:139) "ARSB × CILK1i kombinasyonunun MC4R tokluk ve BAT termojenezini sinerjik geri kazanımı henüz test edilmemiştir"; VA-149 (tur-235:111-112) "matriks eritilmeden silia uzatıcılar zırhı aşamaz; silia uzatılmadan matriks eritimi eksitatör risk üretir; eşzamanlılık şarttır"; VA-150 (tur-236 §3) "cerrahi bariyer × matriks × silia kilidini eşzamanlı gevşetir"; VA-151 (tur-237:118-119) "Retatrutide cerrahi büyüklüğü yakalar fakat TGR5 ve FGF19 eksenlerinden yoksundur"; VA-152 (tur-239:120-121) "inkretin + intranazal ARSB post-tedavi %70 rebound'u durdurur".
- **Veriyle uyumlu mu:** evet (VA tanım cümleleri yukarıdaki dosya-satır kaynaklarıyla birebir uyumlu; yorum katılmadı) · **Fark nerede:** Yok (envanter; yazar-veri ayrımı tur dosyalarının kendi K5/çıkarım etiketlerine bırakıldı)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Tur-239 §3'te beş ayrı blok sehven aynı numarayla etiketlidir (beşi de "İddia 936": satır 104, 112, 120, 128, 136); VA-152 içeriği üçüncü bloktur (satır 120-126) ve `iddia-defteri.md:1323` içinde 934 olarak kanoniktir — numaralama çakışması envanterde korunmuş, düzeltilmemiştir. (2) İddia 889/627 PMID kimlik borçları (VA-153) VA-144 zeminini etkiler: `DUZELTME-2026-10-25-KIMLIK-DENETIMI-T229-T237.md:34-39,58` ve `veri-aciklari.md:49` (Flannery/Bluteau/Kashiwagi kimlikleri + `PMID 10562534, 11440656, 15280384` ilgisiz; `PMID 12594514` maya genomiği). (3) HypoMap PMID yazımında `36280787` → `36266547` düzeltmesi (`iddia-defteri.md:1280` şerhi) VA-144/146 PMID listesine yansıtıldı.
- **İstatistik sorunları:** Yok (istatistiksel çıkarım yapılmadı; çoklu karşılaştırma, n<5, alt grup yok)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Yok (envanter; tur dosyalarında beyan yok)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var ___ ; etki büyüklüğü tekrarda ___ (uygulanamaz; tekrar komutu: `VA-14[4-9]` ve `VA-15[012]` önekleriyle yukarıdaki beş yolda grep + satır okuma)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (envanter; iddia üretmez) Dayanak iddia satırları: 886-890 (tur-229), 891-895 (tur-230; defter satır 1280-1284), 896-900 (tur-231; defter satır 1285-1289), 901-905 (tur-232; defter satır 1290-1294), 906-910 (tur-233; defter satır 1295-1299), 911-915 (tur-234; defter satır 1300-1304), 916-920 (tur-235; defter satır 1305-1309), 921-925 (tur-236; defter satır 1310-1314), 926-930 (tur-237; defter satır 1315-1318), 934 (defter satır 1323) / tur-239 üçüncü "936" bloğu (satır 120-126)
- **Bu çalışmanın zayıflattığı iddia(lar):** Yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Yok (yeni makale önerilmedi; VA-155 sonrası tur-240'a devir: `01_SORULAR/tur-239-farmakoterapi-matriks-desulfasyonu-kombinasyonu-ve-rebound-frenleme.md:163`)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı) VA-154 (`veri-aciklari.md:50`); VA-153 kimlik borcu (`veri-aciklari.md:49`); VA-155 (`veri-aciklari.md:51`); VA-144…151'in §A'ya satır olarak işlenmesi borcu bu envanterle belgelenir, §A yazımı yapılmadı
