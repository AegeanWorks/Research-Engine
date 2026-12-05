# T402 VA-86-infra — vagal-afferent / NTS / DMV / leptin / CCK kaynak taraması (2026-11-06 damgalı)

**Görev:** T402 VA-86-infra. Tek görev: vagal-afferent/NTS/DMV/leptin/CCK kaynak taraması — Europe PMC + web, 2026-11-06 damgalı.
**Sorgu (tek dize, aynen):**
```
TITLE_ABS:(vagal OR vagus OR "nucleus tractus solitarius") AND TITLE_ABS:(obesity OR feeding OR leptin)
```
**Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu (2026-11-06). VERİ ilkesi uygulandı: sayı yalnızca Fig/Tab/supplement/tam-metten alınır; abstracttan alınan sayı VERİ tablosuna girmez, ayrıca etiketlenir. Abstract-only kayıt TASLAK sayılır, iddia üretmez (D4/E3 tavanı).
**Kural uyumu:** ledger / Z / sentez YOK (bu dosya tarama + 2 taslak kayıttır, sentez değildir). chunk / INDEX / peer / trap dosyasına DOKUNULMADI. İddia-defterine satır YAZILMADI.

---

## 1. ARAMA KAYDI (dosyada)

- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(vagal%20OR%20vagus%20OR%20%22nucleus%20tractus%20solitarius%22)%20AND%20TITLE_ABS:(obesity%20OR%20feeding%20OR%20leptin)&format=json&pageSize=20&resultType=core`
- **Tarih:** 2026-11-06 (damga). Çağrı fiilen 2026-11-05/06 gecesi koşuldu; sonuç bu dosyaya 2026-11-06 damgasıyla yazıldı.
- **resultType:** core · **pageSize:** 20 · **hitCount:** **2361** (sorgu geniş; ilk 20 triyajlandı, tamamı açılmadı — kapsam sınırı olarak kayda geçti).
- **Web tamamlayıcı:** denendi (vagal afferent NTS DMV leptin CCK obesity feeding review 2024–2025), sağlayıcı 429 rate-limit döndürdü → web koldan Fig-kanıtı ÇEKİLEMEDİ. Bu dosyanın kanıt yükü Europe PMC core-abstract düzeyindedir; web borcu açık bırakıldı, webden sayı/hüküm YAZILMADI.
- **Tam-metin erişimi:** ilk 20 hitin HIÇBİRİNDE Fig/Tab düzeyinde tam-metin açılmadı (bu turda PDF/PMC fullText çekilmedi). Dolayısıyla aşağıdaki TÜM sayılar abstract-düzeyidir, VERİ değildir; iki seçilen kayıt D4/E3 tavanında TASLAKTIR.

## 2. İLK 20 HİT — Fig/Tab DÜZEYİNDE ELEME (özet; sayı = abstract, hüküm = yok)

| # | PMID / DOI | Yıl — Dergi | Başlık (kısaltılmış) | Eleme kararı |
|---|---|---|---|---|
| 1 | 41942684 / 10.1007/s12264-026-01614-5 | 2026 — Neurosci Bull | LepR-NTS nöronları ve ventilatuvar homeostaz | KONU-DIŞI (feeding yok; leptin var ama solunum devresi). Fig açılmadı. |
| 2 | 42155998 / 10.1111/bph.70507 | 2026 — Br J Pharmacol | Periferik CB1 blokajı vagal-bağımsız beslenme/metabolizma etkisi | ALEYHTE-KAYIT (aşağıda §5). SDV beyin-sapı c-Fos'unu siler AMA beslenme faydasını silmez; CCK/GLP-1 antagonistleri bloklamaz. |
| 3 | 41392163 / 10.1038/s41598-025-31377-4 | 2025 — Sci Rep | Mide duvarına retrograd AAV2/rh10 → nodoz hM3Dq, akut >%50 alım baskısı, kronik HFD'de ~%40 kilo-kazanım atenüasyonu, NTS+VMH+ARC c-Fos | SEÇİLDİ — K1 (aşağıda §3). En güçlü vagal-afferent→NTS nedensellik adayı. TASLAK (abstract-only). |
| 4 | — / 10.64898/2026.07.01.735388 | 2026 — preprint | Zıt yönlü GIPR beyin-sapı devreleri | Konu-kıyı (GIPR, vagal-afferent/CCK/leptin birincil değil). Preprint; Fig açılmadı; seçilmedi. |
| 5 | 41508004 / 10.1186/s13020-025-01274-z | 2026 — Chin Med | Akupunktur DIO'yu vagal–GLP-1–ARC devresiyle düzeltir | ZAYIF-NEDENSELLİK (EA + kemogenetik karışık; GVND atenüasyonu var ama EA konfounderı ayrışmaz). Seçilmedi; aleyhte değil, destek-tavanlı. |
| 6 | 42189938 / 10.1126/scisignal.adz8805 | 2026 — Sci Signal | Obezitede vagal aktivasyon nNOS yoluyla insülini BASKILAR | ALEYHTE-KAYIT (§5). Basit "vagus = anoreksijenik" okumasına ters-yön. |
| 7 | 40869135 / 10.3390/ijms26167812 | 2025 — Int J Mol Sci | Vagal oksitosin reseptörleri derlemesi | D0 (derleme; veri değil). Kaynak madenciliği dışında hüküm yok. |
| 8 | — / 10.64898/2026.11.02.763765 | 2026 — preprint | Norepinefrin NTS katekolamin nöronlarında afferent aktivasyonu inhibe eder | ALEYHTE-YÖN (§5; preprint). Vagal sürüşün kapılı olduğunu gösterir. |
| 9 | 42942979 / 10.3390/nu18203409 | 2026 — Nutrients | Mikrobiyota–bağırsak–beyin ekseni derlemesi | D0 (derleme). |
| 10 | 42866261 / 10.1016/j.isci.2026.117713 | 2026 — iScience | Lateralize vagal OxtR sinyali: sol beslenmeyi, sağ sosyoemosyoneli kontrol eder | GÜÇLÜ-ADAY ama ajan-dışı (oksitosin; CCK/leptin değil). Seçilmedi; lateralizasyon tezi Ritchey ile yön-uyumlu not edildi. |
| 11 | 40911609 / 10.1210/endocr/bqaf125 | 2025 — Endocrinology | GLP-1'in hipotalamik beslenme devrelerine etkisi | D0-yakın (derleme ağırlıklı). Seçilmedi. |
| 12 | — / 10.64898/2026.08.10.744052 | 2026 — preprint | AP GLP-1R→NTS yolu: semaglutid tokluk/bulantı/motivasyon ayrışması | Konu-kıyı (GLP-1, AP; CCK/leptin birincil değil). Preprint; seçilmedi. |
| 13 | — / 10.20944/preprints202609.0384.v1 | 2026 — preprint | Mikrobiyota–immün–beyin ekseni (9'un kopyası) | D0 + mükerrer; elendi. |
| 14 | 42941429 / 10.3390/jcm15207914 | 2026 — J Clin Med | Vagus sinir sinaptik reseptör modülasyonuyla farmakoterapi | D0 (görüş/derleme). Seçilmedi. |
| 15 | 42512529 / 10.3390/brainsci16070755 | 2026 — Brain Sci | NTS alt-tipleri ve tokluk; taVNS | D0 (derleme). Seçilmedi. |
| 16 | 42014861 / 10.1038/s41575-026-01203-x | 2026 — Nat Rev Gastroenterol Hepatol | Bağırsak–beyin sinyalinin yeme/obezitedeki kritik rolü (derleme) | D0. Leptin-direnç/vagal-remodelling anlatısı var ama VERİ değil; hüküm üretmez. |
| 17 | 41661036 / 10.1152/ajpcell.00932.2025 | 2026 — Am J Physiol Cell Physiol | Sol vs sağ nodoz ganglion: reseptör ekspresyonu + CCK sinyali | SEÇİLDİ — K2 (aşağıda §4). En güçlü CCK-vagal adayı (NanoString + Ca-imaging). TASLAK (abstract-only). |
| 18 | 42482580 / 10.13702/j.1000-0607.20250778 | 2026 — Zhen Ci Yan Jiu | DVC'de LepR'nin EA-aracılı alım baskısındaki rolü (HFD fare, n=10/grup, ST36 EA 5 hf) | ELENEN-GÜÇLÜ-ADAY (gerekçe §5-sonu). Tek DMV/NTS-LepR kaydı ama EA-karışık, nedensel LepR manipülasyonu YOK, Çince-dergi, abstract-only → D4/E3 taslak; K1/K2'nin gerisinde. |
| 19 | 40418155 / 10.1152/ajpendo.00090.2025 | 2025 — Am J Physiol Endocrinol Metab | VMH'de leptin ve palatabl diyetin ilk aşırı-tüketimi | KONU-DIŞI (VMH; vagal/NTS/DMV/CCK yok). |
| 20 | 42924579 / 10.3892/mmr.2026.14052 | 2026 — Mol Med Rep | Obezitede nöral mekanizmalar ve hedefli terapi (derleme) | D0 (derleme). |

**Sıralama ilkesi:** vagal-afferent nedenselliği (DREADD/kemogenetik + NTS okuması) ve CCK/leptin eksenine doğrudanlık üstte; derleme/preprint/konu-dışı alta; abstract-only tamamı tavanlı. İlk-20 dışı 2341 hit AÇILMADI (kapsam sınırı).

---

## 3. KAYIT K1 — Marongiu vd. 2025 (vagal-afferent → NTS nedenselliği; TASLAK)

### KÜNYE
- **Başlık:** Control of feeding behavior by modified retrograde AAV to the gastrointestinal tract nerve afferents.
- **Yazarlar / yıl / dergi:** Marongiu R, Wang J, Unda SR, Barbera J, Velazquez L, Li R, Jimenez-Gonzalez M, Tower W, de Silva N, Retik R, Stanley SA, Kaplitt MG / 2025 / Sci Rep 16.
- **DOI / PMID:** 10.1038/s41598-025-31377-4 / PMID 41392163.
- **Tam metne erişildi mi:** HAYIR (bu turda açılmadı; yalnızca Europe PMC core-abstract → kayıt **TASLAK**, iddia üretmez).
- **Supplement okundu mu:** hayır.
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T402 VA-86-infra taraması.

### SINIFLANDIRMA
- **D kodu:** D4 (tavan; abstract-only → K12f. Tam-metin Fig doğrulanırsa D5 adayı: fare in-vivo DREADD).
- **E kodu:** E4 (tavan; abstractta doz/maruziyet karşılaştırması yok; kemogenetik uyarımın insan karşılığı kurulamaz) · **Gerekçe:** kullanılan doz = CNO/kemogenetik (abstractta sayısal değil); insanda ölçülen aralık = yok; oran = hesaplanamaz.
- **İlgili katman(lar):** L2 (nöral devre) — vagal-afferent → NTS → VMH/ARC.
- **İlgili hipotez kartı/kartları:** yok (bu dosya hipotez kartına bağlanmaz; tarama kaydı).
- **Rakip model bağlantısı:** yok (sentez yasak; rakip-model hükmü YOK).

### TASARIM
- **Model sistemi:** fare; mide-duvarına retrograd AAV2/rh10 ile mide-innervasyonlu nodoz ganglion nöronlarına hM3Dq (uyarıcı DREADD).
- **n:** toplam ___ ; grup başına ___ ; **biyolojik replikat** ___ / teknik replikat ___ (abstractta n YOK — borç).
- **Süre:** akut (tek uyarım) + kronik HFD kolu (süre abstractta sayısal değil — borç).
- **Maruziyet / müdahale:** kemogenetik aktivasyon (mide-afferentleri); vektör: modifiye retrograd AAV2/rh10, gastrik duvar uygulaması.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** abstractta belirtilmemiş (borç; CNO-kontrolü/vektör-kontrolü teyitsiz).
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı — / uygulayıcı — / analiz — (borç).
- **Birincil sonlanım (önceden belirlenmiş):** belirtilmemiş (K9 — sonlanım kayması değerlendirilemedi).
- **Ölçüm yöntemi:** gıda alımı (yöntem detayı yok) + c-Fos immünoreaktivite (NTS, VMH, ARC) + HFD kilo-kazanımı.
- **Kayıt (registry) no ve protokol uyumu:** yok (hayvan çalışması; ön-kayıt bilgisi yok).

### Tasarım kontrol listesi (hayvan)
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — BORÇ (HFD detayı yok)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — HAYIR (abstractta yok)
- [ ] Sükroz/nişasta eşlenmiş — BORÇ
- [ ] Termonötralite belirtilmiş (___ °C) — HAYIR
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — HAYIR
- [ ] Barındırma (tekli/çoklu) belirtilmiş — HAYIR
- [ ] Her iki cinsiyet — BORÇ (cinsiyet abstractta yok)

### VERİ ⟵ *Fig/Tab görülmedi; aşağıdaki sayılar abstract-düzeyidir, VERİ değildir*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Akut gıda alımı | (yok) | baskılama | — | >%50 baskılama (abstract cümlesi) | yok | abstract — VERİ DEĞİL |
| HFD kilo-kazanımı (kronik stimülasyon) | (yok) | atenüasyon | — | ~%40 atenüasyon (abstract cümlesi) | yok | abstract — VERİ DEĞİL |
| NTS/VMH/ARC c-Fos | (yok) | "robust" indüksiyon (abstract sıfatı) | — | — | yok | abstract — VERİ DEĞİL |

- **Dağılım ölçüsü:** belirtilmemiş.
- **Baz değer (baseline) ve mutlak ölçek:** YOK (K8-boş; %50/%40 göreli cümleler mutlak bazsız).
- **Doz–yanıt (K4):** kaç doz seviyesi ___ (kemogenetik tek-kol görünümü; doz-yanıt YOK).
- **Zaman seyri:** akut vs kronik ayrımı var ama saat/gün sayısal değil.
- **Etki büyüklüğü (standardize):** hesaplanamaz (n/SD yok).
- **Dropout / kayıp veri:** belirtilmemiş.
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (Fig açılmadı).

### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — tavanlı, hükümsüz)
- **Ne gösteriyor:** YÖN (abstract-düzeyi): mide-afferentlerinin seçici kemogenetik aktivasyonu NTS'yi (ve VMH/ARC'yi) işaretler ve beslenmeyi akut baskılar yönündedir. Bu YÖN, vagal-afferent→NTS devresinin infra-kayıt için en doğrudan aday olduğunu gösterir — ama TASLAK düzeyinde kalır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Nedensel kilo-etkisi göstermez (kronik kolun kontrol/CNO/vektör yapısı teyitsiz); fizyolojik tokluk göstermez (süpra-fizyolojik kemogenetik sürüş); insan çevirisi göstermez; CCK/leptin bağı göstermez (bu çalışmada test edilmedi).
- **Nedensellik etiketi (K6):** KORELE (tavanlı; abstractta manipülasyon anlatısı var ama kontrol yapısı teyitsiz olduğu için YETERLİ/GEREKLİ verilemez) · **Gerekçe:** kontrol-körü tasarım Fig-düzeyinde doğrulanmadı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir ___ ; ayrıştırıcı veri yok (bu turda).
- **İnsana çeviri mesafesi:** uzak (mide-duvarı AAV + DREADD; insan karşılığı yok; E4).

### YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Minimal invaziv, organa-hedefli gen-terapi stratejisi; visseral duyusal yolların geri-dönüşümlü kontrolü; obezite/metabolik-bozukluk tedavilerine temel olabilir."
- **Veriyle uyumlu mu:** değerlendirilemez (Fig açılmadı) · **Fark nerede:** tedavi-iddiası abstract-düzeyinde; bu turda VERİ ile kıyaslanamaz.

### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** n/cinsiyet/diyet-kompozisyonu/termal-çevre/barındırma abstractta yok; kontrol kolları (CNO-tek-başına, boş-vektör) teyitsiz; kronik kolun süresi ve HFD formülü yok.
- **İstatistik sorunları:** n<5 bilinmiyor; p/CI/effect-size abstractta yok; çoklu-karşılaştırma bilgisi yok.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bu turda çekilmedi (borç).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu turda aranmadı (borç).

### BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (taslak; iddia-defterine yazılmaz).
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** tam-metin + supplement (Fig: alım-zaman-serisi, doz-CNO kontrolü, c-Fos sayımları, HFD formülü); Iba 2026 (lateralizasyon karşı-ekseni) ile yan-yana okuma adayı.
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı YAZILMADI — sentez/ledger yasağı; açık yalnızca bu dosyada not edildi) mide-spesifik vagal-afferentlerin Fig-düzeyinde n/p/CI'lı alım + NTS-sayım verisi borcu.

---

## 4. KAYIT K2 — Ritchey vd. 2026 (sol/sağ nodoz + CCK lateralizasyonu; TASLAK)

### KÜNYE
- **Başlık:** Comparison of receptor expression and cholecystokinin signaling between left and right nodose ganglia.
- **Yazarlar / yıl / dergi:** Ritchey CR, McCune KX, Peters JH / 2026 / Am J Physiol Cell Physiol 330.
- **DOI / PMID:** 10.1152/ajpcell.00932.2025 / PMID 41661036.
- **Tam metne erişildi mi:** HAYIR (yalnızca Europe PMC core-abstract → kayıt **TASLAK**, iddia üretmez).
- **Supplement okundu mu:** hayır.
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T402 VA-86-infra taraması.

### SINIFLANDIRMA
- **D kodu:** D4 (tavan; abstract-only → K12f. Tam-metin Fig doğrulanırsa D5 adayı: hayvan nodoz ekspresyon + fonksiyonel Ca-imaging).
- **E kodu:** E4 (tavan; CCK/kapsaisin konsantrasyonlarının fizyolojik karşılığı abstractta yok) · **Gerekçe:** kullanılan doz = ___ (abstractta yok); insanda ölçülen aralık = ___; oran = hesaplanamaz.
- **İlgili katman(lar):** L2 (nöral devre) — nodoz ganglion sol/sağ asimetrisi, CCK1R–TRPV1 ekseni.
- **İlgili hipotez kartı/kartları:** yok (tarama kaydı; karta bağlanmaz).
- **Rakip model bağlantısı:** yok (sentez yasak).

### TASARIM
- **Model sistemi:** fare (? suş/cinsiyet abstractta yok — borç); sol ve sağ nodoz ganglion karşılaştırması.
- **n:** toplam ___ ; grup başına ___ ; **biyolojik replikat** ___ / teknik replikat ___ (borç).
- **Süre:** kesitsel ekspresyon + akut fonksiyonel yanıt (zaman abstractta yok).
- **Maruziyet / müdahale:** eks-vivo/in-vitro CCK ve TRPV1 agonisti kapsaisin ile kalsiyum görüntüleme; NanoString mRNA profilleme.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** sol-vs-sağ tasarım (iç-kontrol); çözücü kontrolü teyitsiz (borç).
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı — / uygulayıcı — / analiz — (borç).
- **Birincil sonlanım (önceden belirlenmiş):** belirtilmemiş (K9 değerlendirilemedi).
- **Ölçüm yöntemi:** NanoString mRNA + floresan kalsiyum görüntüleme (TRPV1+ sayımı dahil).
- **Kayıt (registry) no ve protokol uyumu:** yok.

### Tasarım kontrol listesi (hayvan/hücre-arası — uygulananlar)
- Hücre/doku çalışması boyutu: besiyeri/glukoz/O2/taşıyıcı detayları abstractta YOK (borç).
- Hayvan boyutu: diyet/termal/cinsiyet/barındırma abstractta YOK (borç).

### VERİ ⟵ *Fig/Tab görülmedi; aşağıdaki yönler abstract-düzeyidir, VERİ değildir*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| TRP-kanal gen ekspresyonu (sol vs sağ) | (yok) | solda daha yüksek (TRPV1 dahil; abstract yönü) | — | — | yok | abstract — VERİ DEĞİL |
| TRPV1+ afferent sayısı (sol vs sağ) | (yok) | solda daha fazla (abstract yönü) | — | — | yok | abstract — VERİ DEĞİL |
| CCK1R ekspresyonu (sağ vs sol) | (yok) | sağda daha yüksek (abstract yönü) | — | — | yok | abstract — VERİ DEĞİL |
| CCK-uyarımlı Ca-yanıtı (sağ vs sol) | (yok) | sağda güçlendirilmiş (abstract yönü) | — | — | yok | abstract — VERİ DEĞİL |

- **Dağılım ölçüsü:** belirtilmemiş.
- **Baz değer (baseline) ve mutlak ölçek:** YOK (K8-boş; kat-sayı/p yok).
- **Doz–yanıt (K4):** kaç doz seviyesi ___ (CCK/kapsaisin dozları abstractta yok).
- **Zaman seyri:** ___ (borç).
- **Etki büyüklüğü (standardize):** hesaplanamaz.
- **Dropout / kayıp veri:** belirtilmemiş.
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (Fig açılmadı).

### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — tavanlı, hükümsüz)
- **Ne gösteriyor:** YÖN (abstract-düzeyi): sol nodoz TRP/TRPV1-ağırlıklı, sağ nodoz CCK1R-ağırlıklı ve CCK'ya fonksiyonel-yanıtlı. Bu YÖN, vagal-CCK sinyalinin lateralize olduğu tezine taslak-destek yönündedir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Davranışsal tokluk göstermez (beslenme sonlanımı bu çalışmada yok); in-vivo CCK-tokluğu göstermez (eks-vivo Ca-sinyali ≠ tokluk); insan lateralizasyonu göstermez.
- **Nedensellik etiketi (K6):** KORELE (tavanlı; ekspresyon + eks-vivo fonksiyon; in-vivo blokaj/aktivasyon YOK) · **Gerekçe:** CCK1R-blokajlı tokluk deneyi bu kayıtta yok.
- **Ters nedensellik kontrolü (K7):** uygulanabilir ___ ; ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** uzak (fare nodoz; insan sol/sağ vagus anatomisi ve CCK-dozu köprüsü yok; E4).

### YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Sağ vagal-afferentlerde CCK1R ekspresyon/yant artışı; TRPV1 CCK-aktivasyonuna katkıda bulunabilir; lateralize sinyalin hücresel mekanizması aydınlatıldı" (New & Noteworthy dahil).
- **Veriyle uyumlu mu:** değerlendirilemez (Fig açılmadı) · **Fark nerede:** mekanizma-katkı cümlesi (TRPV1'in CCK-yanıtındaki rolü) abstractta korelatif dilde; nedensel test teyitsiz.

### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** suş/cinsiyet/n/diyet abstractta yok; NanoString panel içeriği ve normalizasyonu teyitsiz; Ca-görüntüleme dozları ve eşik kriterleri yok.
- **İstatistik sorunları:** p/CI/kat-değişimi abstractta yok; çoklu-gen düzeltmesi bilgisi yok.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bu turda çekilmedi (borç).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar aranmadı (borç).

### BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (taslak).
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** tam-metin + supplement (Fig: NanoString ısı-haritasi/kat-sayıları, TRPV1+ hücre sayımları, CCK doz-yanıt Ca-eğrileri); Iba 2026 (iScience, lateralize OxtR) ile yan-yana okuma adayı.
- **Açtığı veri açığı:** (deftere yazılmadı; yalnızca not) sol/sağ nodoz CCK-doz-yanıt eğrilerinin Fig-düzeyinde sayısal borcu.

---

## 5. İNSAN-KAYDI YOKLUĞU + ALEYHTE-VERİ (dolu)

### 5a. İnsan-kaydı YOK (yokluk beyanı)
- İlk-20 hitte vagal-afferent/NTS/DMV/leptin/CCK ekseninde **birincil-sonlanımı insan beslenmesi/kilosu olan HIÇBİR kayıt YOKTUR.**
- En yakın insan-verisi adayı YOK: 7 derleme/görüş (7, 9, 11, 13, 14, 15, 16, 20) D0'dır — veri değildir, yalnızca kaynak-madenciliği havuzudur.
- Leptin ekseni: insan LepR-vagal kaydı YOK. Hayvan leptin kayıtları: #1 (ventilatuvar, feeding-dışı → konu-dışı), #18 (DVC-LepR/EA, taslak, §5-sonu), #19 (VMH, vagal-dışı → konu-dışı).
- DMV ekseni: DMV-özgül kayıt TEK (#18, Li 2026, taslak; EA-karışık). İnsan DMV kaydı YOK. DMV için yokluk-hükmü DEĞİL, **tek-taslak** hükmü geçerlidir.
- NTS ekseni: NTS-okumalı nedensel kayıtlar hayvan (#3) ve EA-karışık (#5) ile sınırlı; insan NTS kaydı YOK.
- Bu bir "etki yoktur" hükmü DEĞİLDİR; **kayıt-yokluğu** beyanıdır (ölçüm-tavanı değil, tarama-kapsam beyanı: ilk-20 + 2026-11-06 damgası).

### 5b. Aleyhte-veri (ilk-20 içinden, abstract-düzeyi; VERİ değil, yön)
1. **Onimus 2026 (#2, Br J Pharmacol):** periferik CB1 blokajı (JD5037/AM6544) DIO farede alımı baskılar + yağ-oksidasyonuna kaydırır; NTS/AP/PBN + ARC/PVH c-Fos'u artırır; **AMA** subdiyafragmatik vagotomi beyin-sapı aktivasyonunu silerken **hipotalamik katılımı ve anoreksijenik/metabolik faydayı SİLMEZ**; CCK ve GLP-1 reseptör antagonistleri beslenme-baskısını engellemez. YÖN: vagal-afferent bu bağlamda GEREKLİ DEĞİL (dual-mekanizma yazar-hükmü; Fig açılmadı → tavan D4/E3).
2. **Hashiuchi 2026 (#6, Sci Signal):** obezitede vagal aktivasyon beklenen erken insülin artışını ÜRETMEZ; gecikmiş insülin DÜŞÜŞÜ üretir (nNOS-bağımlı, non-kolinerjik); vagal nNOS eksikliği etkiyi kaldırır. YÖN: obezitede vagal aktivasyonun metabolik işareti tek-yönlü anoreksijenik değildir (tavan D4/E3).
3. **Fernandes 2026 preprint (#8):** norepinefrin, NTS katekolamin nöronlarında afferent-aktivasyonu inhibe eder. YÖN: vagal→NTS sürüşü kapılı/modüle (preprint + Fig-borcu → hükümsüz, yalnızca not).
4. **Hao 2026 (#1) — kapsam-aleyhi:** LepR-NTS devresi bu kayıtta ventilatuvar homeostaza bağlanır, beslenmeye değil. YÖN: "LepR-NTS = beslenme devresi" genellemesine karşı-kapsam (tavan D4/E3).

### 5c. Elenen-güçlü-aday notu (leptin/DMV ekseni neden K1/K2 dışında kaldı)
- **Li 2026 (#18):** HFD-obez farede ST36 elektroakupunkturu; DVC (NTS+DMV) LepR/c-Fos ko-ekspresyonu, DMV p-STAT3 ve ChAT/c-Fos artışı; kilo/alım/glukoz-tolerans düşüşü (abstract yönü, p<0.01/0.05 cümleleri). ELENME GEREKÇESİ: (i) EA'nın kendisi çok-bileşenli bir müdahale (somatosensoriyel + stres + vagal); LepR-sinyal restorasyonu ile alım-baskısı arasında NEDENSEL bağ (LepR blokaj/knockdown) YOK; (ii) n=10/grup IF-sayımı, randomizasyon/körleme/diyet-kompozisyonu abstractta yok; (iii) Çince-dergi, tek-kayıt, tekrar-borcu; (iv) K1 (seçici afferent-nedensellik) ve K2 (reseptör-düzey lateralizasyon) mekanik-keskinlikte geride. DMV için TEK kayıt olarak saklanır, hüküm vermez.

---

## 6. KAPANIŞ VE BORÇLAR

- **Kaynak-sayısı:** taranan 20 · kayda alınan 2 (K1 Marongiu 2025, K2 Ritchey 2026; ikisi de TASLAK, D4/E3 tavanı, iddia üretmez).
- **Borçlar (bu dosyada, deftere yazılmadı):** K1 tam-metin + supplement Fig-borcu (n, CNO-kontrolü, HFD formülü, c-Fos sayımları); K2 tam-metin + supplement Fig-borcu (NanoString kat-sayıları/p, Ca doz-yanıt eğrileri, suş/cinsiyet/n); web kolda 429-borcu (tamamlayıcı tarama tekrarı); #18 Li tam-metin borcu (DMV-tek-kayıt); ilk-20 dışı 2341 hit açılmadı.
- **Yasaklara uyum beyanı:** abstracttan hüküm YOK; VERİ tabloları boş-bırakıldı/borç-etiketli; ledger/Z/sentez YOK; chunk/INDEX/peer/trap dosyasına dokunulmadı; iddia-defterine satır yazılmadı; yazar cümleleri YAZAR İDDİASI bölümünde izole edildi.
