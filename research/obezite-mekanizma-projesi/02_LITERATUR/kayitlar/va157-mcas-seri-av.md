# ÇALIŞMA KAYDI — va157-mcas-seri-av (ARAMA KAYDI)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (prevalans/insidans/zaman-serisi).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/registry-kaydından gelir; abstract cümlesi veri değildir. Tam metne erişilemeyen bulgu TASLAKTIR, iddia üretmez.

## KÜNYE
- **Başlık:** MCAS prevalans/insidans/zaman-serisi var mı? (ulusal-kayıt, claims, sentinel-ağ + ICD/tanı-tarihçesi)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; aday PMID'ler VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; 4 kritik PMID Europe PMC EXT_ID ile doğrulandı, geri çekilme/düzeltme bayrağı yok)
- **Tam metne erişildi mi:** kısmi (açık-erişim özetler + Consensus-2 PDF + JACI-IP açık-erişim özeti; Fig/Tab yeniden açılmadı)
- **Supplement okundu mu:** uygulanmaz
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-157 seri-avı

## SINIFLANDIRMA
- **D kodu:** yok (veri içermez — arama kanıtı) · **E kodu:** yok
- **İlgili katman(lar):** immün/mast-hücresi ekseni (kesin katman eşleşmesini ana oturum yapar)
- **İlgili hipotez kartı/kartları:** H37 (içerik bu turda yeniden okunmadı, ana oturum eşleştirir)
- **Rakip model bağlantısı:** ana oturum eşleştirir (klonal mastositoz serileri rakip-karıştırıcı olarak ELENDİ, aşağıda)

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=core) + web; damga tarihi 2026-11-04
- **n:** ana sorgu 172 isabet; alt-sorgu (registry/claims/sentinel/time-series) 3 isabet
- **Süre:** tek-günlük kesit (2026-11-04)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:("mast cell activation syndrome" OR MCAS) AND TITLE_ABS:(prevalence OR incidence OR epidemiology OR "time trend")`
  alt-sorgu (aynen):
  `TITLE_ABS:"mast cell activation syndrome" AND (TITLE_ABS:registry OR TITLE_ABS:claims OR TITLE_ABS:sentinel OR TITLE_ABS:"time trend" OR TITLE_ABS:"time series")`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 38056692, 35364617, 32324159, 22041891) + web (ICD-10 kapsam/yürürlük + tanı-tarihçesi)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) MCAS etiketli prevalans/insidans/zaman-serisi (ulusal-kayıt, claims, sentinel-ağ; ≥2 zaman noktası Fig/Tab), (b) K8 (mutlak + baz + payda) Fig/Tab/registry-kaydından, (c) klonal mastositoz/KIT-D816V serileri MCAS-serisi SAYILMAZ (ayrı sayılır)
- **Ölçüm yöntemi:** başlık-özet taraması + aday özet kontrolü + PMID Europe PMC doğrulaması (geri çekilme notu taraması)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana sorgu isabeti | — | 172 kayıt (2026-11-04 Europe PMC REST) — NOT: "MCAS" kısaltma gürültülü (mosaic chromosomal alterations, major congenital abnormalities vb. konu-dışı isabetler içerir) | — | — | — | Europe PMC REST (hitCount=172, pageSize=25, core) |
| Uygun MCAS zaman-serisi (ulusal-kayıt/claims/sentinel, ≥2 zaman noktası) | beklenen ≥1 | 0 (sıfır) | − | − | — | bu kayıt (tarama) |
| Alt-sorgu isabeti | — | 3 kayıt, 0 uygun (PMID 41700025: "sentinel case" = TEK vaka sunumu, seri değil; diğer 2: konu-dışı) | — | — | — | Europe PMC REST (hitCount=3) |
| En yakın isabet-1 | — | Zaghmout ve ark. JACI-IP 2024;12:753-761 (PMID 38056692, doğrulanmış): tek-merkez retrospektif kohort, n=703 (şüpheli mast-hücre bozukluğu, Karolinska); 31 iMCAS (%4,4 = 31/703), 13 cMCAS | 31/703 iMCAS | %4,4 (kohort-içi) | — | özet (Fig/Tab yeniden açılmadı → K1'e göre oran TASLAK sayılır, iddia üretmez) |
| En yakın isabet-2 | — | Buttgereit ve ark. Allergy 2022;77:2794-2802 (PMID 35364617, doğrulanmış): prospektif gerçek-yaşam, n=100 şüpheli; 2 doğrulanmış (%2 = 2/100) | 2/100 | %2 (kohort-içi) | — | özet (kohort kesiti, zaman-serisi değil) |
| Paydasız %17 tahmini | — | Afrin ve ark. Consensus-2, Diagnosis (Berl) 2020 (PMID 32324159, doğrulanmış) + Weinstock vaka serisi n=8 (PMID 38003876, doğrulanmış): "%17'ye kadar" tahmini; payda/yöntem YOK | — | — | — | yazar iddiası (VERİ değil; bkz. YAZAR İDDİASI) |
| Derleme hükmü | — | PMC11212760 derleme: "MCAS epidemiyolojisi yetersiz; MMAS/iMCAS insidans-prevalansı bilinmiyor" | — | — | — | derleme metni (birincil veri değil) |
| ICD-10 kapsamı | — | D89.40 mast-hücre aktivasyonu, tanımlanmamış (MCAS, NOS içerir); grup D89.4 altında D89.41 monoklonal / D89.42 idiyopatik / D89.43 sekonder / D89.44 herediter alfa-triptazemi / D89.49 diğer; Excludes1: sistemik/kutanöz mastositoz, mast-hücreli lösemi/sarkom | — | — | — | SEER/ICD-10-CM kayıtları (web) |
| ICD-10 yürürlüğü | — | ABD ICD-10-CM FY2017 sürümü, yürürlük 1 Eki 2015 (reimbursement 1 Eki 2015'ten itibaren zorunlu); öneri: 19-20 Mar 2014 Koordinasyon toplantısı, AAAAI + Mastocytosis Society | — | — | — | SEER + Mast Cell Action özeti (web) |
| Tanı-tarihçesi | — | 2010 Akin/Valent/Metcalfe önerisi (JACI) → 2011 Molderings alternatifi (J Hematol Oncol) → 2012 Valent konsensüsü Int Arch Allergy Immunol (PMID 22041891, doğrulanmış) → 2019 güncellemesi → 2020 Afrin Consensus-2 (PMID 32324159, doğrulanmış). Yani 2020 öncesi TEK standart YOK, iki-hatlı bölünmüş standart vardı | — | — | — | web + PMID doğrulama |
| Klonal-ayrım (ELENENLER) | — | Sistemik-mastositoz / KIT-D816V klonal prevalans/insidans serileri (örn. derlemede geçen 1,5-7,9/100.000 kişi-yılı mastositoz insidansı) MCAS-serisi DEĞİLDİR — ayrı sayıldı, MCAS-hükmüne taşınmadı | — | — | — | derleme metni (klonal, elendi) |
| PMID doğrulama | 4/4 bulundu | 38056692, 35364617, 32324159, 22041891 — Europe PMC EXT_ID ile doğrulandı; geri çekilme/düzeltme bayrağı YOK (4/4) | — | — | — | Europe PMC REST 2026-11-04 |

- **Dağılım ölçüsü:** uygulanmaz (seri yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** popülasyon tabanı YOK. Kohort-içi mutlaklar: 31/703 (Zaghmout) ve 2/100 (Buttgereit) — bunlar sevk-kohortu oranlarıdır, popülasyon prevalansı değildir; paydasız %17 tahmini K8'i karşılamaz.
- **Doz–yanıt (K4):** uygulanmaz
- **Zaman seyri:** ≥2 zaman noktalı MCAS serisi 172+3 isabette YOK. **Z1-kuralı:** 2020-sonrası başlayan herhangi bir seri kırılma-öncesini kapsamaz → Z1 kapısı açmaz (hükümde belirtildi).
- **Etki büyüklüğü (standardize):** hesaplanamaz (seri yok)
- **Dropout / kayıp veri:** tarama %100 (172 ana + 3 alt-sorgu başlığı; aday özetleri okundu); tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan seri kaçmış olabilir)
- **Raporlanan ama tabloda olmayan veriler:** provoke-edilmemiş anafilakside %27 iMCAS alt-oranı (sekonder özet kaynaklı) — birincil Fig/Tab doğrulanmadı → TASLAK, tabloya alınmadı
- **T241 omurgası:** Tian-2025 / Chmelař-2016 / Zhang-2019 / triptaz-serileri bu turda YENİDEN OKUNMADI (görev emri). Zincir onlara varırsa iddia-no 942-943'e bağlanır (ana oturum bağlar).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-04 itibarıyla, tarama kapsamında MCAS etiketli ulusal-kayıt / claims (ICD-tabanlı) / sentinel-ağ ZAMAN-SERİSİ YOK. En yakın kanıtlar tek-merkez sevk-kohort kesitleridir (31/703; 2/100) — popülasyon serisi değildir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "MCAS sıklığı değişmedi" DEĞİLDİR; yalnızca seri-kanıt yok. Kohort-içi %4,4 / %2 oranları popülasyon prevalansı olarak OKUNAMAZ. Paydasız %17 tahmini VERİ değildir.
- **Nedensellik etiketi (K6):** uygulanmaz (seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanmaz; ayrıştırıcı veri yok. NOT: ICD-kodunun 2015'ten beri varlığı, kod-varlığı = tanı-kararlılığı DEĞİLDİR (iki-hatlı kriter bölünmesi 2020'ye kadar sürdü) → kod-tabanlı geriye-dönük serilerde sınıflama-kayması riski not edilir, veri olmadan yön iddia edilmez.
- **İnsana çeviri mesafesi:** uygulanamaz (seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Consensus-2 hattı "MCAS prevalan, popülasyonun %17'sine kadar" tahminini savunur; derleme hattı (Valent/consensus-1) MCAS'ı "nadir/heterojen, epidemiyolojik verisi yetersiz" çerçeveler. Zaghmout yazarları iMCAS'ı "nadir" (%4,4 kohort-içi) ve anafilaksi-archetype olarak yorumlar.
- **Veriyle uyumlu mu:** %17 tahmini K1/K8'i karşılamaz (payda + Fig/Tab yok) → veri değil, iddia olarak ayrıldı. Kohort oranları kendi paydasında tutarlı, popülasyona genellenemez. **Fark nerede:** tahmin (paydasız) ile kohort-kesit (sevk-paydalı) aynı ölçekte konuşulamaz.
- **Z1-hüküm notu:** 2020-sonrası başlayan bir seri bulunsaydı bile kırılma-öncesini kapsamayacağından Z1 kapısı açmazdı; mevcut durumda açılacak kapı da seri de YOK.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + web; tam-metin madenciliği yok (başlığında sinyal taşımayan seri kaçmış olabilir); "MCAS" kısaltma gürültüsü (mozaik-kromozomal vb.) taramayı kirletir — gerçek MCAS isabetleri elle ayıklandı; ICD claims-serisi için claims-veritabanı (örn. MarketScan/Optum) doğrudan taranmadı.
- **İstatistik sorunlar:** uygulanmaz (seri yok); kohort oranlarına CI hesaplanmadı (iddia üretilmiyor).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** yok (arama kaydı).
- **Tekrarlanabilirlik (K10):** sorgu dizeleri + tarih (2026-11-04) + hitCount (172 / 3) bu kayıtta; Europe PMC REST ile tekrarlanabilir.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (yok — seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** (yok — ana oturum doldurur; NOT: paydasız %17 popülasyon-prevalans iddiasına karşı fren kaydı olarak kullanılabilir)
- **942'ye bağ:** T241 omurgası (Tian-2025/Chmelař-2016/Zhang-2019/triptaz-serileri) yeniden okunmadı; zincir onlara varırsa iddia-no 942-943'e bağlanır (ana oturum bağlar).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Zaghmout T ve ark. JACI-IP 2024 (PMID 38056692, doğrulanmış, açık-erişim) — Fig/Tab K8 çıkarımı için ADAY (tam-metin Fig/Tab bu turda açılmadı); Buttgereit T ve ark. Allergy 2022 (PMID 35364617, doğrulanmış) — prospektif kesit adayı; Valent P ve ark. Int Arch Allergy Immunol 2012 (PMID 22041891) + Afrin LB ve ark. Diagnosis 2020 (PMID 32324159) — tanı-tarihçesi adayı.
- **Açtığı veri açığı:** ICD-kodlu (D89.40-D89.43, 1 Eki 2015'ten beri) claims-tabanlı MCAS insidans/prevalans/zaman-serisi + ulusal-kayıt/sentinel seri YOK; bu açık kapatılmadan VA-157 kırılma-hükmü kurulamaz.
