# VA197 ÇÖZÜM-2 TREND İKİZ — TWIN TREND UPDATE (T360/T359 KESİTLERİ-DIŞI) — TASLAK

> Round: T375 VA-197 AJAR-resolution-2 · twin trend update
> Kural: figures+supplements only, never abstracts. Abstracttan veri alınmadı.
> Ölçütler: ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI + KESİT-AYRIMI-İKİZ uygulandı.
> Durum: **TASLAK** (REST doğrulanamadı — Fig yok)

---

## ARAMA KÜNYESİ (tek arama — exactly ONE search string)

- **Arama dizesi (değiştirilmeden):**
  `TITLE_ABS:(("STEP-1" OR NWCR OR "Look AHEAD") AND TITLE_ABS:(regain OR plateau) AND TITLE_ABS:(obesity))`
- **Kaynak:** Europe PMC REST (search)
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22STEP-1%22%20OR%20NWCR%20OR%20%22Look%20AHEAD%22%29%20AND%20TITLE_ABS%3A%28regain%20OR%20plateau%29%20AND%20TITLE_ABS%3A%28obesity%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** doğrulanamadı (unverified)
- **Tarih:** 2026-11-05 (UTC)
- **REST yanıtı:** `{"errCode":503,"errMsg":"Search service is temporarily unavailable. Please retry later."}` — webfetch 503 + curl.exe 503, aynı tekil sorgu; ek sorgu çalıştırılmadı.
- **Tam metne erişildi mi:** hayır (arama hizmeti yanıt vermedi → yalnızca arama kaydı, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / literature-swarm-T375-VA197-cozum2
- **Kapsam dışı (KESİT-AYRIMI-İKİZ):** T360 ve T359 kesitleri bu ikiz kayda dahil edilmedi; omurga va197 / T360 / T359 kayıtları yeniden okunmadı.

---

## SINIFLANDIRMA

- **D kodu:** belirlenemedi (Fig yok)
- **E kodu:** belirlenemedi
- **İlgili katman(lar):** belirlenemedi
- **İlgili hipotez kartı/kartları:** yok (gather-only; iddia-defteri/ledger/synthesis/INDEX'e dokunulmadı)
- **Rakip model bağlantısı:** yok

## TASARIM

- **Model sistemi:** arama kaydı — uygulanamaz
- **n:** 0 (taranan first-25 = 0, hizmet kesintisi nedeniyle)
- **Süre:** —
- **Maruziyet / müdahale:** —
- **Kontrol grubu:** —
- **Randomizasyon / Körleme:** —
- **Birincil sonlanım:** —
- **Ölçüm yöntemi:** ÖLÇÜM-TAVANI: yalnızca Fig/Tab + supplement ölçümleri geçerli; abstract cümlesi ölçüm sayılmaz — bu kayıtta Fig ölçümü yok.
- **Kayıt no / protokol uyumu (K9):** —

---

## VERİ ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (yok — Fig doğrulanmadı) | — | — | — | — | — | — |

- **Dağılım ölçüsü:** belirlenemedi
- **Baz değer (baseline) ve mutlak ölçek (K8):** belirlenemedi
- **Doz–yanıt (K4):** —
- **Zaman seyri:** —
- **Etki büyüklüğü (standardize):** —
- **Dropout / kayıp veri:** —
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok

### İlk-25 tarama (first-25 screen)

- **Hedef:** first-25 kaydın başlık/özet-dışı Fig/supplement taraması — yapılamadı.
- **Neden:** Europe PMC REST 503 (2026-11-05); hitCount ve liste alınamadı.
- **Taranan:** 0/25
- **Dahil edilen Fig-verili çalışma:** 0
- **Dışlanan:** 0 (liste yok)
- **Not:** Abstractlar kural gereği tarama-dışı bırakıldı; abstracttan sayım yapılmadı.

### Eklemli sayım (EKLEMLİ≠AYRI)

- **joint-count (eklemli):** 0 (unverified — pending re-query)
- **Ayrı sayım:** bu kayda yazılmadı (EKLEMLİ≠AYRI: eklemli ve ayrı sayımlar karıştırılmadı)
- **Gerekçe:** Fig doğrulanmadan eklemli sayım üretilemez; ÖLÇÜM-TAVANI aşılmadı.

---

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** hiçbir şey (doğrulanmış Fig verisi yok).
- **Ne göstermiyor:** regain/plateau/obesity kesişiminde STEP-1/NWCR/Look AHEAD trendi hakkında Fig-temelli sonuç üretilemez.
- **Nedensellik etiketi (K6):** belirlenemedi (Fig yok) · **Gerekçe:** K6 yalnızca Fig/Tab ölçümüne verilir.
- **Ters nedensellik kontrolü (K7):** uygulanabilirliği belirlenemedi; ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** değerlendirilemedi.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** alınmadı (kural: never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemedi.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** arama hizmeti kesintisi (503) — tekrar sorgu gerekli.
- **İstatistik sorunları:** yok (veri yok).
- **Finansman / çıkar çatışması (K11):** —
- **Tekrarlanabilirlik (K10):** yok.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (gather-only)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (liste alınamadı)
- **Açtığı veri açığı:** REST hitCount + first-25 Fig/supplement taraması bekliyor (T360/T359 dışı, tekil sorgu korunarak).
