# T288 · K5a ALEHTE dalgası — "porsiyon/arz etkisi KALICI DEĞİLDİR, kompanse olur" + atık-düzeltmesiz brüt-arz şişkinliği

- **Tur / dalga:** T288, K5a ALEHTE (adversarial tarama; lehte dalgadan bağımsız)
- **Tarama tarihi:** 2026-11-04 (Europe PMC REST + web)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5a-tarama
- **Kural:** Figürler ve supplementler, asla abstract. D/E + K6 + K7. Bu dosyanın gövdesi aleyhte sütundur.
- **Dosya:** `02_LITERATUR/kayitlar/2026-s01-09-T288-K5a-kompanzasyon.md` (tek yazım yeri; deftere/karta/tura/INDEX'e yazılmadı)

## SORGULAR VE SONUÇ SAYILARI (ham → rafine)

| # | Ham sorgu (brief'teki hali) | Ham hit (Europe PMC REST) | Rafine sorgu | Rafine hit |
|---|---|---|---|---|
| (a) | `TITLE_ABS:(portion OR "serving size") AND TITLE_ABS:(compensation OR "no effect" OR null)` | **25925** (sözdizimi OR genişlemesiyle çöp; beslenme-dışı ağırlıklı) | `TITLE_ABS:"portion size" AND TITLE_ABS:compensation` | **13** |
| (a2) | — | — | `TITLE_ABS:"serving size" AND TITLE_ABS:compensation` | **2** |
| (a3) | — | — | `TITLE:"portion size" AND TITLE_ABS:"energy intake"` | **100** |
| (a4) | — | — | `ABSTRACT:"portion size" AND ABSTRACT:compensation AND ABSTRACT:"energy intake"` | **7** |
| (b) | `TITLE_ABS:(availability) AND TITLE_ABS:(waste OR loss)` | **20736** (atık-yönetimi/çevre mühendisliği ağırlıklı çöp) | `TITLE_ABS:"food availability" AND TITLE_ABS:"food waste"` | **20** |
| (b2) | — | — | `TITLE_ABS:"food supply" AND TITLE_ABS:waste` | **513** |
| (b3) | — | — | `TITLE_ABS:"energy gap" AND TITLE_ABS:"food waste"` | **1** (Verma 2020) |

- Web tamamlayıcı: Jeffery 2007 kronik-alım sözleri, Verma enerji-açığı sayıları, Hiç surplus sayıları, Rolls 11-gün sayıları doğrulandı.
- Ham (a)/(b) sayıları raporlanır; kayıt seçimi rafine sorgular + Fig-düzeyi tam metinlerden yapıldı.

## TAM-KOMPANZASYON HÜKMÜ (≥1 haftalık porsiyon denemeleri)

> **YOK.** ≥1 hafta süreli hiçbir porsiyon denemesinde tam kompanzasyon bulunamadı — bu bir bulgudur.
> En uzun denemeler (French 6 ay; Jeffery 4 hafta; Rolls 11 gün) kalıcı net artı-alım gösterir.
> Kısmi kompanzasyon BÜYÜKTÜR (%60–86 bandı) ama hiçbirinde tam değildir; süre-mETA-regresyonu
> zamanla sönümlenme göstermez (katsayı −0,011, P=0,415). Kol-A (kalıcılık/kompanzasyon) **vurulmadı**;
> Kol-B (brüt-arz şişkinliği) **vuruldu** (aşağıda sayılarla).

---

## KAYIT 0 — çerçeve meta-analizi (sayı seti Fig/Tab düzeyinde okundu)

## KÜNYE
- **Başlık:** Downsizing food: a systematic review and meta-analysis examining the effect of reducing served food portion sizes on daily energy intake and body weight
- **Yazarlar / yıl / dergi:** Robinson E, McFarland-Lesser I, Patel Z, Jones A / 2023 / Br J Nutr (129:888–903)
- **DOI / PMID:** 10.1017/S0007114522000903 / PMID:35387692 (PMCID: PMC9975786)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Fig 1–3 + Tablo 1 okundu)
- **Supplement okundu mu:** evet (OSF veri seti; duyarlılık r=0,4/0,6 varyantları)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5a-tarama

## SINIFLANDIRMA
- **D kodu:** D0 (derleme/meta-analiz — veri değildir; kaynak madenciliği + etki-büyüklüğü çerçevesi)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = gerçek servis-kcal farkları (medyan 823 kcal/gün, aralık 14–1865); insanda ölçülen aralık = günlük alım; oran = doğrudan servis farkı
- **İlgili katman(lar):** L-davranışsal alım (katman kodu tur dizinine göre işlenir)
- **İlgili hipotez kartı/kartları:** H-T288-porsiyon (aleyhte sütun)
- **Rakip model bağlantısı:** M-EBM (çift-müdahale-noktası tartışmasıyla birlikte raporlanır; yazar çerçevesi veri değildir)

## TASARIM
- **Model sistemi:** insan deneysel porsiyon çalışmaları meta-analizi; 12/14 yetişkin, 2/14 çocuk; kadın+erkek karışık
- **n:** 14 çalışma, 85 küçük-büyük karşılaştırması; çalışma başına n=19–172
- **Süre:** alım ölçümü 1 gün (6 çalışma), 2–11 gün (6 çalışma), 4 hafta (1), 6 ay (1); medyan gün 2, ortalama 3,98
- **Maruziyet / müdahale:** servis edilen porsiyon-kcal küçültmesi (medyan %33 küçültme, %20–74 aralığı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** büyük-porsiyon koşulu = komparatör; aynı yemek tipi, yalnızca ağırlık/hacim farkı
- **Randomizasyon:** çalışmaların çoğu randomize (5/14 randomizasyon bildirmemiş — risk göstergesi)
- **Körleme:** katılımcı __belirtilmemiş/talep-karakteristiği kodlandı__ / uygulayıcı __belirtilmemiş__ / analiz __belirtilmemiş__
- **Birincil sonlanım (önceden belirlenmiş):** günlük enerji alımı (küçük vs büyük); ikincil: vücut ağırlığı değişimi
- **Ölçüm yöntemi:** araştırmacı tartımı (9/14) + öz-bildirim (5/14); risk-alt-grup analizi mevcut
- **Kayıt (registry) no ve protokol uyumu:** ön-kayıt OSF (1/14 ön-kayıtlı değil ifadesi metinde; K9 sonlanım kayması saptanmadı)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (büyük porsiyon) | Müdahale (küçük porsiyon) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Günlük alım (SMD, 85 etki) | — | — | −0,709 SMD | — | %95 CI −0,956…−0,461; Z=5,62; P<0,001; I²=%80,6 | Fig 2 |
| Günlük alım (kcal/gün, aykırı-haric) | — | — | −221,86 kcal/gün | — | %95 CI −275,69…−168,02 | metin (S2/S3 Fig) |
| Günlük alım (kcal/gün, tümü) | — | — | −235,75 kcal/gün | — | %95 CI −303,02…−168,48 | metin |
| Servis-kcal eğimi | 100 kcal servis azaltma | — | −14 kcal/gün alım | **%86 marjinal kompanzasyon** | katsayı −0,135 (%95 CI −0,214…−0,056); Z=3,56; P<0,001 | Fig 3 |
| Yüzde-küçültme eğimi | %10 servis küçültme | — | günlük alımda %1,6 azalma | — | katsayı −0,016 (%95 CI −0,022…−0,009); P<0,001 | metin |
| Süre meta-regresyonu (1–28 gün) | — | — | katsayı −0,011/gün | etki süreyle sönümlenmiyor | %95 CI −0,038…0,016; Z=0,81; **P=0,415** | metin |
| >2 öğün manipüle (42 etki) | — | — | −268,53 kcal/gün (SMD −0,900) | — | %95 CI −335,62…−201,44; P<0,001 | metin |
| ≤2 öğün manipüle (30 etki) | — | — | −168,23 kcal/gün (SMD −0,429) | — | %95 CI −233,86…−103,61; P<0,001 | metin |
| Ağırlık (4 çalışma, 5 karşılaştırma) | büyük koşulda daha fazla kazanım | — | −0,58 kg (küçük lehine daha az kazanım) | — | ters-varyans meta-analizi | metin |
| Araştırmacı-ölçümlü alt grup (60 etki) | — | — | SMD −0,804 | — | %95 CI −1,033…−0,575 | metin |
| Öz-bildirim alt grubu (12 etki) | — | — | SMD −0,374 | — | %95 CI −0,640…−0,108 | metin |

- **Dağılım ölçüsü:** SE/SD karışık (Tablo 1'de çalışma başına SE veya SD; dönüşüm yapılmadı — ham halleriyle alındı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) servis farkı medyan 823 kcal/gün; alım yanıtı bunun ~1/7'si
- **Doz–yanıt (K4):** 3-kollu 5 çalışmada eğrisel: çok-büyük porsiyonlardan kısma, orta-küçük aralığındaki kısmaya göre günlük alımda daha küçük azalma (alt-grup analizi)
- **Zaman seyri:** meta-regresyon gün-etkisi sıfır (P=0,415) — etki günler içinde erimiyor
- **Etki büyüklüğü (standardize):** SMD −0,709 (orta-büyük); aykırı-haric −0,660
- **Dropout / kayıp veri:** çalışma-düzeyi dropout meta-analizde raporlanmadı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 3 eğiminden türetilen %86 marjinal kompanzasyon (100→14); huni-grafiği Egger z=−14,08 (P<0,001, yayın-yanlılığı sinyali; trim-fill 25 etki ekledi, SMD −0,667 — etki yönü değişmedi)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Porsiyon küçültmenin günlük alıma etkisi marjinalde küçük (servis edilen her 100 kcal'in yalnızca ~14 kcal'i günlük alıma yansıyor → ~%86 kısmi kompanzasyon). AMA etki sıfırlanmıyor ve süreyle sönümlenmiyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Tam kompanzasyon" göstermiyor; hiçbir süre-alt-grubunda net etki sıfıra inmiyor. Ağırlık alt-örneklemi küçük (n=5 karşılaştırma) — tek başına ağırlık iddiası kurmaz.
- **Nedensellik etiketi (K6):** KATKILI (çerçeve D0 olduğundan etiket meta-analitik; primerlerde KATKILI, aşağı bak) · **Gerekçe:** tutarlı yön + doz-eğimi var, artık-etki kalıcı; tam telafi yok
- **Ters nedensellik kontrolü (K7):** uygulanabilir __evet (deneysel manipülasyon; zaman sırası manipülasyon lehine)__ · ayrıştırıcı veri var mı __evet (meta-regresyonda süre-etkisi yok)__
- **İnsana çeviri mesafesi:** laboratuvar-ağırlıklı + kısa süreli çalışmalar çoğunlukta; en uzun kol 6 ay (French) serbest-yaşam

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Porsiyon küçültmek günlük alımı ve vücut ağırlığını azaltmada etkili popülasyon stratejisi olabilir"; çift-müdahale-noktası modeliyle uyumlu (çevresel etkiler büyük ölçüde kompanse edilmez).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yazar çerçevesi "kompanse edilmez" vurgulu; oysa kendi Fig 3 eğimi %86 marjinal kompanzasyon demektir — kalıcılık var ama zayıf aktarım var. ALEHTE okuma bu zayıf aktarımı büyütür; LEHTE okuma kalıcılığı büyütür. Sayı ikisini de sınırlar.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** çalışmaların 5/14'ü öz-bildirime dayalı (etki orada yarı yarıya küçük: −0,804'e karşı −0,374); talep-karakteristiği 4/14'te ele alınmamış; ön-kayıt zayıf.
- **İstatistik sorunlar:** I²=%80,6 (yüksek heterojenlik); Egger anlamlı (yayın yanlılığı sinyali) — ancak trim-fill yönü değiştirmiyor; within-subject korelasyonu varsayımı (r=0,8; duyarlılık 0,4/0,6'da sonuç sabit).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** 9/14 ilgili çıkar bildirimi yok/bildirildi (Tablo S1); yazar beyanı ötesi kodlanmadı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var __evet (14 çalışma, yön tutarlı)__ ; etki büyüklüğü tekrarda __değişken (I² yüksek)__

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (tura yazılmaz — aleyhte sütun: kısmi-kompanzasyon %60–86 bandı)
- **Bu çalışmanın zayıflattığı iddia(lar):** (tura yazılmaz — "tam kompanzasyon / zamanla sönümlenme" iddiasını zayıflatır: P=0,415)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** French 2014 (PMID:24510841); Jeffery 2007 (PMID:17597516); Rolls 2007 11-gün (PMID:17557991)
- **Açtığı veri açığı:** (tura yazılmaz — 6 aydan uzun serbest-yaşam porsiyon denemesi yok)

---

## KAYIT 1 — en uzun serbest-yaşam denemesi (6 ay; kısmi-kompanzasyonun tavan örneği)

## KÜNYE
- **Başlık:** Portion size effects on weight gain in a free living setting
- **Yazarlar / yıl / dergi:** French SA, Mitchell NR, Wolfson J, Harnack LJ, Jeffery RW, Gerlach AF, Blundell JE, Pentel PR / 2014 / Obesity (22:1400–1405)
- **DOI / PMID:** 10.1002/oby.20720 / PMID:24510841
- **Tam metne erişildi mi:** kısmi (primer özet + Downsizing 2023 Tablo 1'de çıkarılmış Fig-değeri kollar; primer figler görülmedi)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5a-tarama

## SINIFLANDIRMA
- **D kodu:** D2 (insan, randomize, serbest-yaşam; alım öz-bildirim + ağırlık objektif)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = 400/800/1600 kcal öğle yemeği kutusu (gerçek öğle aralığı); insanda ölçülen aralık = günlük ~1700–2000 kcal; oran = dozlar fizyolojik servis aralığında
- **İlgili katman(lar):** L-davranışsal alım
- **İlgili hipotez kartı/kartları:** H-T288-porsiyon (aleyhte sütun)
- **Rakip model bağlantısı:** M-EBM

## TASARIM
- **Model sistemi:** serbest-yaşayan çalışan yetişkinler (ABD tıp-merkezi çalışanları; yaş ort ~42,6; BKİ ort ~29,8; 60E/112K)
- **n:** toplam 233 ; grup başına ~58 (3 öğle-kutusu kolu + kutusuz kontrol) ; **biyolojik replikat** 233 / teknik replikat —
- **Süre:** 6 ay (hafta-içi maruziyet; ölçümler başlangıç, 1/3/6. ay)
- **Maruziyet / müdahale:** öğle yemeği kutusu ~400 / ~800 / ~1600 kcal; diğer öğünler serbest
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kutusuz kontrol kolu + 400 kcal kolu (düşük-doz referans)
- **Randomizasyon:** var / **Körleme:** katılımcı __yok (açık kutu)__ / uygulayıcı __yok__ / analiz __belirtilmemiş__
- **Birincil sonlanım (önceden belirlenmiş):** öğle enerjisi + toplam günlük enerji + 6-ay ağırlık değişimi
- **Ölçüm yöntemi:** öz-bildirim alım (haftada 3 telefon geri-çağrımı) + tartı (ağırlık)
- **Kayıt (registry) no ve protokol uyumu:** belirtilmemiş (K9 değerlendirilemedi)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (400 kcal kutu) | Müdahale (1600 kcal kutu) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Servis edilen öğle | 413 kcal/kutu | 1604 kcal/kutu | +1191 kcal servis farkı | +288 % | — | Downsizing Tablo 1 (French satırı) |
| Günlük alım (yenen) | 1718 (SE 70) kcal/gün | 1996 (SE 71) kcal/gün | **+278 kcal/gün** | +16 % | toplam-enerji grup farkı **P=0,02** (1600 > 400 ve 800) | Downsizing Tablo 1 |
| Öğle alımı (yenen) | 400-kol referans | 800 ve 1600-kol daha yüksek | — | — | öğle-enerji **P<0,0001** | primer özet |
| 6-ay ağırlık | −0,1 (SE 0,43) kg | +1,1 (SE 0,44) kg | +1,2 kg | — | gruplar-arası **P=0,07** (eşikte); 1600-kol içi kazanım P<0,05 | Downsizing Tablo 1 + primer özet |
| 800 kcal kolu | 1792 (SE 68) kcal/gün; −0,1 (SE 0,42) kg | — | 400-kola karşı +74 kcal/gün; ağırlık farkı ~0 | — | toplam-enerjide 800 vs 400 farkı yok | Downsizing Tablo 1 |

- **Dağılım ölçüsü:** SE (SD'ye çevrilmedi; n~58/kol olduğundan SE≈SD/7,6)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) günlük ~1718 kcal tabanına +278 kcal artı-alım
- **Doz–yanıt (K4):** 3 doz seviyesi (413/821/1604 servis); monotonik DEĞİL (800≈400, sıçrama yalnızca 1600'de) — eşik-benzeri şekil
- **Zaman seyri:** 1/3/6. ay ölçümleri; 1600-kolda kazanım zamanla birikti (ay-içi sönümlenme raporlanmadı)
- **Etki büyüklüğü (standardize):** meta-analitik havuzda (bu çalışma dahil) SMD −0,709
- **Dropout / kayıp veri:** belirtilmemiş
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** kompanzasyon oranı = (1191−278)/1191 = **%76,7 kısmi kompanzasyon** (türetilmiş; primer figde doğrudan raporlanmaz)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 6 aylık en uzun denemede bile 1191 kcal'lik servis farkının 278 kcal'i günlük alıma kalıyor; %77 kompanzasyon VAR ama TAM DEĞİL. Ağırlık +1,1 kg (gruplar-arası P=0,07 — eşikte, kol-içi anlamlı).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Porsiyon etkisi yok" göstermiyor (P=0,02 toplam-enerji farkı var). "Tam kompanzasyon" göstermiyor (%77 ≠ %100).
- **Nedensellik etiketi (K6):** KATKILI · **Gerekçe:** tek-öğün manipülasyonu günlük alımı kısmen ama kalıcı biçimde yükseltiyor; diğer öğünler/günler telafiyi tamamlamıyor
- **Ters nedensellik kontrolü (K7):** uygulanabilir __evet (randomize; maruziyet önce)__ · ayrıştırıcı veri var mı __evet (doz-eşik deseni: yalnızca 1600-kolda net etki)__
- **İnsana çeviri mesafesi:** doğrudan insan, serbest-yaşam; alım öz-bildirime dayalı (araştırmacı-ölçümlü çalışmalara göre etkiyi küçük gösterme eğilimi — meta-alt-grup: −0,374'e karşı −0,804)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Hafta-içi 6 ay 1600 kcal öğle maruziyeti toplam alımı ve ağırlık kazanımını artırdı."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** ağırlık gruplar-arası P=0,07 olduğundan yazar "kazanım" dilini kol-içi teste dayandırır — sınırda; alım etkisi ise sağlam (P=0,02)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** alım öz-bildirimi (geri-çağrım); körleme yok; hafta-sonu maruziyetsiz (seyrelme).
- **İstatistik sorunlar:** ağırlık birincil grup-karşılaştırması P=0,07 (güç sınırda, n~58/kol); çoklu kol karşılaştırması.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** kodlanmadı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var __kısmen (Jeffery 4-hafta ve Rolls 11-gün yön-uyumlu)__ ; etki büyüklüğü tekrarda __benzer (+278 kcal/gün bandı)__

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (tura yazılmaz — kısmi-kompanzasyonun en güçlü sayısal örneği: %76,7)
- **Bu çalışmanın zayıflattığı iddia(lar):** (tura yazılmaz — tam-kompanzasyon kolu: 6 ayda bile net +278 kcal/gün kaldı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Jeffery 2007; Rolls 2007 11-gün; Downsizing meta-analizi
- **Açtığı veri açığı:** (tura yazılmaz — 6 aydan uzun, araştırmacı-ölçümlü serbest-yaşam denemesi yok)

---

## KAYIT 2 — 4-haftalık çapraz-geçiş (kompanzasyon-zaman testi; "zamanla telafi yok")

## KÜNYE
- **Başlık:** Effects of portion size on chronic energy intake
- **Yazarlar / yıl / dergi:** Jeffery RW, Rydell S, Dunn CL, Harnack LJ, Levine AS, Pentel PR, Baxter JE, Walsh EM / 2007 / Int J Behav Nutr Phys Act (4:27)
- **DOI / PMID:** 10.1186/1479-5868-4-27 / PMID:17597516 (PMCID: PMC1929118)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Fig 1 + metin sayıları)
- **Supplement okundu mu:** hayır (yok)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5a-tarama

## SINIFLANDIRMA
- **D kodu:** D2 (insan, within-subject çapraz-geçiş, serbest-yaşam; alım öz-bildirim + ağırlık tartısı)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = 767 vs 1528 kcal ortalama kutu-öğle (gerçek öğle aralığı); insanda ölçülen aralık = günlük ~1875–2153 kcal; oran = fizyolojik
- **İlgili katman(lar):** L-davranışsal alım
- **İlgili hipotez kartı/kartları:** H-T288-porsiyon (aleyhte sütun)
- **Rakip model bağlantısı:** M-EBM

## TASARIM
- **Model sistemi:** ilçe tıp-merkezi çalışanları (ABD; 19 kadın; yaş ort ~33; BKİ ort ~28,9)
- **n:** toplam 19 ; grup başına — (çapraz-geçiş) ; **biyolojik replikat** 19 / teknik replikat haftada 2 telefon geri-çağrımı × 4 hafta
- **Süre:** 2 ay (her koşul 1 ay; haftada 5 gün ücretsiz kutu-öğle)
- **Maruziyet / müdahale:** aynı yemekler, farklı porsiyon (küçük ~767, büyük ~1528 kcal ortalama; %44 yağ)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** küçük-kutu koşulu (within-subject kontrol)
- **Randomizasyon:** var (sıra çaprazlandı; sıra-etkisi yok raporlandı) / **Körleme:** katılımcı __yok__ / uygulayıcı __yok__ / analiz __belirtilmemiş__
- **Birincil sonlanım (önceden belirlenmiş):** öğle alımı + 24-saat alımı + ağırlık değişimi
- **Ölçüm yöntemi:** öz-bildirim (ne kadar yendi + habersiz 24-saat geri-çağrımı) + tartı
- **Kayıt (registry) no ve protokol uyumu:** belirtilmemiş (K9 değerlendirilemedi)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (küçük kutu) | Müdahale (büyük kutu) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Servis edilen öğle | ~767 kcal | ~1528 kcal | +761 kcal | +99 % | — | metin (Yöntem) |
| Öğle alımı (yenen) | 687 kcal | 1019 kcal | **+332 kcal/gün** | +48 % | **P<0,0001** | Fig 1 |
| 24-saat alımı | — | — | **+278 kcal/gün** | — | **P<0,001** | Fig 1 + metin |
| Yağdan gelen % (öğle) | koşula göre farklı değil | — | 0 | — | raporlanan fark yok | metin |
| Ağırlık (1 ay büyük) | — | +0,64 (±1,16) kg | — | — | gözlenen alım farkıyla beklenen düzeyde | metin |
| Ağırlık (1 ay küçük) | +0,06 (±1,03) kg | — | kollar-arası ~+0,58 kg | — | anlamlılık raporlanmadı | metin |

- **Dağılım ölçüsü:** belirtilmemiş (± değerler SD varsayıldı; n=19)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) öğle ~687 kcal tabanına +332; günlük ölçekte +278
- **Doz–yanıt (K4):** 2 doz seviyesi; monotonluk değerlendirilemez
- **Zaman seyri:** "zaman içinde kompanzasyon kanıtı yok" (yazarın Fig 1'e dayalı ifadesi; hafta-içi eğim düz)
- **Etki büyüklüğü (standardize):** meta-havuzda (bu çalışma dahil) SMD −0,709
- **Dropout / kayıp veri:** telefon-geri-çağrım tamamlama %98 (metin)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** öğle telafisi (761−332)/761=%56; günlük telafi (761−278)/761=**%63 kısmi kompanzasyon** (türetilmiş)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 4 haftalık tekrarlı maruziyette büyük porsiyon günlük +278 kcal net bırakıyor; zamanla telafi sinyali yok. %63 kısmi kompanzasyon var ama tam değil.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Kompanzasyon yok" da göstermez (öğle farkının ~yarısı gün içinde kapanıyor). ALEHTE okuma için dürüst tavan: kısmi-telafi oranı, tam-telafi değil.
- **Nedensellik etiketi (K6):** KATKILI · **Gerekçe:** aynı-yemek çapraz-geçiş; sıra-etkisiz; net günlük etki kalıcı ama kısmen sönümlü
- **Ters nedensellik kontrolü (K7):** uygulanabilir __evet__ · ayrıştırıcı veri var mı __evet (zaman-serisinde telafi eğimi yok)__
- **İnsana çeviri mesafesi:** küçük n (19), tek-öğün, öz-bildirim; ancak sıra-kontrollü ve doğal-ortam

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Kronik büyük-porsiyon maruziyeti sürekli artmış alıma yol açabilir ve ağırlık artışına katkıda bulunabilir."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yazar "kompanzasyon kanıtı yok" der; sayı %63 kısmi kapanma içerir — "tam-telafi yok" doğru, "hiç telafi yok" abartı olur

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** n=19 (küçük); yalnızca kadın; alım öz-bildirimi; tek öğün manipülasyonu.
- **İstatistik sorunlar:** ağırlık kollar-arası testi raporlanmadı (0,64'e karşı 0,06; SD>1 — güçsüz).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** kodlanmadı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var __evet (Rolls 11-gün, French 6-ay yön-uyumlu)__ ; etki büyüklüğü tekrarda __+278 kcal/gün bandında tekrarlandı (French ile aynı sayı!)__

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (tura yazılmaz — kısmi kompanzasyon %63)
- **Bu çalışmanın zayıflattığı iddia(lar):** (tura yazılmaz — "zamanla tam telafi" kolu: 4 haftada telafi eğimi yok)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Rolls 2007 11-gün; French 2014
- **Açtığı veri açığı:** (tura yazılmaz — araştırmacı-ölçümlü ≥4-hafta tekrarı yok)

---

## KAYIT 3 — 11-gün tam-sağlanan-diyet (en sıkı telafi testi; "birikimli +4636 kcal")

## KÜNYE
- **Başlık:** The effect of large portion sizes on energy intake is sustained for 11 days
- **Yazarlar / yıl / dergi:** Rolls BJ, Roe LS, Meengs JS / 2007 / Obesity (15:1535–1543)
- **DOI / PMID:** 10.1038/oby.2007.182 / PMID:17557991
- **Tam metne erişildi mi:** kısmi (primer özet sayıları + Downsizing 2023 Tablo 1 kolları; primer figler görülmedi)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5a-tarama

## SINIFLANDIRMA
- **D kodu:** D1 (insan, çapraz-geçiş; TÜM yiyecek+içecek sağlandı, araştırmacı-ölçümlü alım)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = standart porsiyonların %150'si (tüm öğünler); insanda ölçülen aralık = günlük ~2073–3328 kcal; oran = fizyolojik aralıkta %50 artış
- **İlgili katman(lar):** L-davranışsal alım
- **İlgili hipotez kartı/kartları:** H-T288-porsiyon (aleyhte sütun)
- **Rakip model bağlantısı:** M-EBM

## TASARIM
- **Model sistemi:** normal-kilolu ve fazla-kilolu yetişkinler (23 kişi: 10K/13E)
- **n:** toplam 23 ; çapraz-geçiş (2×11 gün, arada 2 hafta yıkama) ; **biyolojik replikat** 23 / teknik replikat 11 gün
- **Süre:** 11 gün/koşul (tüm gıdalar + kalorili içecekler sağlandı)
- **Maruziyet / müdahale:** tüm porsiyonlarda %50 artış (standart vs büyük)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** standart-porsiyon koşulu (within-subject)
- **Randomizasyon:** var (çapraz) / **Körleme:** katılımcı __kısmi (amaç maskeli tasarım)__ / uygulayıcı __belirtilmemiş__ / analiz __belirtilmemiş__
- **Birincil sonlanım (önceden belirlenmiş):** günlük enerji alımı (11-gün seyri + birikimli)
- **Ölçüm yöntemi:** araştırmacı tartımı (sağlanan-tüketilen)
- **Kayıt (registry) no ve protokol uyumu:** belirtilmemiş (K9 değerlendirilemedi)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (standart) | Müdahale (%150 porsiyon) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Günlük alım (tüm grup) | — | — | **+423 (±27) kcal/gün** | — | **P<0,0001**; kadın-erkek farkı yok | primer özet |
| 11-gün birikimli | — | — | **+4636 (±532) kcal** | — | zamanla anlamlı azalma yok | primer özet |
| Erkek günlük (Tablo 1) | 2909 (SE 106) | 3328 (SE 114) kcal/gün | +419 kcal/gün | +14 % | — | Downsizing Tablo 1 |
| Kadın günlük (Tablo 1) | 2073 (SE 97) | 2530 (SE 79) kcal/gün | +457 kcal/gün | +22 % | — | Downsizing Tablo 1 |
| Servis edilen | E:4100/K:3400 kcal/gün | E:6150/K:5100 kcal/gün | +2050/+1700 kcal servis | +50 % | — | Downsizing Tablo 1 |
| Öğün-alt-grubu | tüm öğünler + atıştırmalık-içeceklerde etki | meyve (atıştırmalık) ve sebzede etki YOK | — | — | kategori-etkileşimi raporlandı | primer özet |

- **Dağılım ölçüsü:** SE (n=23; SD≈SE×4,8)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) ~2073–2909 kcal tabanına +423 kcal/gün
- **Doz–yanıt (K4):** tek artış düzeyi (%50); eğim değerlendirilemez (2-gün öncül çalışmada %100 artış %26, %50 artış %16 günlük artış vermişti — tutarlı)
- **Zaman seyri:** 11 gün boyunca etki **azalmadı** (telafi eğimi yok)
- **Etki büyüklüğü (standardize):** meta-havuzda (bu çalışma dahil) SMD −0,709
- **Dropout / kayıp veri:** belirtilmemiş
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** servis-artışı ~+1875 kcal/gün ortalamasına karşı alım-artışı +423 → **~%77 kısmi kompanzasyon** (türetilmiş; örüntü French ile aynı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** En sıkı tasarımda (tüm gıda sağlanan) bile 11 gün boyunca kalıcı +423 kcal/gün; birikimli +4636 kcal. Kısmi telafi ~%77, tam telafi YOK.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Ağırlık göstermiyor (11-gün ağırlık sonlanımı raporlanmadı); 11 günden sonrasına genelleme yapmaz.
- **Nedensellik etiketi (K6):** KATKILI · **Gerekçe:** tam-kontrollü maruziyet + zamana-dayanıklı net etki; ancak tek başına ağırlık-etkisi gösterilmedi
- **Ters nedensellik kontrolü (K7):** uygulanabilir __evet__ · ayrıştırıcı veri var mı __evet (gün-gün seyirde telafi eğimi sıfır; BKİ-durumu etkiyi değiştirmedi)__
- **İnsana çeviri mesafesi:** kısa (11 gün), laboratuvar-destekli besleme; serbest-yaşam karşılığı French/Jef
fery'de mevcut

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Artmış porsiyonlar aşırı-tüketime ve fazla ağırlığa katkıda bulunur kanıtı güçlendi."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** alım-kalıcılığı veriyle tam uyumlu; ağırlık-çıkarımı bu çalışıda ölçülmedi (French/Jef
fery'e atıf gerekir)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** kısa süre; n=23; ağırlık sonlanımı yok; meyve/sebze kategorisinde etki yok (tavan-etkisi olabilir).
- **İstatistik sorunlar:** gün-gün çoklu karşılaştırma düzeltmesi metinde belirtilmemiş.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH destekli (primer kayıt) — veriyi geçersiz kılmaz.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var __evet (Rolls 2-gün öncülü + Kelly 4-gün yön-uyumlu)__ ; etki büyüklüğü tekrarda __+400 kcal bandında__

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (tura yazılmaz — kısmi kompanzasyon ~%77 + 11-gün kalıcılık)
- **Bu çalışmanın zayıflattığı iddia(lar):** (tura yazılmaz — "günler içinde tam telafi" kolu)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Kelly 2009 4-gün; Rolls 2006a/2006b 2-gün
- **Açtığı veri açığı:** (tura yazılmaz — >11 gün tam-sağlanan tasarım yok)

---

## KAYIT 4 — atık-düzeltme kolunun ana kaydı (brüt-arzın ~2,5 kat şişkinliği, Fig-düzeyi)

## KÜNYE
- **Başlık:** Consumers discard a lot more food than widely believed: Estimates of global food waste using an energy gap approach and affluence elasticity of food waste
- **Yazarlar / yıl / dergi:** Verma MvdB, de Vreede L, Achterbosch T, Rutten MM / 2020 / PLoS ONE (15:e0228369)
- **DOI / PMID:** 10.1371/journal.pone.0228369 / PMID:32049964 (PMCID: PMC7015318)
- **Tam metne erişildi mi:** evet (açık erişim; Fig 1–4 + Tablo 1–3 + S1–S3 okundu)
- **Supplement okundu mu:** evet (S1 örnek-veri, S2 Eq-türetimi, S3 R-kodu + Fig 3 verisi)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5a-tarama

## SINIFLANDIRMA
- **D kodu:** D9 (ülke-düzeyi ekolojik enerji-açığı modeli; nedensellik için değil, muhasebe-düzeltmesi için)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = FAO gıda-kullanılabilirliği (arz, kcal/kap/gün); insanda ölçülen aralık = enerji gereksinimi (BMR×PAL, yaş-cinsiyet ağırlıklı); oran = arz/gereksinim ≈ 1,13 (örneklem) → fizyolojik muhasebe aralığında
- **İlgili katman(lar):** L-arz/atık muhasebesi
- **İlgili hipotez kartı/kartları:** H-T288-arz (aleyhte sütun: atık-düzeltme)
- **Rakip model bağlantısı:** M-OBS (gözlemsel arz-zaman-serilerine karşı muhasebe eleştirisi)

## TASARIM
- **Model sistemi:** ülke-düzeyi model (63 ülke örneklem = dünya nüfusunun %67'si; 2001–2005 FAO FBS + 2002–2004 WHS vücut-ağırlığı + ICP 2005 harcama)
- **n:** toplam 63 ülke (regresyon); dünya-tahmini AIC 6095 int.-USD ile dış-örneklem ; **biyolojik replikat** — / teknik replikat —
- **Süre:** kesitsel (2003 merkezli) + 2005/2011 dünya-tahminleri
- **Maruziyet / müdahale:** yok (gözlemsel model); FW = FA − ER (Enerji Eq 1: yaş-cinsiyet katsayılı BMR × PAL)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (muhasebe modeli)
- **Randomizasyon:** yok / **Körleme:** katılımcı __yok__ / uygulayıcı __yok__ / analiz __yok__
- **Birincil sonlanım (önceden belirlenmiş):** tüketici gıda-atığı (kcal/kap/gün) + refah-esnekliği
- **Ölçüm yöntemi:** enerji-açığı hesabı (FAO arzı − metabolik gereksinim); PAL HDI-kategorili (1,4/1,7/2,0)
- **Kayıt (registry) no ve protokol uyumu:** yok (K9 uygulanamaz)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (referans) | Müdahale (model tahmini) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Örneklem enerji gereksinimi (nüfus-ağırlıklı) | — | 2427 kcal/gün/kap | — | — | — | Tablo 1 |
| Örneklem atığı | — | **351 kcal/gün/kap (%13 arz)** | — | — | negatif-FW'li açık-ülkeler hariç | Tablo 1 |
| Küresel atık 2005 | FAO-tabanlı 214 kcal/gün/kap | **526 kcal/gün/kap** | +312 kcal | **×2,46 (faktör >2)** | Tablo 2 katsayılarından (∂FW/∂lnAIC≈576,7) | metin + Tablo 2 |
| Küresel atık 2011 | — | **727 kcal/gün/kap (%25 arz)** | 2005'e +201 kcal | +38 % | ICP-2011 AIC ile | metin + Fig 3 |
| Tüketici-pay: Kummu/FAO | %8 (214/2735 arz) | **%19** (526/atık-pay) | +11 puan | ×2,4 | 2005–2007 penceresi | Tablo 3 + metin |
| ABD 2003 (doğrulama) | Hall: 1400; Buzby: 1249 | **regresyon-tahmini 1482** kcal/gün/kap | Hall'a +82; Buzby'ye +233 | — | ulusal-anketli çalışmayı yakalar | Tablo 3 + metin |
| ABD 2011 | Hic: 1050 | **1572** kcal/gün/kap | +522 | +50 % | yazar: Hic gelişmiş-ülkeyi düşük gösterir | Tablo 3 + metin |
| Çin/Hindistan 2010–11 | Hic: 620/210 | **329/121** kcal/gün/kap | −291/−89 | — | yazar: Hic az-gelişmişte yüksek gösterir | Tablo 3 + metin |
| Refah eşiği | — | **2450 int.-USD/yıl ≈ 6,70 USD/gün/kap** (üzerinde atık hızla yükselir) | — | — | log-doğrusal form | Fig 2 + Tablo 2 |
| Refah-esnekliği (küresel) | 2005: **1,09** (lüks-mal bölgesi) | 2011: **0,79** | −0,30 | — | Fig 4 (Belçika 0,36 … Filipinler 18,14) | Fig 4 + metin |
| Maks/min örneklem | Filipinler +32 | Belçika **1607** kcal/gün/kap | aralık ~1575 | — | — | metin (Tablo 1) |
| Tüketim-esnekliği düzeltmesi (İngiltere 2002) | düzeltmesiz 0,98 | **atık-düzeltmeli 0,81** | −0,17 | — | Eq 3 ayrıştırması | metin |

- **Dağılım ölçüsü:** regresyon SE'leri Tablo 2'de (katsayı-aralığıyla dünya-tahmin bandı kurulabilir — bant bu kayda alınmadı, S1'de mevcut)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) 2005 dünya arzı 2735 kcal/gün/kap (Kummu aktarımı); gereksinim ~2427; atık = fark
- **Doz–yanıt (K4):** tek sürekli doz (ln-AIC); form log-doğrusal; eşik + doygunluk şekli (Fig 4: önce hızlı, sonra yavaş)
- **Zaman seyri:** 2005→2011 artışı +201 kcal/gün/kap (refah-artışıyla atık-artışı)
- **Etki büyüklüğü (standardize):** uygulanamaz (muhasebe modeli)
- **Dropout / kayıp veri:** örneklem-dışı ülkeler (ABD/Avustralya/Kanada dahil değil — regresyonla dış-tahmin yapıldı); çocuklar hariç (<%18); geçimlik-tarım eksik-kapsama (FAO-FBS sınırlaması yazarca kabul edildi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 sol-panel saçılımı (eşik-altı negatif/sıfır atık kümesi); Fig 4 esneklik-atık birlikte-yükselişi (yoksul-ülke esnekliği yüksek ama atık-düzeyi düşük)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Brüt arz sayıları tüketimi **sistematik şişirir**: FAO-tabanlı tüketici-atığı 214 iken enerji-açığı 526 (×2,46); 2011'de arzın %25'i atık. Atık-düzeltmesiz her "arz arttı → alım arttı" okuması ~300–500 kcal/gün yukarı-yanlıdır. Bu, falsifikatörün Kol-B'sini (brüt-arz kolu) sayıyla vurur.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Porsiyon etkisini çürütmez (D9 muhasebe; alım-nedenselliği kurmaz). Negatif-FW'li yoksul ülkeler model-artığıdır (FAO-kapsama + çocuksuz-ER yanlılığı — yazarca kabul).
- **Nedensellik etiketi (K6):** KORELE (muhasebe-modeli; yön iddiası yok) · **Gerekçe:** ülke-kesiti; refah→atık yönü varsayım (eş-anlı)
- **Ters nedensellik kontrolü (K7):** uygulanabilir __hayır (kesitsel model)__ · ayrıştırıcı veri var mı __hayır (panel/zaman-içi test yok)__
- **İnsana çeviri mesafesi:** ülke-ortalaması; bireysel alım çıkarımı yapılamaz (ekolojik-yanılgı yasağı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "FAO tüketici-atığını ciddi düşük gösterir; çoğu ampirik model atığı hesaba katmadığı için tüketimi yukarı-yanlı tahmin eder; 6,70 USD/gün eşiğinde politika dikkati gerekir."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** SDG-12 endeks önerisi politika-jargonu (veri değil); FAO'ya "yanlış" değil "sabit-katsayılı eksik" demek daha doğru (yazarın kendi S-kısıtları)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** FAO-FBS arz verisinin alt-kapsaması (özellikle düşük-gelirli ülkeler); çocuklar hariç ER (genç-nüfuslu ülkelerde atığı yukarı iter); tek PAL-ataması (HDI-kategorili — yazarca "mükemmel değil" kabulü); BW farklı-yıllardan (ör. bazı ülkeler 1986–92).
- **İstatistik sorunlar:** tek açıklayıcılı (ln-AIC) model; eşitsizlik-dağılımı yok (ülke-ortalaması); 2011 tahmini enflasyon-ayarlı değil (yazarca "kaba gösterge" uyarısı).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Hollanda Ekonomi-Bakanlığı hibesi (KB-22-002-005); tasarımda rolü yok beyanı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var __evet (Hic 2016 aynı yöntem-ailesiyle 510 küresel-atık buldu — sayı-uyumlu)__ ; etki büyüklüğü tekrarda __526'ya karşı 510 (2005 vs 2011 penceresiyle uyumlu)__

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (tura yazılmaz — atık-düzeltme eleştirisi: ×2,46 şişkinlik)
- **Bu çalışmanın zayıflattığı iddia(lar):** (tura yazılmaz — atık-düzeltmesiz brüt-arz okumaları; düzeltilmemiş tüketim-esneklikleri örn. 0,98→0,81)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Hic 2016 (PMID:27054575); Hall 2009 (ABD enerji-açığı); Kummu 2012 (FAO-kcal çevirisi)
- **Açtığı veri açığı:** (tura yazılmaz — Türkiye-benzeri geçimlik-tarım ağırlıklı ülkede FAO-kapsama düzeltmeli atık sayısı yok)

---

## KAYIT 5 — küresel-gıda-fazlası (ikincil Fig aktarımı; TASLAK)

## KÜNYE
- **Başlık:** Food Surplus and Its Climate Burdens
- **Yazarlar / yıl / dergi:** Hic C, Pradhan P, Rybski D, Kropp JP / 2016 / Environ Sci Technol (50:4269–4277)
- **DOI / PMID:** 10.1021/acs.est.5b05088 / PMID:27054575
- **Tam metne erişildi mi:** hayır (ACS paywall; PubMed özeti + Verma 2020 Tablo 3/metin ikincil Fig aktarımı) → **kayıt TASLAK, iddia üretmez**
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5a-tarama

## SINIFLANDIRMA
- **D kodu:** D9 (ülke-düzeyi arz-gereksinim farkı; ekolojik)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = FAO arzı; insanda ölçülen aralık = demografik-ağırlıklı gereksinim (~2300–2400); oran = 2010'da arz/gereksinim ≈ 1,20
- **İlgili katman(lar):** L-arz/atık muhasebesi
- **İlgili hipotez kartı/kartları:** H-T288-arz (aleyhte sütun)
- **Rakip model bağlantısı:** M-OBS

## TASARIM
- **Model sistemi:** ülke-düzeyi arz-fazlası modeli (FAO-FBS arzı − demografik/ağırlık/aktivite-ağırlıklı gereksinim)
- **n:** küresel panel (1965–2010 gözlenen + 2050 projeksiyonu)
- **Süre:** 45 yıl gözlenen + projeksiyon
- **Maruziyet / müdahale:** yok (gözlemsel)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok
- **Randomizasyon:** yok / **Körleme:** katılımcı __yok__ / uygulayıcı __yok__ / analiz __yok__
- **Birincil sonlanım (önceden belirlenmiş):** kişi-başı gıda-fazlası (kcal/kap/gün) + ilişkili sera-gazı
- **Ölçüm yöntemi:** arz-gereksinim farkı (üç PAL varyantı)
- **Kayıt (registry) no ve protokol uyumu:** yok (K9 uygulanamaz)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (referans) | Müdahale (tahmin) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Küresel gereksinim (50 yıl) | 2300 kcal/kap/gün | 2400 kcal/kap/gün | +100 | +4 % | — | PubMed özeti (primer fig görülmedi → TASLAK) |
| Küresel fazla (50 yıl) | 310 kcal/kap/gün | **510 kcal/kap/gün** | +200 | +65 % | — | PubMed özeti (TASLAK) |
| 2010 arz/gereksinim | gereksinim = 1,00 | **arz ≈ 1,20 (OECD/geçiş: +%20–50)** | +0,20 | +20 % | — | ACS özeti + ikincil aktarım (TASLAK) |
| Fazla-kcal kütlesi (2010) | — | **1.200 trilyon kcal/yıl ≈ 1,4 milyar kişi × 2370 kcal** | — | — | — | ikincil aktarım (TASLAK) |
| Fazla-sera-gazı | 130 Mt CO2eş/yıl | **530 Mt CO2eş/yıl** | +400 Mt | **+%300'den fazla** | — | PubMed özeti (TASLAK) |
| 2050 projeksiyonu | gereksinim +%2–20 | **fazla 850 kcal/kap/gün'e kadar; sera-gazı 1,9–2,5 Gt CO2eş/yıl** | — | — | senaryo-bağımlı | PubMed özeti (TASLAK) |
| Fazla-bölgeler 2011 (orta-PAL) | açık-bölgeler −120 | **+510 kcal/kap/gün** | — | — | Verma-uyumu: 526 (2005) | Verma Tablo 3 aktarımı (Fig-düzeyi ikincil) |
| ABD 2010 | Verma 1572 | **Hic 1050** kcal/kap/gün (en düşük ABD tahmini) | −522 (yöntem-farkı) | −33 % | eşit-PAL varsayımı aşağı-yanlı (Verma eleştirisi) | Verma metni (ikincil) |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek:** (K8) 2010 küresel ~2400 gereksinime ~510 fazla
- **Doz–yanıt (K4):** HDI-fazla ilişkisi (Fig 4 aktarımı: HDI ile fazla artar) — primer fig görülmedi
- **Zaman seyri:** 1965→2010 fazla +%65; 2050'ye projeksiyon
- **Etki büyüklüğü (standardize):** uygulanamaz
- **Dropout / kayıp veri:** NHS-ağırlık veri-boşlukları ağırlıklı-ortalamayla dolduruldu (Verma 2020 eleştirisi: yıllar-karışık BW)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (primer fig erişimi yok — bu kaydın Fig-kısıtı karşılanmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor (taslak-düzeyi):** Verma'dan bağımsız ikinci yöntem-ailesi aynı büyüklüğü veriyor (~510 vs 526): brüt-arz tüketimi ~300–500 kcal/gün şişirir. Kol-B'yi destekler — AMA bu kayıt tek başına iddia üretmez (primer fig yok).
- **Ne göstermiyor:** Hiçbir porsiyon-kompanzasyon verisi içermez (Kol-A'ya değmez).
- **Nedensellik etiketi (K6):** KORELE (taslak) · **Gerekçe:** ekolojik fark-modeli
- **Ters nedensellik kontrolü (K7):** uygulanabilir __hayır__ · ayrıştırıcı veri var mı __hayır__
- **İnsana çeviri mesafesi:** ülke-ortalaması; sabit-BW projeksiyonu (1965–2050 BW sabit varsayımı — yazar-kısıtı, Verma eleştirisi)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Arz-gereksinim farkı yöntemiyle tüketici-düzeyi atık ülke-ölçeğinde tahmin edilebilir; fazla 2050'ye 850 kcal'e çıkabilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** projeksiyon senaryo-bağımlı; bu kayıtta primer fig doğrulanmadı

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tüm ülkelere eşit-PAL (gelişmişte gereksinimi şişirir→atığı küçük gösterir; az-gelişmişte tersi); yıllar-karışık BW; 2050 BW-sabit varsayımı.
- **İstatistik sorunlar:** belirsizlik bandı bu kayda alınamadı (primer erişim yok).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** kodlanmadı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var __evet (Verma 2020 sayı-uyumlu)__ ; etki büyüklüğü tekrarda __510'a karşı 526__

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (tura yazılmaz — TASLAK: atık-düzeltme yön-uyumu)
- **Bu çalışmanın zayıflattığı iddia(lar):** (tura yazılmaz — yok; Kol-A'ya değmez)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Kummu 2012; Hall 2009
- **Açtığı veri açığı:** (tura yazılmaz — primer-fig erişimiyle TASLAK'tan çıkarılması)

---

## FALSİFİKATÖR İZLEME (T288)

- **Kol-A — "porsiyon/arz etkisi kalıcı değildir, ≥1 haftada tam kompanse olur":** VURULMADI.
  En güçlü aleyhte sayılar bile kısmi-telafide kalır: French %76,7 (6 ay, net +278 kcal/gün P=0,02);
  Jeffery %63 (4 hafta, net +278 kcal/gün P<0,001, telafi-eğimi sıfır); Rolls ~%77 (11 gün, net +423±27
  kcal/gün, azalma yok); meta-marjinal %86 (100→14 kcal, P<0,001) AMA süre-sönümlenmesi yok (P=0,415).
  Lehte dalganın "kalıcılık" sayılarıyla aynı sayılar — aleyhte tavan budur. ≥1-haftalık TAM kompanzasyon: **yok**.
- **Kol-B — "brüt-arz sayıları kayıp-düzeltmesiz şişirilmiştir":** VURULDU.
  Verma (Fig-düzeyi): FAO 214'e karşı enerji-açığı 526 (×2,46); 2011'de arzın %25'i atık (727 kcal);
  ABD-doğrulaması 1482 vs Hall 1400 (yakalar); tüketim-esnekliği 0,98→0,81 düzeltmesi.
  Hic (TASLAK, yön-uyumlu): fazla 310→510; 2010 arz/gereksinim 1,20; sera-gazı 130→530 Mt.
  Sonuç: atık-düzeltmesiz her brüt-arz okuması ~300–500 kcal/gün yukarı-yanlıdır; T288'in arz-kolu
  kayıp-düzeltmesi yapılmadan kullanılamaz.
- **Aleyhte sütunun gövdesi:** Kol-A'da dürüst yenilgi (tam-telafi yok) + Kol-B'de sayısal galibiyet (şişkinlik ×2–2,5).
  K5a yeniden-briefi bu asimetriyle yapılır: kompanzasyon-kolu düşer, atık-düzeltme-kolu yükselir.
