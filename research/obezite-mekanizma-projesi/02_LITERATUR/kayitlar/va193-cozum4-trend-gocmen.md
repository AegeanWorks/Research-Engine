# VA-193 ÇÖZÜM-4 — TREND GÖÇMEN TARAMASI (T385)

> **TASLAK** — Figür/supplement doğrulanmadı; abstract kanıt olarak kullanılmadı. Yalnızca toplama (gather-only).
> **Kural:** figür+supplement only, never abstracts. Abstract cümleleri VERİ değildir.
> **Kapsam:** Exactly ONE search string (aşağıda). SEÇİM-TAVANI + EKLEMLİ≠AYRI uygulandı.
> Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.

---

## ARAMA KÜNYESİ

- **Tur:** T385 VA-193 AJAR-resolution-4 — migrant trend update
- **Tek arama stringi (verbatim, exactly ONE):**
  - `TITLE_ABS:(("migrant" OR migration) AND TITLE_ABS:(trend OR generation) AND TITLE_ABS:(obesity OR BMI))`
- **REST URL (Europe PMC, canonical):**
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22migrant%22%20OR%20migration%29%20AND%20TITLE_ABS%3A%28trend%20OR%20generation%29%20AND%20TITLE_ABS%3A%28obesity%20OR%20BMI%29%29&format=json&pageSize=25`
- **Alternatif yürütme denemeleri (aynı stringin normalize çevirisi, kayıt dışı ek string yok):**
  - OpenAlex `search=migrant migration trend generation obesity BMI` → 2026-11-05 HTTP 429
  - PubMed ESearch `db=pubmed&term=(migrant[Title/Abstract] OR migration[Title/Abstract]) AND (trend[Title/Abstract] OR generation[Title/Abstract]) AND (obesity[Title/Abstract] OR BMI[Title/Abstract])` → 2026-11-05 HTTP 500
  - Europe PMC yukarıdaki URL → 2026-11-05 HTTP 503
- **hitCount:** Doğrulanamadı (REST erişimi 2026-11-05 sandbox'tan başarısız: 503/429/500). Uydurulmadı. TASLAK gerekçesi.
- **Tarih / kaydeden:** 2026-11-05 / T385 swarm-worker (cozum4-trend-gocmen)
- **Tam metne erişildi mi:** hayır (bu kayıt için Fig taraması yapılmadı → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md`

## SEÇİM-TAVANI + EKLEMLİ≠AYRI

- **SEÇİM-TAVANI:** İlk-25 ile sınırlı; 25 dışı tarama yok, zincir-atıf genişletmesi yok, yeni string yok.
- **EKLEMLİ≠AYRI:** Joint = göçmenlik/süre/kuşak eğrisi İLE obezite/BMI aynı Fig/Tab'da eklemli verilmiş (örn. kuşağa/süreye göre BMI dağılımı, trend-BMI joint plot). Ayrı marjinaller (sadece göçmen N + ayrı obezite prevalansı, joint dağılım yok) sayılmaz.
- **Figür kuralı:** Abstract başlıkları yalnızca tarama listesidir; K6/K7 ve joint-count yalnızca Fig/Tab ile doğrulanır. Fig yok → joint-verified = 0.

---

## KÜNYE (şablon uyumu — bu dosya tek çalışma değil, tarama kaydıdır)

- **Başlık:** VA-193 cozum4 trend-gocmen taraması (migrant trend update)
- **Yazarlar / yıl / dergi:** — (tarama kaydı, tek makale değil)
- **DOI / PMID:** — (aşağıda aday listesi, kanıt değil)
- **Tam metne erişildi mi:** hayır → **TASLAK**
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T385

## SINIFLANDIRMA

- **D kodu:** D0 (tarama kaydı; çalışma sınıflaması yok)
- **E kodu:** — · **Gerekçe:** doz yok; tarama kaydı
- **İlgili katman(lar):** — (VA-193 omurga okunmadı)
- **İlgili hipotez kartı/kartları:** — (gather-only, atama yok)
- **Rakip model bağlantısı:** — (yok)

## TASARIM

- **Model sistemi:** N/A (literatür taraması)
- **n:** hedef ilk-25; bu turda fallback ile 10 başlık listelendi (25/25 REST doldurulamadı)
- **Süre:** —
- **Maruziyet / müdahale:** — (tarama)
- **Kontrol grubu:** —
- **Randomizasyon / Körleme:** —
- **Birincil sonlanım:** joint-count (Fig-verified)
- **Ölçüm yöntemi:** Fig/Tab okuması (yapılmadı → TASLAK)
- **Kayıt no / protokol uyumu:** —

---

## VERİ (sayılar; yorum yok)

| # | Aday (başlık-kaynak) | Üç kavram başlıkta var mı? (migrant/migration + trend/generation + obesity/BMI) | Fig joint doğrulandı mı? | Kaynak (Fig/Tab) |
|---|---|---|---|---|
| 1 | Generational Trends in BMI/Obesity, NLAAS 2002–2003 (PMC2156071) | evet (aday) | hayır | Fig yok (okunmadı) |
| 2 | Jäger et al. 2022, Ann Epidemiol — 1st/2nd-gen BMI/obesity, SOEP n=64,089 | evet (aday) | hayır | Fig yok |
| 3 | Afro-Caribbean migration timing + obesity, Ethn Health 2026 | evet (aday) | hayır | Fig yok |
| 4 | Duration of US residence + obesity, NHIS 2019/2021–2024, Ann Intern Med | evet (aday) | hayır | Fig yok |
| 5 | Obesity in Migrant Populations review, IDOSR JES 2026 | evet (aday) | hayır | Fig yok |
| 6 | Obesity among immigrants umbrella review, Public Health Nutr 2026 | evet (aday) | hayır | Fig yok |
| 7 | Rural-urban migration + DBM/overweight-obesity, DHS 29 LMIC | evet (aday) | hayır | Fig yok |
| 8 | Impact of migration on body weight review (Brazil/CSP, PRISMA) | evet (aday) | hayır | Fig yok |
| 9 | HELIUS trends obesity/adiposity ethnic groups, BMJ Public Health 2026 | evet (aday) | hayır | Fig yok |
| 10 | Yi rural-to-urban duration + overweight/obesity, 2015 Sichuan | evet (aday) | hayır | Fig yok |
| 11–25 | REST ilk-25'in kalanı doldurulamadı (API 503/429/500) | bilinmiyor | hayır | — |

- **Dağılım ölçüsü:** — (Fig yok)
- **Baz değer (K8):** — (Fig yok)
- **Doz–yanıt (K4):** — (Fig yok)
- **Zaman seyri:** — (Fig yok)
- **Etki büyüklüğü (standardize):** — (Fig yok)
- **Dropout / kayıp veri:** — (tarama kaydı)
- **Raporlanan ama tabloda olmayan:** yok (abstract kullanılmadı)

**Özet sayılar:**
- REST hitCount: doğrulanamadı (2026-11-05)
- Ekranlanan: 10/25 (fallback web taraması; REST ilk-25 değil)
- **joint-count (Fig-verified, EKLEMLİ): 0**
- joint-aday (başlık-düzeyi, kanıt değil): 10 — Fig beklenir

## VERİDEN ÇIKARDIĞIMIZ

- **Ne gösteriyor:** Fig-verified joint = 0; bu kayıt tek başına eğilim lehine/aleyhine Fig kanıtı sunmuyor.
- **Ne göstermiyor:** Başlık-düzeyi adaylık (10/10) eğilim kanıtı değildir; abstract'tan etki büyüklüğü, nedensellik, doz-yanıt okunmaz.
- **Nedensellik etiketi (K6):** KORELE (Fig yokluğunda üst sınır; GEREKLİ/YETERLİ/KATKILI/İZİN VERİCİ verilemez) · **Gerekçe:** Fig/Tab doğrulanmadan nedensellik etiketi yükseltilemez.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil; ayrıştırıcı veri yok (Fig yok) · seçim/sağlıklı-göçmen etkisi Fig ile test edilmedi.
- **İnsana çeviri mesafesi:** — (çalışma kaydı değil)

## YAZAR İDDİASI (ayrı tutulur, veri değildir)

- **Abstract/Discussion'da ne iddia ediliyor:** Okunmadı / kullanılmadı (kural: never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemez (TASLAK) · **Fark nerede:** Fig yok.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** REST hitCount alınamadı; ilk-25 REST ekranı tamamlanamadı; fallback 10 başlık REST yerine geçmez.
- **İstatistik sorunları:** joint-count Fig olmadan 0; başlık sayımı etki tahmini değildir.
- **Finansman / çıkar çatışması (K11):** — (tarama)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok; REST yeniden denemesi gerekir.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** — (gather-only; iddia-defteri yazılmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yukarıdaki 10 aday Fig/Supplement kuyruğu (öncelik: HELIUS 2026, NHIS duration 2026, umbrella 2026, Yi migrant) — okuma bu kayda dahil değil.
- **Açtığı veri açığı:** REST hitCount + ilk-25 Fig joint taraması eksik.

---
*Durum: TASLAK (Fig-verified joint = 0; REST hitCount doğrulanmadı). Do not promote to Fig without Fig/Tab + supplement read.*
