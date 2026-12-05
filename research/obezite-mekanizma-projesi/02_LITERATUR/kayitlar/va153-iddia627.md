# VA-153 T440 — İddia 627 (12594514 yerine-geçecek kaynak araması)

> **Tur:** VA-153 · **Kod:** T440 · **Hedef:** iddia 627'nin `~~PMID 12594514~~` yerine geçecek GERÇEK kaynağı (Europe PMC)
> **Bağlam kaynağı (yalnızca):** `02_LITERATUR/iddia-defteri.md:943` (satır 627 tam metni) + `02_LITERATUR/iddia-defteri-0501-1000.md:173` (aynı satır) + `01_SORULAR/tur-123-pomc-4hne-hasar-esigi-ucp2-vs-hsp70-lizozomal-olum.md §2a` (tur bağlamı) + `02_LITERATUR/kayitlar/2026-va153-T318-K5-pmid-karsi.md BLOK 1` + `02_LITERATUR/kayitlar/2026-va153-T322-K5-tutarlilik-savunmasi.md BLOK 1` (kapsam-dışı not + savunma-hüküm devralındı, yeniden-okuma YOK)
> **Yöntem:** Europe PMC REST `search?query=...&format=json&resultType=core`, her sorgu tek tek, hitCount kayıtlı. Bu kayıtta **tam metin açılmadı** (yalnızca Europe PMC core kaydı görüldü) → kayıt **taslak**, iddia üretmez (şablon K1). **Abstract'tan hüküm YOK** (kural).
> **Kayıt tarihi / kaydeden:** 2026-11-06 / T440 VA-153 turu

## İDDİA 627 BAĞLAMI (defter + tur, yeniden-okuma YOK)

- **Defter satırı 627 (kanonik metin, `iddia-defteri.md:943`):** "4-HNE KONSANTRASYONU İKİ AYRI BİYOFİZİKSEL REJİM GÖSTERİR: 0.1-3 µM İŞLEVSEL UCP2 SİNYALİ VS >10 µM LİZOZOMAL HASAR. 4-HNE fizyolojik derişimlerde (0.1-3 µM) mitokondriyal UCP2 proton kaçağını uyararak ATP üretimini hafifçe düşürür; açılan K-ATP kanalları POMC nöronunu hiperpolarize edip tokluk ateşlemesini geçici/işlevsel olarak susturur (akı kesilince geri döner). Patolojik eşikte (>10 µM) ise 4-HNE bir alkilleyici toksine dönüşerek lizozomal membranı koruyan Hsp70.1 şaperonunun kritik lizin ve histidin kalıntılarını kovalent olarak karbonilleştirir" · L1/L2 · **D1/E2** (izole mitokondri biyofiziği + nöronal hücre kültürü) · necessary (konsantrasyon eşiği) · statü: **kanıtlı**.
- **Defter source hücresi:** `~~[PMID 12594514]~~` (⛔ KİMLİK ŞERHİ 2026-10-25/931: 12594514 = Langkjaer 2003 maya genom duplikasyonu — ilgisiz; gerçek kaynak belirlenemedi → VA-153; K12d gereği tavan D3/E3) + `~~[PMID 17728753]~~ → ✅ [PMID 17728716]` (komşu-PMID düzeltmesi, Parton LE 2007 Nature) + `[T123 §2]` tur-bağı.
- **Tur bağlamı (T123 §2a):** "4-HNE, mitokondri iç zarında bulunan UCP2 üzerindeki spesifik kalıntılara bağlanarak proton sızıntısını aktive eder (Echtay et al. *Nature* 2003, PMID 12594514; Diano et al. 2011)" + K-ATP/POMC çıktısı Parton 2007'ye bağlı. Yani tur, 4-HNE→UCP2 halkasını **Echtay + Diano** ile, UCP2→K-ATP→POMC halkasını **Parton 2007** ile kurar.
- **Devralınan hükümler (yeniden-okuma YOK, T318 + T322):** 12594514 = maya genomiği, iddia ile 0/7 uyumsuz (T318 BLOK 1, hitCount=1); 17728716 = Parton 2007, aşağı-akımı taşır AMA 4-HNE yukarı-akımını içermez; T123'ün Echtay çağrısı AYNI yanlış PMID ile verildiği için bağımsız kurtarıcı değil; Diano 2011 defter source sütununda YOK (K12d kimliği değil); savunma BAŞARISIZ → 627 mevcut D1/E2 ile K12d-uyumsuz (T322 BLOK 1). Bu T440 kaydının işi: struck `12594514` yerine geçecek **gerçek 4-HNE-UCP kaynağını** Europe PMC'de yazar+konu+yıl eksenli aramak.

---

## KÜNYE (birincil aday: Echtay 2003 EMBO J — 12594514 yerine-geçecek kaynak)

- **Başlık:** A signalling role for 4-hydroxy-2-nonenal in regulation of mitochondrial uncoupling.
- **Yazarlar / yıl / dergi:** Echtay KS, Esteves TC, Pakay JL, Jekabsons MB, Lambert AJ, Portero-Otin M, Pamplona R, Vidal-Puig AJ, Wang S, Roebuck SJ, Brand MD. / 2003 / EMBO J (22(16), 2003 Aug).
- **DOI / PMID:** DOI 10.1093/emboj/cdg412 / **PMID 12912909** (Europe PMC `id:12912909`, `source:MED`, `inEPMC:Y`, `inPMC:Y`, `pmcid:PMC175801`).
- **Tam metne erişildi mi:** hayır (bu turda tam metin açılmadı; yalnızca Europe PMC core kaydı görüldü → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T440 VA-153

## SINIFLANDIRMA (defter beyanı taşınmadı — aday kimliğin derecesi bu turda VERİLMEDİ)

- **D kodu:** bu turda verilmedi (tam metin + doz gerçekçiliği görülmedi; sayı uydurulmadı) — GUIDELINE §3.1
- **E kodu:** bu turda verilmedi · **Gerekçe:** kullanılan doz = ___ (bilinmiyor — Fig/tam-metin borcu) ; insanda ölçülen aralık = ___ ; oran = hesaplanamaz
- **İlgili katman(lar):** L1/L2 (iddia 627'nin katmanı; aday kimliğin bağımsız katman doğrulaması bu turda YOK)
- **İlgili hipotez kartı/kartları:** Tur-123 Ö1/Ö2 (UCP2-K-ATP vs Hsp70.1-LMP) — bağlam atfı, doğrulama DEĞİL
- **Rakip model bağlantısı:** Yok

## TASARIM (bu turda görülmedi — tur/defter beyanı atfı, sayı YOK)

- **Model sistemi:** Europe PMC core başlığı: mitokondriyal uncoupling (UCP1/UCP2/UCP3 + ANT) + 4-hidroksi-2-nonenal; detay (tür / hücre tipi / insan popülasyonu) bu turda görülmedi — tam-metin borcu.
- **n:** toplam ___ ; grup başına ___ ; **biyolojik replikat** ___ / teknik replikat ___ ← *core kayıtta n yok; sayı uydurulmadı — Fig-borcu*
- **Süre:** ___ ← *bilinmiyor*
- **Maruziyet / müdahale:** 4-HNE (aday başlık düzeyinde); doz, uygulama yolu, sıklık bu turda görülmedi — tam-metin borcu. **İddia 627'nin eşik sayıları (0.1-3 µM vs >10 µM) bu core kayıtta doğrulanmadı.**
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** bu turda görülmedi
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __ ← *bilinmiyor*
- **Birincil sonlanım (önceden belirlenmiş):** bu turda görülmedi (core kayıtta registry/birincil sonlanım alanı yok)
- **Ölçüm yöntemi:** başlık düzeyi: uncoupling; GDP/carboxyatractylate duyarlılığı, KO/yabancı-ekspresyon gibi detaylar abstract/core ötesinde bu turda görülmedi — tam-metin borcu
- **Kayıt (registry) no ve protokol uyumu:** yok (K9 uygulanamaz — preklinik; registry bu turda görülmedi)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — bilinmiyor (bu turda bakılmadı)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — bilinmiyor
- [ ] Sükroz/nişasta eşlenmiş — bilinmiyor
- [ ] Termonötralite belirtilmiş (___ °C) — bilinmiyor
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — bilinmiyor
- [ ] Barındırma (tekli/çoklu) belirtilmiş — bilinmiyor
- [ ] Her iki cinsiyet — bilinmiyor

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — bilinmiyor
- [ ] Serum tipi/konsantrasyonu ___ — bilinmiyor
- [ ] O₂ gerilimi ___ % — bilinmiyor
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — bilinmiyor
- [ ] Hücre hattı + pasaj no ___ — bilinmiyor
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — bu turda görülmedi (tam-metin borcu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| 4-HNE→UCP proton kaçağı (doz–yanıt, 0.1-3 µM vs >10 µM) | — (bu turda görülmedi) | — (bu turda görülmedi) | — | — | — | — (tam-metin borcu; core kayıtta sayı yok, sayı uydurulmadı) |
| POMC K-ATP → hiperpolarizasyon (bu adayda) | — | — | — | — | — | — (bu aday POMC elektrofizyolojisi içermez — başlık düzeyi; detay tam-metin borcu) |
| Hsp70.1 karbonilasyonu (bu adayda) | — | — | — | — | — | — (bu aday Hsp70.1 içermez — başlık düzeyi) |

- **Dağılım ölçüsü:** belirtilmemiş (core kayıtta SD/SEM/IQR yok)
- **Baz değer (baseline) ve mutlak ölçek:** yok (K8 — bu turda bakılmadı)
- **Doz–yanıt (K4):** kaç doz seviyesi ___ ; monotonik mi ___ ; eğrinin şekli ___ ← *yok; iddia 627'nin 0.1-3 vs >10 eşiği bu core kayıtta doğrulanmadı — tam-metin borcu*
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü ___ ← *yok*
- **Etki büyüklüğü (standardize):** hesaplanamaz (veri görülmedi)
- **Dropout / kayıp veri:** ___ % ; nasıl ele alınmış ___ ← *bildirilmedi*
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** Europe PMC kimlik düzeyinde şunu gösterir: tur metnindeki "Echtay et al. *Nature* 2003, PMID 12594514" çağrısı **künye-kaymasıdır**. `EXT_ID:12594514` tek sonuçla maya genomiği makalesine çözümlenir (hitCount=1, T318 ile tutarlı). Aynı yazarın (Echtay KS) 4-HNE-UCP başlıklı GERÇEK makalesi **`PMID 12912909`, *EMBO J* 2003**'tür ("A signalling role for 4-hydroxy-2-nonenal in regulation of mitochondrial uncoupling", inPMC:Y, PMC175801). Yazar+konu eksenli arama (`AUTH:"Echtay KS" AND TITLE:hydroxy-2-nonenal`, hitCount=2) bu kimliği ikinci kez doğrular. Bu aday, iddia 627'nin **yukarı-akım yarısını** (4-HNE → UCP uncoupling) başlık düzeyinde karşılar; aşağı-akım yarısı (UCP2→K-ATP→POMC) kalan-geçerli `PMID 17728716` (Parton 2007, hitCount=1) ile başlık düzeyinde tamamlanır. **Ama eşik sayıları (0.1-3 µM vs >10 µM) + POMC + Hsp70.1 üçlüsünün TEK kimlikte birleştiği bu turda GÖSTERİLMEDİ** (tam metin açılmadı; abstract-hüküm yasak).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (1) "12912909 bulundu → 627'nin D1/E2'si kurtuldu" OKUMASI YANLIŞTIR — bulunan SADECE çözümlenebilir İLGİLİ kimliktir; doz–yanıt, POMC elektrofizyolojisi ve Hsp70.1 kolu tam-metin borcudur; abstract'tan eşik-sayı hükmü VERİLMEDİ. (2) "Tur *Nature* 2003 yazdı → aday da *Nature* 2003 olmalı" OKUMASI YANLIŞTIR — Echtay'ın *Nature* makalesi 2002'dir (`PMID 11780125`, "Superoxide activates mitochondrial uncoupling proteins", DOI 10.1038/415096a, süperoksit-UCP, 4-HNE DEĞİL); 4-HNE makalesi *EMBO J* 2003'tür. Tur ikisini birleştirmiş görünür. (3) "Diano 2011 defterde yok → ilgisizdir" OKUMASI YANLIŞTIR — Diano adayı (`PMID 21873987`, *Nat Med* 2011, "Peroxisome proliferation-associated control of ROS sets melanocortin tone...", inPMC:Y PMC3388795) tur-bağı olarak mevcuttur ama K12d kimliği DEĞİLDİR (defter source sütununa yazılmamış); tam-metin borcu ayrıca durur.
- **Nedensellik etiketi (K6):** bu turda etiketlenmedi (kimlik arama turu; tam metin yok) · **Gerekçe:** doz–yanıt ve müdahale-kurtarma tam-metin borcu.
- **Ters nedensellik kontrolü (K7):** uygulanabilir ___ ; ayrıştırıcı veri bu turda görülmedi.
- **İnsana çeviri mesafesi:** bu turda sayısallaştırılmadı (izole mitokondri → POMC nöronu → insan mesafesi tam-metin borcu).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** Bu turda tam metin açılmadığı için yazar iddiası YALNIZCA Europe PMC core başlığı düzeyinde aktarılır: Echtay 2003 (12912909): 4-HNE ve yapısal-ilişkili bileşiklerin UCP1/UCP2/UCP3 ve ANT üzerinden mitokondriyal uncoupling'i indüklediği (başlık). Echtay 2002 (11780125): süperoksitin UCP1/UCP2/UCP3 üzerinden proton iletkenliğini artırdığı (core abstract ilk cümleleri). Diano 2011 (21873987): peroksizom-ilişkili ROS kontrolünün melanokortin tonusunu ve beslenmeyi belirlediği (başlık). **Hiçbiri bu turda iddia 627'nin eşik sayılarıyla (0.1-3 vs >10 µM) eşleştirilmedi — eşleştirme tam-metin borcu.**
- **Veriyle uyumlu mu:** bu turda değerlendirilemedi (tam metin açılmadı) · **Fark nerede:** başlık-düzeyi ilgililik (4-HNE-UCP) ile iddia-düzeyi eşik-sayıları (0.1-3 vs >10 µM + K-ATP + Hsp70.1) arasında; kapatılması tam metin ister.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** (1) Tur künye-kayması: T123 §2a "Echtay *Nature* 2003, PMID 12594514" yazar+yıl+PMID üçlüsü bir arada YANLIŞTIR (doğrusu yazar Echtay KS + 4-HNE başlığı = *EMBO J* 2003 PMID 12912909; *Nature* + Echtay + UCP = 2002 PMID 11780125 süperoksit makalesi; PMID 12594514 = maya). (2) Tek-kimlikte-üç-halka sorunu: 12912909 başlık düzeyinde 4-HNE-UCP'yi karşılar; POMC-K-ATP (Parton) ve Hsp70.1-LMP (Yamashima) bu kimlikte YOKTUR — iddianın tamamı tek PMID ile taşınamaz.
- **İstatistik sorunları:** değerlendirilmedi (bu tur kimlik araması; n, dağılım, test core kayıtta yok; sayı uydurulmadı).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı.
- **Tekrarlanabilirlik (K10):** 4-HNE-UCP halkası için bağımsız tekrar bu satırda kimliksiz kaldı (VA-153 borcu); Echtay 2007 derlemesi (`PMID 17263904`, *Redox Rep* 2007, Echtay+Brand) başlık düzeyinde destek-bağlamdır, birincil veri DEĞİLDİR.

## ALEYHTE VERİ (dolu — hüküm değil, düşürme-değerlendirme girdisi)

1. **Eşik-sınır aleyhi (2026-10-09 denetimi, defter satırı 627'deki şerh):** rejim ayrımı doğru AMA sınır yazılandan daha yumuşak ve daha erken — sitotoksisite >10 µM'de DEĞİL, *>5 µM*'de başlar; >10 µM apoptoz, 100 µM tam apoptoz; 3-10 µM GRİ BÖLGE satırda atlanmış; güvenli pencere modelin varsaydığından DAHA DAR → iddia 613/629'un müdahale-penceresi argümanı sıkılaştırılmalı. Bu aleyh, 12912909 bulunsa bile EŞİK SAYILARINI ayrıca tam-metinde doğrulamayı zorunlu kılar.
2. **Kalan-atıf aleyhi (T322 BLOK 1):** 17728716 (Parton 2007) glukoz-sensing çalışmasıdır, 4-HNE maruziyeti içermez → 4-HNE→UCP2 aktivasyon halkasını TAŞIMAZ.
3. **Tur-bağı enfeksiyonu (T322 BLOK 1):** T123 §2a'daki Echtay çağrısı aynı struck PMID (12594514) ile verilmiş → tur-bağı bağımsız kurtarıcı DEĞİLDİR.
4. **Künye-dışı Diano (T322 BLOK 1):** Diano 2011 defter source sütununda YOK → K12d kimliği olarak sayılamaz (içerik-bağlam olabilir, derece-taşıyıcı DEĞİL).
5. **Struck-tek-dayanak (T318 BLOK 1 + DUZELTME §1):** 12594514 iddia ile 7/7 uyumsuz (organizma, molekül, yöntem, yazar, MeSH, DOI-başlık, atıf-bağlam) → 4-HNE-UCP yarısı için İLGİLİ kimlik KALMAMIŞTI (bu tur 12912909'u ADAY olarak getirir, kapatma olarak DEĞİL).
6. **Dergi/yıl kayması:** tur "Nature 2003" der; aday EMBO J 2003'tür. Yanlış-dergi atfı K12d'de kimlik-bütünlüğü zafiyetidir (komşu-PMID imzasının dergi-ekseni karşılığı).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (bu kayıt tam-metinsiz taslaktır; 12912909 ADAY kimliktir, destek-hükmü DEĞİL — tam-metin borcu kapatılmadan deftere destek olarak yazılamaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** iddia 627'nin mevcut `kanıtlı + D1/E2` derecesi (T322 BLOK 1 ile tutarlı: 4-HNE yarısı için İLGİLİ kimlik bu turda ADAY düzeyinde kaldı, K12d-kapatma YOK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (1) **PMID 12912909** (Echtay EMBO J 2003, PMC175801 — tam metin + Fig doz–yanıt: 4-HNE kaç µM'de UCP aktivasyonu; GDP/CAT duyarlılığı; UCP2-spesifiklik); (2) PMID 11780125 (Echtay Nature 2002 — süperoksit-UCP arka-planı, 4-HNE ile karıştırılmamalı); (3) **PMID 21873987** (Diano Nat Med 2011, PMC3388795 — ROS-melanokortin, POMC-bağlamı; deftere K12d kimliği olarak mı gireceği tur-sahibinin kararı); (4) PMID 17263904 (Echtay 2007 Redox Rep derlemesi — bağlam, birincil veri değil); (5) kalan-geçerli PMID 17728716 (Parton 2007 — aşağı-akım, zaten defterde).
- **Açtığı veri açığı:** VA-153 (627 ayağı) — bu tur ADAY getirdi, KAPATMADI. **DÜŞÜRME-ÖNERİSİ (defter-değişikliği YOK, tur-sahibine):** 12912909 tam metninde (a) 0.1-3 µM UCP2 aktivasyonu + (b) POMC/K-ATP bağlantısı + (c) >10 µM Hsp70.1 karbonilasyonu üçlüsünden hiçbiri şekil/tabak düzeyinde doğrulanamazsa VEYA tam metne erişilemezse, K12d gereği iddia 627'nin grade hücresi `~~D1/E2~~ → D3/E3` indirilmeli ve `kanıtlı` statüsü düşürülmeli/askıya alınmalı (DUZELTME-2026-10-25 §5 + veri-aciklari VA-153 + T322 GENEL SONUÇ ile tutarlı; 790/801 emsali). Bulunursa-kimlik: **PMID 12912909** (birincil aday) + tamamlayıcı 17728716 + tur-bağı 21873987.

---

## ARAMA KAYDI (Europe PMC — bu dosyada; tarih 2026-11-06 UTC)

| # | Sorgu (URL-encoded `query=`) | Amaç | hitCount | Not |
|---|---|---|---|---|
| 1 | `EXT_ID:12594514` → `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:12594514&format=json&resultType=core` | Struck kimliğin çözümü | 1 | Langkjaer RB et al. 2003 *Nature*, maya genom duplikasyonu (T318 ile aynı) |
| 2 | `EXT_ID:17728716` | Kalan-geçerli kimliğin çözümü | 1 | Parton LE et al. 2007 *Nature* 449(7159), DOI 10.1038/nature06098, POMC glukoz-sensing |
| 3 | `EXT_ID:12912909` | Birincil aday kimliğin çözümü | 1 | Echtay KS et al. 2003 *EMBO J* 22(16), DOI 10.1093/emboj/cdg412, inPMC:Y PMC175801 |
| 4 | `EXT_ID:11780125` | Tur-"Nature"-Echtay karışıklığının ayrışımı | 1 | Echtay KS et al. 2002 *Nature* 415(6867), DOI 10.1038/415096a, süperoksit-UCP (4-HNE DEĞİL) |
| 5 | `EXT_ID:21873987` | Tur-Diano bağının çözümü | 1 | Diano S et al. 2011 *Nat Med* 17(9), DOI 10.1038/nm.2421, inPMC:Y PMC3388795 |
| 6 | `AUTH:"Echtay KS" AND TITLE:hydroxy-2-nonenal` | Yazar+konu ekseni (K12g: tek başlık sorgusu yok-hükmü vermez; bu yazar-eksenlidir) | 2 | 12912909 + 17263904 (Echtay 2007 Redox Rep derlemesi, DOI 10.1179/135100007x162158) |
| 7 | `TITLE:"Peroxisome proliferation-associated control of reactive oxygen species sets melanocortin tone"` | Diano başlık-doğrulaması | 1 | 21873987 (başlık birebir) |
| 8 | `(4-HNE OR hydroxynonenal) AND UCP2 AND mitochondria` | Konu-tarama (geniş) | 477 | İlk 5'i 2024-2026 derlemeleri; iddia-eşiğine özgü daraltma tam-metin işi (bu turda daraltma-hükmü YOK) |

- **K12g notu:** "makale yok" hükmü VERİLMEDİ — yukarıdaki yazar+konu+yıl eksenli aramalar aday getirdi; tek türetilmiş-nitelik (tahmini başlık) sorgusuna dayalı yokluk-kanıtı kullanılmadı.
- **Dokunulmayanlar:** ledger (`iddia-defteri*.md`, `iddia-register.csv`), Z/`09_SENTEZ`, chunk/`claim-index.md`, `INDEX.md`, peer/trap dosyaları — bu kayıtta değişiklik YOK; yalnızca ÖNERİ yazıldı.
