# VA-174 ÇÖZÜM — Organotin Trend Güncelleme (T368 AJAR)

> T368 swarm işçisi — tek sorgu kaydı. Figür+supplement only; abstract asla kullanılmadı.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` iskeleti üzerine arama-kaydı uyarlaması.
> Durum: **TASLAK** (tam metin/figür doğrulanmadı → iddia üretmez).

---

## KÜNYE
- **Başlık:** VA-174 organotin trend update — joint (trend ∩ obesity/BMI) taraması
- **Yazarlar / yıl / dergi:** — (arama kaydı; tek çalışma değil)
- **DOI / PMID:** — (hit yok; liste boş)
- **Tam metne erişildi mi:** hayır → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (hit yok; `hasSuppl` taraması yapılamadı; içerik açılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T368-literatür-swarm (VA-174)
- **Arama dizesi (verbatim, tek sorgu):** `TITLE_ABS:(organotin AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(organotin%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI))&format=json&pageSize=25&resultType=core`
- **hitCount:** 0
- **REST tarihi:** 2026-11-04 (Europe PMC v6.9)
- **Not:** Europe PMC `TITLE_ABS` iç-içe yazım gevşek parse ediliyor; buna rağmen bu sorgu 0 hit döndürdü → ham hitCount şişik değil, boş. Joint hükmü yine yalnızca başlık-strict + fig/supplement gerektirirdi (uygulanacak kayıt yok).

## SINIFLANDIRMA
- **D kodu:** D0 — arama kaydı (tek çalışma sınıflaması yok; TASLAK)
- **E kodu:** — · **Gerekçe:** doz yok; oran hesaplanmadı
- **İlgili katman(lar):** L-taraması (VA-174 organotin ekseni, trend kolu)
- **İlgili hipotez kartı/kartları:** — (joint yok → kart bağlanmadı)
- **Rakip model bağlantısı:** —

## TASARIM
- **Model sistemi:** Europe PMC REST `search`, `pageSize=25`, `resultType=core`
- **n:** toplam 0 ; taranan 0 ; **biyolojik replikat** — / teknik replikat —
- **Süre:** — (kesitsel arama anı)
- **Maruziyet / müdahale:** — (organotin; TBT dahil başlıkta görülmedi — hit yok)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** —
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** joint-count = başlıkta üç bloğu birden taşıyan + figür/supplementte trend ∩ obesity/BMI'yi EKLEMLİ veren kayıt sayısı
- **Ölçüm yöntemi:** başlık + REST metadata (`hasSuppl`, `hasPDF`, `inPMC`) — abstract okunmadı (okunacak kayıt yok)
- **Kayıt (registry) no ve protokol uyumu:** — (K9 uygulanamaz)

### Tasarım kontrol listesi
- Hayvan/hücre listesi uygulanamaz (arama kaydı; hit yok).
- Kural: **figür+supplement only; abstract asla veri değildir** → abstracttan gelen hiçbir cümle veri sayılmadı (taranacak abstract da yok).

## VERİ  ⟵ *sayılar buraya; yorum yok*

| # | PMID | Yıl | Başlık (kısaltılmış) | hasSuppl | Trend? (başlık) | Obesity/BMI? (başlık) | EKLEMLİ? |
|---|---|---|---|---|---|---|---|
| (hit yok — ilk-25 boş) | — | — | — | — | — | — | — |

- **Dağılım ölçüsü:** uygulanamaz (arama kaydı; hit yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** — (figür açılmadı)
- **Doz–yanıt (K4):** — · monotonik — · şekil —
- **Zaman seyri:** —
- **Etki büyüklüğü (standardize):** —
- **Dropout / kayıp veri:** — (0 hit; cursor yok — tek-sorgu/ilk-25 kuralı gereği taranacak ek kayıt yok)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (figür açılmadı — kural gereği boş bırakıldı)
- **Supplement bayrağı özeti:** hit yok → `hasSuppl` özeti yok.
- **joint-count (EKLEMLİ):** **0 / 0** (hit 0; başlık-strict; figür/supplement doğrulaması yok)
- **AYRI sayımı (bilgi amaçlı, kanıt sayılmaz):** 0 (ayrı kol da yok)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Verilen tek sorgu Europe PMC'de 0 hit döndürüyor; ilk-25 taramasında üç bloğu (organotin + trend/"time series" + obesity/BMI) birden başlıkta taşıyan **sıfır** kayıt var. Boş sonuç yokluk kanıtı değil, yalnızca bu strict başlık kesişiminde taranacak aday yok demektir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** 0 hit, organotin–obezite ilişkisinin yokluğunu göstermez; ayrı trend + ayrı kohort-bağlantısı bu sorguda ölçülmedi ve toplanıp joint sayılmaz. hitCount=0 tek başına kanıt değildir.
- **MARUZİYET-TAVANI (uygulandı):** Uygulanacak kayıt yok. Fig doğrulanmadan `kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat` doldurulamaz → tavan işletilemedi → TASLAK. Organotin vekil/biyomonitoring tavanı bu kayıtta hükme bağlanmadı.
- **EKLEMLİ≠AYRI (uygulandı):** joint yalnızca aynı kayıt/figür/supplement içinde trend + obesity/BMI'yi birlikte verirse sayılır. Bu taramada aday yok → 0 eklemli; ayrı kol toplamı joint sayılmaz.
- **Nedensellik etiketi (K6):** değerlendirilemez — gerekçe: eklemli figür yok; başlık taraması nedensellik taşımaz (hit yok).
- **Ters nedensellik kontrolü (K7):** uygulanamaz — gerekçe: ayrıştırıcı veri yok (prospektif/negatif-kontrol figürü açılmadı; aday yok).
- **İnsana çeviri mesafesi:** — (TASLAK; mesafe kurulmadı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** OKUNMADI (kural: abstract asla veri/iddia kaynağı değildir; bu kayda alınmadı; hit yok).
- **Veriyle uyumlu mu:** değerlendirilemez · **Fark nerede:** figür/supplement doğrulanmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Europe PMC `TITLE_ABS` iç-içe sorgu gevşek eşleşebiliyor; bu sorguda 0 hit dönmesi strict kesişimin darlığını yansıtıyor olabilir — başlık-dışı (özet/MeSH) trend + obezite birliktelikleri bu sorguda yakalanmaz (tek-sorgu kuralı gereği ek sorgu açılmadı); (2) figür/supplement doğrulaması yok.
- **İstatistik sorunları:** joint-oran 0/0; CI/hesap yok.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (TASLAK; hit yok).
- **Tekrarlanabilirlik (K10):** REST URL + hitCount + tarih yukarıda; aynı URL yeniden çalıştırılabilir. Bağımsız tekrar yok.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (TASLAK; joint 0)
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (TASLAK; yokluk kanıtı değil, doğrulanmamış tarama)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** YOK (bu sorguda aday çıkmadı)
- **Açtığı veri açığı:** organotin trend ∩ obesity/BMI eklemli figür/supplement yok (bu sorguda 0/0); başlık-dışı tarama bu kaydın kapsamı dışında bırakıldı.

---
*Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadı (toplama-only). Omurga va174 kayıtları yeniden okunmadı; yalnızca bu yeni dosya yazıldı.*
