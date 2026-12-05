# VA-174 SERİ / BİYOMONİTORİNG TARAMASI — L2 ARAMA KAYDI

## KÜNYE
- **Kayıt:** `va174-tbt-seri-biyomonitoring.md`
- **Tarih / tur:** 2026-11-04 / VA-174 seri (TUR-335 L2 altoturumu)
- **Kapsam:** İnsan-dokusunda organotin zaman-serisi + biyomonitoring taraması; tek arama-dizesi görevi
- **Atanmış sorgu (verbatim):** `TITLE_ABS:(organotin OR tributyltin OR TBT) AND TITLE_ABS:(trend OR "time series" OR biomonitoring OR NHANES OR serum OR urine)`
- **Kaynak:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`), `resultType=lite/core`, 2026-11-04
- **Dönen / isabet:** **251** (tam L2 dizesi); daraltılmış kontroller: `trend OR biomonitoring OR NHANES` → 95; `serum OR urine OR biomonitoring` (organotin OR tributyltin) → 162
- **Tam metne erişildi mi:** hayır — bu kayıt tarama kaydıdır; tek makale kaydı değil → **taslak, iddia üretmez**
- **Supplement okundu mu:** hayır
- **Kaydeden:** VA-174 L2 swarm (seri/biyomonitoring)

## SINIFLANDIRMA
- **D kodu:** D0 (tarama/kayıt; etki tahmini yok)
- **E kodu:** E4 (insan-dokusunda ≥2-noktalı seri yok; matriks+yöntem+dönem+n dörtlüsü Fig/Tab düzeyinde tamamlanamadı)
- **İlgili katman(lar):** L2 (maruziyet-trendi / biyomonitoring)
- **İlgili hipotez kartı/kartları:** H13 (T258 omurgası)
- **Rakip model bağlantısı:** yok (maruziyet-trendi kaydı; model testi değil)

## TASARIM
- **Model sistemi:** Literatür taraması; insan-dokusu (kan/serum/yağ/plasenta/kordon/idrar) ≥2-zaman-noktalı seri arandı (TUR-335 §0 operasyonel tanım).
- **n:** Tarama n = 251 başlık/özet (ilk 25 + daraltılmış ilk 10'arlık pencereler tarandı); Fig/Tab düzeyine inen insan-serisi adayı = 0.
- **Süre / dönem:** Sorgu tarih-filtresi yok; IMO-2008 takvim yorumu tur-içi (§VERİDEN ÇIKARDIĞIMIZ).
- **Maruziyet / müdahale:** yok (gözlemsel tarama).
- **Kontrol grubu:** yok.
- **Randomizasyon / körleme:** uygulanamaz.
- **Birincil sonlanım (önceden belirlenmiş):** Matriks + yöntem + dönem + n dörtlüsünü taşıyan insan-dokusu zaman-serisi adayı var mı?
- **Ölçüm yöntemi:** Europe PMC REST `hitCount` + başlık/özet taraması; adaylarda Fig/Tab dörtlü kontrolü.
- **Kayıt no / protokol uyumu:** TUR-335 L2; T258 omurgası yeniden okunmadı (aynı Fig'e ikinci iddia yazılmadı).

## VERİ
| Sorgu / kalem | Sayı | Kaynak |
|---|---|---|
| L2 tam dize `TITLE_ABS:(organotin OR tributyltin OR TBT) AND TITLE_ABS:(trend OR "time series" OR biomonitoring OR NHANES OR serum OR urine)` | **251 isabet** | Europe PMC REST, 2026-11-04 |
| Daraltma `trend OR biomonitoring OR NHANES` | 95 isabet | aynı gün, lite |
| Daraltma `serum OR urine OR biomonitoring` | 162 isabet | aynı gün, lite |
| İnsan-dokusunda ≥2-noktalı organotin serisi (matriks+yöntem+dönem+n tam) | **0 (bulunamadı)** | başlık/özet + Fig/Tab izi |
| Ekolojik/deniz-ürünü trendi (vekil-tavanı, insan köprüsü değil) | 3 kayıt | aşağıda |

- **Dağılım ölçüsü:** uygulanamaz (tarama sayımı).
- **Baz değer ve mutlak ölçek (K8):** İnsan serisi yok; ekolojik bazlar: Schøyen 2019 Norveç kıyısı 1991–2017 dogwhelk imposex+TBT serisi; Jiang 2026 Hong Kong deniz-ürünü toplam organotin %73,2–95,7 azalma (2017 yasak sonrası); Galante-Oliveira 2026 Portekiz kıyısı TBT-persistansı (kalıntı-trend, insan-dokusu değil).
- **Doz–yanıt (K4):** yok.
- **Zaman seyri:** IMO AFS Konvansiyonu kabul 05.10.2001, yürürlük 17.09.2008; uygulama-yasağı 01.01.2003, tam-yasak 01.01.2008 (IMO resmî sayfası).
- **Etki büyüklüğü (standardize):** yok.
- **Dropout / kayıp veri:** uygulanamaz.
- **Raporlanan ama tabloda olmayan:** NHANES notu — NHANES rutin panelinde speciye organotin (TBT/DBT) yok; ölçülen toplam kalay (ICP-MS): NHANES 2011–2014 N=5.163 (yetişkin 3.522 + çocuk 1.641), total-Sn saptanma %87,05 yetişkin / %91,29 çocuk, medyan 0,42 µg/L yetişkin; tür-ayrımı yok. Iowa idrar çalışması (2019): 50 örnekte DBT yalnızca 2/50; TBT geri-kazanımı plastik kapta düşer (GC-PFPD). Kannan 1999 (alıntı): 1998 ABD kanında MBT %53 / DBT %81 / TBT %70 — tarihsel tek-nokta, seri değil.
- **T258 yeniden-okuma izi:** Grün 2014 PMID 24388195; Sousa 2017 PMID 27621089; Tinkov 2019 PMID 30458368 — Europe PMC REST `EXT_ID` ile 3/3 bulundu; kayıtlarda `retraction` pubType/geri-çekme notu yok. TUR-258 §7'deki 10/10 PMID taraması (0 geri-çekilmiş) aynen korunur; bu turda yeniden iddia çıkarılmadı.

## VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Atanmış L2 dizesi 251 dönüyor; ilk-pencere taramasında insan-dokusunda dörtlüyü (matriks+yöntem+dönem+n) taşıyan zaman-serisi **yok**. Dönenler hayvan/in-vitro (serum-albümin/transferrin bağlanma, sıçan serumu), akut zehirlenme olgu-serisi ve ekolojik trendler (imposex, deniz-ürünü, kıyı-sedimanı).
- **Ne göstermiyor:** İnsan TBT-trendi + obezite ortak-serisi yok; IMO-2008 sonrası insan-dokusu düşüş-trendi bu sorguda kurulamıyor. Ekolojik düşüş (Jiang %73–95) insan-maruziyet düşüşü demek değil (vekil-tavanı).
- **Nedensellik etiketi (K6):** KORELE bile değil — seri yok; hüküm `olası/veri yok` tavanında.
- **Ters nedensellik (K7):** uygulanamaz (seri yok).
- **İnsana çeviri mesafesi:** NHANES total-Sn ≠ organotin; speciye-TBT NHANES panelinde rutin değil. Iowa 2/50 DBT bulgusu bankalanmış idrarın TBT-biyobelirteci olarak zayıf olduğunu gösterir.

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** Yok — bu dosya tarama kaydı; tek makale yazar-iddiası taşınmadı.
- **Veriyle uyumlu mu:** uygulanamaz.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik:** Başlık/özet (`TITLE_ABS`) sorgusu tam-metinde geçen serileri kaçırabilir; Fig/Tab düzeyi yalnızca adaylarda kontrol edildi (aday=0). Tam-metne inilmedi.
- **İstatistik:** `hitCount` gün-içi değişebilir; 251 sayısı sorgu-anlık izdir.
- **Finansman / çıkar çatışması (K11):** taranmadı (tarama kaydı).
- **Tekrarlanabilirlik (K10):** Sorgu-dizesi + tarih + `hitCount` verildi; Europe PMC REST ile tekrarlanabilir.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (taslak tarama; iddia üretmez).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (yokluk-hükmü TUR-335 kapanışında verilir).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Schøyen 2019 PMID 30497665 (1991–2017 Norveç imposex+TBT, vekil); Jiang 2026 PMID 41666618 (Hong Kong deniz-ürünü düşüşü, vekil); Galante-Oliveira 2026 PMID 41931907 (Portekiz persistansı, vekil); NHANES total-Sn 2011–2014 (PMC6082152) + Iowa idrar (PMC6664795) — panel/not düzeyi.
- **Açtığı veri açığı:** VA-174 falsifikatörüne L2-bacağı notu: insan-dokusu TBT zaman-serisi `bulunamadı`; NHANES speciye-paneli yok; IMO-2008 insan-trendi kurulamadı. T258 omurgasına dokunulmadı.
