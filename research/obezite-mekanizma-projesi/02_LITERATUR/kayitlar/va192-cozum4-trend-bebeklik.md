# VA-192 ÇÖZÜM-4 (T384) — TREND SERİSİ: BEBEKLİK / DOĞUM KOHORTU — TASLAK (doğrulanamadı)

> Round: T384 VA-192 AJAR-resolution-4 (Dabelea TASLAK + Richmond-null; T377 bağlamı) — Task A: trend series.
> Yöntem: figures+supplements only, never abstracts. ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI + ERİŞİM-TAVANI uygulandı.
> Durum: **TASLAK** — Europe PMC REST 05.11.2026 bugün 503 döndü; hitCount + first-25 tarama doğrulanamadı. Sayı uydurulmadı.

---

## KÜNYE
- **Başlık:** Trend serisi taraması — bebeklik/doğum kohortu + trend + obezite/adipozite (Europe PMC TITLE_ABS)
- **Yazarlar / yıl / dergi:** — (seri taraması; tek çalışma değil)
- **DOI / PMID:** — (seri taraması)
- **Tam metne erişildi mi:** hayır (seri taraması; yalnızca arama çıktısı hedeflendi → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / literature swarm worker (T384 VA-192 cozum4 Task A)

## SINIFLANDIRMA
- **D kodu:** D0 (seri taraması; tek çalışma sınıflandırması yok)
- **E kodu:** — · **Gerekçe:** kullanılan doz = — ; insanda ölçülen aralık = — ; oran = — kat
- **İlgili katman(lar):** — (tek çalışma yok)
- **İlgili hipotez kartı/kartları:** — (TASLAK; kart bağlanmadı)
- **Rakip model bağlantısı:** — (TASLAK)

## TASARIM
- **Model sistemi:** insan popülasyonu hedefli literatür taraması (birth cohort / infant + trend + obesity/adiposity, başlık+özet alanı)
- **n:** toplam ___ ; grup başına ___ ; **biyolojik replikat** ___ / teknik replikat ___
- **Süre:** —
- **Maruziyet / müdahale:** — (tarama; müdahale yok)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** —
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __
- **Birincil sonlanım (önceden belirlenmiş):** Europe PMC hitCount + ilk-25 başlık/özet taraması + joint-count (EKLEMLİ≠AYRI: eklemli tasarım sayımı ayrı grup sayımıyla birleştirilmez)
- **Ölçüm yöntemi:** Europe PMC REST `search` (resultType=core, pageSize=25) — doğrudan ölçüm yok; ÖLÇÜM-TAVANI: abstract cümlesi veri sayılmaz
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] yok (insan literatür taraması)

Hücre çalışması ise (§3.4):
- [ ] yok (insan literatür taraması)

## ARAMA — TEK SORGU (exactly ONE search string)
- **Kullanılan sorgu (verbatim, tek sorgu; başka sorgu çalıştırılmadı):**
  `TITLE_ABS:(("birth cohort" OR infant) AND TITLE_ABS:(trend) AND TITLE_ABS:(obesity OR adiposity))`
- **REST URL (denenen, encode edilmiş):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:((%22birth%20cohort%22%20OR%20infant)%20AND%20TITLE_ABS:(trend)%20AND%20TITLE_ABS:(obesity%20OR%20adiposity))&format=json&pageSize=25&resultType=core`
- **Tarih (UTC):** 2026-11-05 ~08:55–09:10 UTC
- **hitCount:** Doğrulanamadı — REST her iki denemede de `{"errCode":503,"errMsg":"Search service is temporarily unavailable. Please retry later."}` döndürdü (curl.exe + webfetch; ikinci deneme verbatim outer-TITLE_ABS sarmalı ile). Sayı yazılmadı.
- **İlk-25 tarama:** Yapılamadı (servis 503; sonuç listesi alınamadı). İlk-25 başlık/PMID tablosu boş bırakıldı — uydurulmadı.
- **Joint-count (EKLEMLİ≠AYRI):** Sayılamadı (TASLAK; eklemli/ayrı ayrımı sonuç listesi olmadan yapılamaz).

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

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Hiçbir şey (bugün sonuç alınamadı; TASLAK).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Trend var/yok yönünde hiçbir çıkarım yapılamaz; 503 = yokluk kanıtı değildir.
- **Nedensellik etiketi (K6):** verilemez (TASLAK) · **Gerekçe:** doğrulanmış ölçüm yok.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi ___ ; ayrıştırıcı veri var mı ___ (TASLAK — veri yok)
- **İnsana çeviri mesafesi:** —

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** — (kural: never abstracts; doldurulmadı)
- **Veriyle uyumlu mu:** — · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Servis kesintisi (Europe PMC REST 503, 05.11.2026). Sorgudaki iç-içe `TITLE_ABS:` sarmalı Europe PMC sözdiziminde atipik; servis dönünce sorgunun aynen mi yoksa normalize edilerek mi tekrarlanacağı T384 koordinatörüne sorulmalı — bu kayıtta tek sorgu kuralı gereği alternatif denenmedi.
- **İstatistik sorunları:** hitCount yok; joint-count yok.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** —
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı ___ ; etki büyüklüğü tekrarda ___

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (TASLAK; iddia-defterine işlenmedi — kural gereği dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** — (tarama yapılamadı)
- **Açtığı veri açığı:** Europe PMC 503 çözülünce aynı verbatim sorguyla hitCount + ilk-25 + joint-count tamamlanacak.

## ERİŞİM-TAVANI NOTU
- ERİŞİM-TAVANI: erişilemeyen sonuç = veri yok. Bu kayıt TASLAK kalır; ledger/Z/sentez/iddia-defteri/INDEX'e taşınmadı (kural gereği dokunulmadı).
