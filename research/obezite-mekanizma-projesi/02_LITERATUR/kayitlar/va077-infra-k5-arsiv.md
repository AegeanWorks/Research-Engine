# ÇALIŞMA KAYDI — VA-77-infra K5 adversarial: arşiv-derleme-YAPILAMAZ (00_ARSIV-yasağı + tek-arşiv-YOK + T361-düzeltmesi, Fig/disk düzeyi)

> Kural K1: VERİ bölümü disk-sayılarıyla dolduruldu (ham + ayıklanmış çift-rapor; substring artefaktı etiketli).
> T404 VA-77-infra K5 (adversarial): arşiv-derleme-YAPILAMAZ-karşıtı — 00_ARSIV-yazma-yasağı + tek-arşiv-YOK + T361-düzeltmesi Figür/disk düzeyinde tarandı.
> Aleyhte-veri (bu turda LEHTE) dolu. Ledger/Z/sentez yazılmadı; chunk/INDEX/peer/trap dokunulmadı; 00_ARSIV'e-YAZMA-YOK (sadece-okuma).

---

## KÜNYE
- **Başlık:** VA-77 vagal-kaynak arşiv-derlemesi neden YAPILAMAZ: 00_ARSIV yazma-yasağı + tek-arşiv-YOK + T361/1423→1428 düzeltmesinin Fig/disk-düzeyi doğrulaması
- **Yazarlar / yıl / dergi:** repo-disk-gözlemi (literatür-yok; infra-turu) / 2026
- **DOI / PMID:** yok (disk-taraması; D9/E4)
- **Tam metne erişildi mi:** evet (disk: 00_ARSIV 40 dosya listelendi + içerik Select-String ile tarandı; kayitlar/gozlemler/betik tam-dizin tarandı) / hayır (literatür Fig yok → bu kayıt nedensel iddia üretmez)
- **Supplement okundu mu:** yok (uygulanmaz)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T404 VA-77-infra K5 adversarial
- **Arama izi:** `Select-String -Path 00_ARSIV/*.md + KARANTINA/*.md + TUZAK/* + kayitlar/*.md + gozlemler/*.md + 01_SORULAR/*.md + 08_ARACLAR/*.{py,ps1} + 07_ANALIZ/betik/*.py — vagal|vagus|nodoz|NTS|DMV` (case-insensitive; 2026-11-06 damgalı)

## SINIFLANDIRMA
- **D kodu:** D9 (repo-durum-gözlemi; literatür-yok)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = yok (gözlem; müdahale yok) ; insanda ölçülen aralık = yok ; oran = hesaplanamaz
- **İlgili katman(lar):** L9 (gözlem / arşiv-durumu)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar; ledger-yasak)
- **Rakip model bağlantısı:** yok (sentez-yasak; rakip-model hükmü YOK)

## TASARIM
- **Model sistemi:** infra-disk-gözlemi + Fig/disk-düzeyi metin taraması; evren T361/T363 çıpalarındaki evrenle sınırlı (yeniden-okuma-YOK, yeniden-sayım VAR — aynı Fig'e ikinci sayı yok, yalnızca dosya/satır sayımı)
- **n:** 00_ARSIV recursive toplam 40 dosya (kök 10 + KARANTINA 26 + TUZAK 4) ; kayitlar taranan ~729 dosya ; gözlemler taranan tüm *.md ; betik 08_ARACLAR + 07_ANALIZ/betik tam-küme ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-nokta disk-taraması (2026-11-06)
- **Maruziyet / müdahale:** yok (gözlem; 00_ARSIV'e yazma-denemesi YOK — yasak testi yapılmadı, kural okundu)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (kayıt-dışı infra; sham-notu uygulanmaz)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (uygulanmaz)
- **Birincil sonlanım (önceden belirlenmiş):** tek-vagal-arşiv-dosyası VAR/YOK (filename) + derleme-yazılabilir-yer VAR/YOK (yasak)
- **Ölçüm yöntemi:** Get-ChildItem filename sayımı + Select-String satır/dosya sayımı (ham + ayıklanmış)
- **Kayıt (registry) no ve protokol uyumu:** yok (infra-turu; K9 değerlendirilemez)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanmaz (disk-taraması).
Hücre çalışması ise (§3.4): uygulanmaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| 00_ARSIV tek-vagal-arşiv-dosyası (filename: *vag*\|*va77*\|*va-77*) | beklenen ≥1 dosya | gözlenen 0 dosya | −1 | −%100 | — | Get-ChildItem 00_ARSIV -Recurse -File, 40 dosyada 0 eşleşme (2026-11-06) |
| 00_ARSIV kök içerik vagal\|vagus satırı (ham) | — | 55 satır | — | — | — | Select-String 00_ARSIV/*.md (DURUM-KAYDI 2 + iddia-tur-özetleri ~50 + INDEX-kronoloji ~çok + README 2) |
| KARANTINA içerik vagal-sinyali (ham → ayıklanmış) | ham 16 satır | true-vagal 2 satır (tur-165, IFN-α/vagal-ALA 2 satır) | artefakt 14 satır | artefakt %87.5 | — | Select-String KARANTINA/*.md; artefakt = "nutrients/supplements" içinde geçen "nts" substringi (NTS-pattern yalancı-pozitifi) |
| TUZAK içerik true-vagal satırı | — | 0 satır | 0 | — | — | Select-String TUZAK/*; ham hitler yalnızca "nts"-substring (supplement/nutrient), true-vagal YOK |
| kayitlar distinct vagal\|vagus dosyası | T363-baseline 5 dosya | şimdi 17 dosya | +12 dosya | +%240 | — | dosya-listesi: 2026-s01-09-L1 + tur-27 (2 satır) + va150-T321-P1 + va086-insan-kayit + va086-k5-vagotomi + va086-kaynak-tarama + va086-nts-dmv + va086-k5c-tavan + va066b-k5c-tavan + va086-k5b + va160-barak-taslak + va195-cozum2/3/4+uniform (4) + va77-kayit-taramasi + va77-k5b-emsal |
| gozlemler distinct vagal\|hepatovagal\|DMV\|NTS dosyası | T363-baseline 5 dosya | şimdi 8 dosya | +3 dosya | +%60 | — | dosya-listesi: G00 + G06 + G10 + G12 + G16 + G17 + G18 + G19 (G17/G18/G19 hepatovagal-DMV-NTS-Friedman-Langhans çekirdeği) |
| betik/kök mekanizma-kodu vagal sinyali | — | 0 (08_ARACLAR *.py/*.ps1 = 0; 07_ANALIZ/betik/*.py = 0) | 0 | — | — | Select-String betik-tam-küme; 02_LITERATUR-kök hitleri yalnızca ledger (iddia-defteri) — mekanizma-kodu DEĞİL |
| T361/1423 → T363/1428 düzeltmesi | 1423 "vagal-kayıt-YOK" (YANLIŞ) | 1428 "kayıt-DAĞINIK-VAR + arşiv-YOK" (DOĞRU) + 1429 "düzeltme-geçerli" | hüküm tersine döndü | — | — | tur-361 §5.1 (K5b) vs tur-363 §5.1-5.2 + iddia-1423/1428/1429 satırları |

- **Dağılım ölçüsü:** tam-sayım (örnekleme yok; SEM/SD uygulanmaz)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Baz = T363-baseline (kayitlar-5 + gozlemler-5 + dizin-düzeyi-00_ARSIV); bu tur mutlak-baz = 40 dosya-00_ARSIV + 17-kayit + 8-gozlem + 0-betik; dağınık-büyüme mutlak +12/+3 dosya ile kapanır
- **Doz–yanıt (K4):** yok (gözlem; doz-seviyesi yok)
- **Zaman seyri:** tek-nokta (2026-11-06); T361 (2026-11-04) → T363 (2026-11-04) → T404 (2026-11-06) kronolojisi
- **Etki büyüklüğü (standardize):** hesaplanamaz (sayım-verisi; Cohen-d uygulanmaz)
- **Dropout / kayıp veri:** yok (taranmayan dizin yok; ilk-20-dışı-2341-hit borcu bu turun kapsamı DEĞİL — T402-VA86 taramasının borcu, buraya taşınmadı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** 01_SORULAR distinct-vagal 51 dosya (arka-plan; arşiv-yeri sayılmaz, tablo-dışı bağlam); 00_ARSIV-kök 55-satırın dosya-kırılımı tool-çıktı dosyasında (ham-liste, bu kayda taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Üç bağımsız kilit birlikte kapanır: (i) 00_ARSIV'e derleme YAZILAMAZ — Kural 7 + tur-361 §8 + tur-363 §8 yazma-yasağı (sadece-okuma) + README-ARSIV-01 "silinmez, birebir korunur"; (ii) tek-vagal-arşiv-dosyası YOK — 40 dosyada filename-eşleşme 0, içerik-hitler dağınık-arsiv-artığı (kök-55 + KARANTINA-true-2 + TUZAK-0); (iii) T361/1423 "kayıt-YOK" hükmü YANLIŞ — bu tur + T363 Fig/disk-düzeyinde çürütüldü (kayitlar-17 + gozlemler-8 dağınık-VAR). Sonuç: arşiv-derleme-YAPILAMAZ (yasak + yok + düzeltme üçlüsü).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) Dağınık-17+8 vagal-eşleşme vagal-akomodasyon kanıtı DEĞİLDİR (T363-düzeltmesi + va086-k5c-tavan-T1: dağınık-kayıt = akomodasyon-kanıtı-DEĞİL; VA-86 D3/E3-tavanı sürer). (ii) 00_ARSIV-kökteki 55 vagal-satır "arşiv-VAR" demek değildir (arşiv-artığı metin + INDEX-kronoloji alıntıları; tek-dosya-derlemesi YOK). (iii) KARANTINA-ham-16 "16-vagal-kanıt" demek değildir (14'ü nutrients/supplements-"nts" substring artefaktı; Fig-düzey ayıklama şart — bu turdaki tuzak). (iv) Betik-sıfırı (0/0) "mekanizma-yok" demek değildir (arama-kapsam beyanı; mekanizma-hükmü bu turda YOK).
- **Nedensellik etiketi (K6):** KORELE (açık-borç: arşiv-YOK) · **Gerekçe:** disk-gözlemi nedensel-D/E vermez (D9/E4-sabit); derleme-yasağı + tek-arşiv-yokluğu gözlenen-durum, mekanizma-değil
- **Ters nedensellik kontrolü (K7):** uygulanamaz (infra-turu; zaman-önceliği lezyon→sonlanım yok)
- **İnsana çeviri mesafesi:** yok (literatür-köprüsü bu kayıtta kurulmadı; VA-86-insan-REE-borcu VA-110'a aittir, buraya taşınmadı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** yok (tarama-kaydı; yazar-cümlesi yok)
- **Veriyle uyumlu mu:** değerlendirilemez · **Fark nerede:** yazar-iddiası katmanı bu turda boş bırakıldı (K5 adversarial: yazar-yok, disk-var)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (i) 00_ARSIV-içerik taraması Select-String satır-düzeyinde (Fig-görsel okuma yok; Fig/disk burada = dosya-içi-metin-düzeyi); (ii) NTS-pattern substring-tuzağı (nutrients/supplements) ham-sayıyı şişirir — ayıklama bu kayıtta elle yapıldı, otomasyon YOK; (iii) kayitlar-toplamı ~729 dosyada distinct-17 sayımı pattern'e bağımlı (VN/vn kısaltması taranmadı); (iv) 01_SORULAR-51 distinct arşiv-yeri sayılmaz ama kapsam-tablosunda durur (şişirme-riski).
- **İstatistik sorunlar:** çoklu-tarama düzeltmesi yok (tek-tur sayımı); n<5 kuralı uygulanmaz (dosya-sayımı); p/CI yok (tam-sayım); Fig-ara-değer taşınmadı (uç-sayımlar yalnızca dosya/satır).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** yok (infra-turu).
- **Tekrarlanabilirlik (K10):** komut-dizeleri bu kayıtta (KÜNYE-arama-izi); bağımsız tekrar bu turda yapılmadı (borç: tek-komut-rerun).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** ledger-yasak — yazılmadı (ana oturum atar)
- **Bu çalışmanın zayıflattığı iddia(lar):** ledger-yasak — yazılmadı (ana oturum atar)
- **Aleyhte-veri notu (bu turda LEHTE — K5 adversarial, dolu):** En-güçlü-derleme-lehine sinyaller bile YAPILAMAZ'ı deviremez: (a) 00_ARSIV-kök 55 vagal-satır (en-yüksek ham-sinyal) → dosya-adı 0 + TUZAK-0 + KARANTINA-true-2 ile birlikte okunur: arşiv-artığı, derleme-değil. (b) kayitlar-17 + gozlemler-8 dağınık-VAR (T363'e göre +12/+3 büyüme) → derleme-lehine en-güçlü aday, ama dağınık≠akomodasyon (va086-k5c-tavan-T1 + tur-216 §6: 836 "ilgilidir ama akomodasyonu göstermez") → VA-86 D3/E3-tavanı korunur, VA-77 arşiv-borcu AÇIK-kalır. (c) 01_SORULAR-51 vagal-dosya (en-geniş ham-havuz) → soru-bağlamı, arşiv-yeri-değil (Arşiv-bulgu tanımı: yol + dosya-adı + satır; 51 dosyanın hiçbiri tek-arşiv-değil). Üçü birlikte "derleme-YAPILIR" aleyhte-tezini tüketir: yasak (yazılamaz) + yok (tek-dosya-yok) + düzeltme (YOK→DAĞINIK, akomodasyon-değil).
- **Sham-karşılaştırma özeti:** uygulanmaz (infra-turu; sham-notu bu kaydın kilidi DEĞİL — kilit 00_ARSIV-yasağıdır).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (literatür-swarm-YOK; Fig-literatür borcu T402-VA86 kaydındadır, buraya taşınmadı).
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı ana oturum işler) 00_ARSIV-dışı tek-vagal-derleme yeri HÂLÂ AÇIK (T363-revival: 00_ARSIV-dışı-yerde derleme; bu tur derleme-YAPMADI, yalnızca YAPILAMAZ'ı Fig/disk-düzeyinde kapattı).
