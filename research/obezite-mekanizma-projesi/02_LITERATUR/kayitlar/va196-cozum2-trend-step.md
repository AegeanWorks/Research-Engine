# VA-196 ÇÖZÜM-2 TREND STEP — STEP/NWCR TREND UPDATE (T374 VA-196 AJAR-resolution-2) — TASLAK

> **DURUM: TASLAK** — REST doğrulanamadı (hitCount yok); figür + supplement doğrulanmadı; abstracttan iddia üretilmez.
> Gather-only. Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.
> Omurga va196 kayıtları ve T359 yeniden okunmadı; yeni dosya.
> Kural: figures+supplements only, never abstracts. Template: `99_SABLONLAR/calisma-kaydi.md`.
> Ölçüt: ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI + KESİT-AYRIMI (SURMOUNT-4-tekrar-yok).
> **SURMOUNT-4 KESİTİ YASAK** — o kâğıda dokunulmadı; dönse bile sayılmaz / açılmadı.

---

## KÜNYE (arama-tur kaydı — tek-çalışma değil)
- **Tur:** T374 VA-196 AJAR-resolution-2 STEP/NWCR trend update (çözüm-2)
- **Tam metne erişildi mi:** hayır (arama-tur kaydı → **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 (UTC) / literature swarm worker
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md` (VERİ bölümü boş — tek-çalışma sayısı yok)

## SINIFLANDIRMA
- **D kodu:** belirlenemedi (joint doğrulanmadı)
- **E kodu:** belirlenemedi · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat
- **İlgili katman(lar):** belirlenemedi
- **İlgili hipotez kartı:** yok (gather-only)
- **Rakip model bağlantısı:** yok

---

## ARAMA — EXACTLY ONE STRING
- **Search string (tek, değiştirilmedi):**
  `TITLE_ABS:(("STEP 4" OR "STEP-1" OR NWCR) AND TITLE_ABS:(regain OR plateau) AND TITLE_ABS:(obesity))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22STEP%204%22%20OR%20%22STEP-1%22%20OR%20NWCR%29%20AND%20TITLE_ABS%3A%28regain%20OR%20plateau%29%20AND%20TITLE_ABS%3A%28obesity%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** doğrulanamadı (TASLAK)
- **Tarih (UTC):** 2026-11-05
- **Deneme notu:** Europe PMC REST `503 Search service is temporarily unavailable` (curl.exe + webfetch, 2026-11-05); NCBI E-utilities eşdeğer Title araması `500` döndü — geçici servis arızası. HitCount, API `version`, `cursorMark` alınamadı.
- **pageSize:** 25 · **resultType:** core · **cursorMark:** alınamadı (ilk sayfa açılamadı)

---

## TARAMA — İLK 25 (açılamadı — TASLAK)
| # | EuropePMC ID | Yıl | Başlık | Dergi | DOI | Eleme gerekçesi (figür bakılmadı) |
|---|---|---|---|---|---|---|
| 1–25 | — | — | — (REST 503 → pencere açılamadı) | — | — | Taranamadı; abstract kanıt sayılmaz; figür/supplement okunmadı |

Not: Eleme yapılamadı. REST erişilemeyince başlık+meta ön-tarama yürütülemedi. SURMOUNT-4 kesiti yasak olduğundan, servis dönse bile SURMOUNT-4 kaydı bu turda açılmayacak / sayılmayacaktı (KESİT-AYRIMI, SURMOUNT-4-tekrar-yok).

---

## VERİ (tek-çalışma sayısı yok — boş)
| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek (K8):** yok
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** yok
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı)

## VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Hiçbir şey (REST + figür doğrulanmadı).
- **Ne göstermiyor:** Abstract/title eşleşmesi joint sayılmaz (EKLEMLİ≠AYRI); hitCount tek başına kanıt değildir.
- **Nedensellik etiketi (K6):** belirlenemedi · **Gerekçe:** aynı-popülasyon STEP/NWCR×regain/plateau×obesity joint figürü görülmedi; ÖLÇÜM-TAVANI uygulanamadı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi **hayır (bu turda)** ; ayrıştırıcı veri var mı **yok** — figür/supplement kontrolü gerekir.
- **İnsana çeviri mesafesi:** değerlendirilemedi (TASLAK).

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** kayda geçirilmedi (figures+supplements only, never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Bu kayıt arama-tur kaydı; tek-çalışma metodoloji değerlendirmesi yapılmadı. Europe PMC `TITLE_ABS` araması başlık+abstract indeksler; figür içeriğini garanti etmez — servis dönerse STEP-4 / STEP-1 / NWCR + regain/plateau + obesity üçlüsünde false-positif beklenir; joint sayımı figür görülmeden 0 kalır.
- **İstatistik sorunları:** yok (veri yok).
- **Finansman / çıkar çatışması (K11):** bakılmadı.
- **Tekrarlanabilirlik (K10):** REST URL + tarih ile tekrarlanabilir; sonuç kümesi tarih-bağımlı; bu turda hitCount alınamadığı için tekrar REST gerektirir.

## EKLEMLİ-SAYIM (ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI + KESİT-AYRIMI)
- **joint-count (Fig-düzeyinde doğrulanmış):** 0 (doğrulanmadı — TASLAK)
- **Figür-kontrol adayı (sayılmadı):** 0 — pencere açılamadı; aday yok.
- **ÖLÇÜM-TAVANI uygulaması:** uygulanamadı (figürde doğrudan kilo-trajektori — valide tartı/DXA + regain/plateau tanımı — ve adiposity ölçümü ayrımı yapılamadı; öz-bildirim/abstract sayılmaz).
- **EKLEMLİ≠AYRI uygulaması:** ayrı popülasyon / ayrı yayın / ayrı zaman-kesiti joint sayılmaz; aynı-kökende STEP/NWCR×regain/plateau tabakalı obesity joint tablo/figürü şartı aranacaktı — pencere açılamadığı için test edilemedi.
- **KESİT-AYRIMI uygulaması (SURMOUNT-4-tekrar-yok):** SURMOUNT-4 kesiti yasak; bu turda SURMOUNT-4 kaydı dönse dahi açılmadı / sayılmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK, iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (bu turda pencere açılamadı)
- **Açtığı veri açığı:** STEP-4 / STEP-1 / NWCR + regain/plateau + obesity üçlüsünün aynı-köken joint figürüyle gösterilmesi açığı sürüyor; REST tekrarı gerekli

## SONRAKİ ADIM (bu turda yapılmadı)
1. REST 503 geçince aynı exact string ile tekrar dene (hitCount + ilk-25 + cursorMark).
2. Dönen ilk-25'te SURMOUNT-4 hariç başlık/meta ön-tarama; adaylarda tam-metin figür + supplement joint kontrolü.
3. Gerekirse cursorMark ile pencere-dışı tarama (bu tur kapsam dışı — exactly ONE string, first-25 screen).
