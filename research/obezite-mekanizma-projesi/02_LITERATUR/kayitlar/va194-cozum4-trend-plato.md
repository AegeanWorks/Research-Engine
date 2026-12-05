# VA-194 ÇÖZÜM-4 — TREND PLATO TARAMASI (T386)

> **TASLAK** — Figür/supplement doğrulanmadı; abstract kanıt olarak kullanılmadı. Yalnızca toplama (gather-only).
> **Kural:** figures+supplements only, never abstracts. Abstract cümleleri VERİ değildir.
> **Kapsam:** Exactly ONE search string (aşağıda). ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI uygulandı.
> Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.

---

## ARAMA KÜNYESİ

- **Tur:** T386 VA-194 AJAR-resolution-4 — plateau trend update
- **Tek arama stringi (verbatim, exactly ONE):**
  - `TITLE_ABS:(("weight regain" OR plateau) AND TITLE_ABS:(trend) AND TITLE_ABS:(obesity))`
- **REST URL (Europe PMC, canonical):**
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22weight%20regain%22%20OR%20plateau%29%20AND%20TITLE_ABS%3A%28trend%29%20AND%20TITLE_ABS%3A%28obesity%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** Doğrulanamadı (REST 2026-11-05 ~09:13 UTC denemesinde HTTP 503; sayı uydurulmadı). TASLAK gerekçesi.
- **Tarih / kaydeden:** 2026-11-05 / T386 swarm-worker (cozum4-trend-plato)
- **Tam metne erişildi mi:** hayır (bu kayıt için Fig taraması yapılmadı → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md`

## ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI

- **ÖLÇÜM-TAVANI:** İlk-25 ile sınırlı; 25 dışı tarama yok, zincir-atıf genişletmesi yok, yeni string yok. Abstract cümlesi ölçüm değildir; yalnızca Fig/Tab sayıları VERİ'dir. Ölçümsüz kayıt TASLAK kalır.
- **EKLEMLİ≠AYRI:** Joint = weight-regain/plato eğrisi İLE obezite aynı Fig/Tab'da eklemli verilmiş (örn. zamana göre kilo-geri-alım / plato-trend joint plot, kilo-zaman eğrisi + obezite kategorisi joint dağılımı). Ayrı marjinaller (sadece plato N + ayrı obezite prevalansı, joint dağılım yok) sayılmaz.
- **Figür kuralı:** Abstract başlıkları yalnızca tarama listesidir; K6/K7 ve joint-count yalnızca Fig/Tab ile doğrulanır. Fig yok → joint-verified = 0.

---

## KÜNYE

- **Başlık:** VA-194 cozum4 trend-plato taraması (plateau trend update)
- **Yazarlar / yıl / dergi:** — (tarama kaydı, tek makale değil)
- **DOI / PMID:** — (tarama kaydı)
- **Tam metne erişildi mi:** hayır → **TASLAK**
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T386

## SINIFLANDIRMA

- **D kodu:** D0 (tarama kaydı; çalışma sınıflaması yok)
- **E kodu:** — · **Gerekçe:** kullanılan doz = — ; insanda ölçülen aralık = — ; oran = — kat
- **İlgili katman(lar):** — (VA-194 omurga okunmadı; gather-only)
- **İlgili hipotez kartı/kartları:** — (gather-only, atama yok)
- **Rakip model bağlantısı:** — (yok)

## TASARIM

- **Model sistemi:** N/A (literatür taraması)
- **n:** hedef ilk-25; bu turda sonuç alınamadı (REST 503)
- **Süre:** —
- **Maruziyet / müdahale:** — (tarama)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** —
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __
- **Birincil sonlanım (önceden belirlenmiş):** joint-count (Fig-verified)
- **Ölçüm yöntemi:** Fig/Tab okuması (yapılmadı → TASLAK)
- **Kayıt (registry) no ve protokol uyumu:** — (K9 — yok; tarama kaydı)

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3):
- [ ] yok (insan literatür taraması)

Hücre çalışması ise (§3.4):
- [ ] yok (insan literatür taraması)

## ARAMA — TEK SORGU (exactly ONE search string)

- **Kullanılan sorgu (verbatim, tek sorgu; başka sorgu çalıştırılmadı):**
  `TITLE_ABS:(("weight regain" OR plateau) AND TITLE_ABS:(trend) AND TITLE_ABS:(obesity))`
- **REST URL (denenen, encode edilmiş):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22weight%20regain%22%20OR%20plateau%29%20AND%20TITLE_ABS%3A%28trend%29%20AND%20TITLE_ABS%3A%28obesity%29%29&format=json&pageSize=25&resultType=core`
- **Tarih (UTC):** 2026-11-05 ~09:13 UTC
- **hitCount:** Doğrulanamadı — REST `503` döndürdü (webfetch non-2xx). Sayı yazılmadı.
- **İlk-25 tarama:** Yapılamadı (servis 503; sonuç listesi alınamadı). İlk-25 başlık/PMID tablosu boş bırakıldı — uydurulmadı.
- **Joint-count (EKLEMLİ≠AYRI):** Sayılamadı (TASLAK; eklemli/ayrı ayrımı sonuç listesi olmadan yapılamaz; Fig-verified = 0).

| # | Başlık | Yazar/yıl | PMID | Not |
|---|---|---|---|---|
| 1–25 | (sonuç alınamadı — 503) | — | — | tarama tekrarlanacak |

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (yok — figures+supplements only; abstract'tan sayı alınmadı) |  |  |  |  |  |  |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — yok)
- **Doz–yanıt (K4):** kaç doz seviyesi ___ ; monotonik mi ___ ; eğrinin şekli ___
- **Zaman seyri:** ___
- **Etki büyüklüğü (standardize):** —
- **Dropout / kayıp veri:** ___ % ; nasıl ele alınmış —
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** — (figür okunmadı; abstract'tan okuma yapılmadı)

**Özet sayılar:**
- REST hitCount: doğrulanamadı (2026-11-05, 503)
- Ekranlanan: 0/25 (REST ilk-25 alınamadı)
- **joint-count (Fig-verified, EKLEMLİ): 0**
- joint-aday (başlık-düzeyi, kanıt değil): 0 — Fig beklenir

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** Hiçbir şey (bugün sonuç alınamadı; TASLAK). Fig-verified joint = 0; bu kayıt tek başına plato-trend lehine/aleyhine Fig kanıtı sunmuyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Trend var/yok yönünde hiçbir çıkarım yapılamaz; 503 = yokluk kanıtı değildir. Başlık sayımı (yok) etki tahmini değildir.
- **Nedensellik etiketi (K6):** verilemez (TASLAK) · **Gerekçe:** doğrulanmış Fig/Tab ölçümü yok; GEREKLİ/YETERLİ/KATKILI/İZİN VERİCİ/KORELE verilemez.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil; ayrıştırıcı veri yok (Fig yok) · plato/geri-alım yönü Fig ile test edilmedi.
- **İnsana çeviri mesafesi:** — (çalışma kaydı değil)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** — (kural: never abstracts; doldurulmadı)
- **Veriyle uyumlu mu:** değerlendirilemez (TASLAK) · **Fark nerede:** Fig yok.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** Servis kesintisi (Europe PMC REST 503, 05.11.2026). Sorgudaki iç-içe `TITLE_ABS:` sarmalı Europe PMC sözdiziminde atipik; servis dönünce sorgunun aynen mi yoksa normalize edilerek mi tekrarlanacağı koordinatöre sorulmalı — bu kayıtta tek-sorgu kuralı gereği alternatif denenmedi.
- **İstatistik sorunları:** hitCount yok; joint-count Fig olmadan 0.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** — (tarama)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok; REST yeniden denemesi gerekir.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** — (gather-only; iddia-defterine işlenmedi — kural gereği dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** — (tarama yapılamadı)
- **Açtığı veri açığı:** Europe PMC 503 çözülünce aynı verbatim sorguyla hitCount + ilk-25 + joint-count tamamlanacak.

---
*Durum: TASLAK (Fig-verified joint = 0; REST hitCount doğrulanmadı). Do not promote to Fig without Fig/Tab + supplement read.*
