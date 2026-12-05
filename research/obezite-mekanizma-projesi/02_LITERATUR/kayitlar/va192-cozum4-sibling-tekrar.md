# ÇALIŞMA KAYDI — va192-cozum4-sibling-tekrar (T384 VA-192 AJAR-resolution-3+) — TASLAK

> **Durum: TASLAK** — tam-metin Fig/Supplement doğrulaması YAPILMADI; Europe PMC REST servis-hatası (503) nedeniyle hit-listesi alınamadı. Fig-seviyesi tekrar iddiası üretmez.
> **Tek sorgu (exactly ONE search string):** `(maternal AND TITLE_ABS:(offspring) AND TITLE_ABS:(obesity) AND TITLE_ABS:(sibling OR diabetes))`
> **REST URL:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(maternal%20AND%20TITLE_ABS:(offspring)%20AND%20TITLE_ABS:(obesity)%20AND%20TITLE_ABS:(sibling%20OR%20diabetes))&format=json&pageSize=25&resultType=core`
> **hitCount:** alınamadı (Europe PMC `errCode 503 "Search service is temporarily unavailable"` — 2026-11-05, iki deneme: webfetch + curl) · **tarih:** 2026-11-05 · **kaydeden:** T384 va192-cozum4 sibling-tekrar işçisi
> **SONUÇ: repeat-found? HAYIR (Fig-seviyesinde) — repeat-YOK (TASLAK).** Fig-doğrulanmış bağımsız sibling-dirençli sinyal YOK (omurga/T377/T370/T355 dışı).
> **Kural:** figures+supplements-only. Abstract/özet cümleleri VERİ değildir; bu kayda abstract-sayısı alınmadı.
> **SIBLING-TAVANI:** her hit'e uygulanır (within/between-oranı + Hausman-fark; yalnızca Fig/Tab-seviyesinde sibling-dirençli sinyal hüküm doğurur; Fig görülmeden TAVAN-değerlendirilemez → tekrar sayılmaz). Bu kayıtta hit-listesi alınamadığı için 0/0 uygulandı.
> **Sorgu-dışı okuma yok:** omurga/T377/T370/T355 yeniden okunmadı; ledger/Z/sentez/iddia/INDEX'e dokunulmadı.

---

## KÜNYE
- **Başlık:** Sibling-replikasyon avı — sorgu-kümesi kaydı (tek-string tarama; tek-çalışma kaydı değil; T384 VA-192 cozum4)
- **Yazarlar / yıl / dergi:** — (arama-kaydı; yazar-yok)
- **DOI / PMID:** — (hit-listesi alınamadı; bu kayıt kendisi PMID/DOI taşımaz)
- **Tam metne erişildi mi:** hayır (hiçbir hit'in tam-metni açılmadı; REST 503) → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T384 va192-cozum4 sibling-tekrar işçisi

## SINIFLANDIRMA
- **D kodu:** D0 (arama-kaydı; insan gözlensel tarama; tek-çalışma D-kodu verilmedi)
- **E kodu:** E-kapsam dışı · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat
- **İlgili katman(lar):** L1 (popülasyon fenotipi kapısı; sibling-kolu — kod senteze dokunmadan not)
- **İlgili hipotez kartı/kartları:** yazılmadı (sentez ekibince)
- **Rakip model bağlantısı:** yazılmadı

## TASARIM
- **Model sistemi:** Europe PMC REST `TITLE_ABS` taraması (tek-string); 2026-11-05'te servis 503 döndü, küme alınamadı
- **n:** toplam hit bilinmiyor (REST 503) ; taranan 0 ; Fig-doğrulanan 0 ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün tarama denemesi (2026-11-05); izlem-yok
- **Maruziyet / müdahale:** sorgu: maternal-maruziyet + offspring + obesity + sibling/diabetes (başlık/özette)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** SIBLING-TAVANI referansı: within-kardeş vs between-aile (Fig-seviyesinde aranır; bu kayıtta hesaplanamadı)
- **Randomizasyon:** yok (arama-kaydı) · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** Fig-seviyesinde, omurga/T377/T370/T355-DIŞI bağımsız sibling-dirençli offspring-adiposite/obezite sinyali (within≈between, Hausman-farksız) — doğrulanmadı
- **Ölçüm yöntemi:** — (Fig açılmadı)
- **Kayıt (registry) no ve protokol uyumu:** (K9) — bakılmadı → TASLAK

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (Arama-kümesi kaydı — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Fig-seviyesinde omurga-dışı sibling-dirençli sinyal | — | — | — | — | — | YOK (hiçbir Fig/Tab açılmadı) |
| hitCount | — | alınamadı (503) | — | — | — | REST 2026-11-05 |
| Fig-doğrulanan hit | — | 0 | — | — | — | — |
| first-25 tarama | — | yapılamadı (REST 503) | — | — | — | — |

- **Dağılım ölçüsü:** — (Fig görülmedi; SEM/SD çevrimi yapılmadı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) — doğrulanmadı
- **Doz–yanıt (K4):** — (Fig olmadan değerlendirilemez)
- **Zaman seyri:** — (Fig olmadan değerlendirilemez)
- **Etki büyüklüğü (standardize):** hesaplanmadı (within/between-oranı hiçbir hit'te Fig'den kurulamadı)
- **Dropout / kayıp veri:** — (tam-metin akış-şeması açılmadı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Hit-listesi alınamadığı için Fig/Tab/Supplement HİÇ açılmadı — tamamı TASLAK-kapsamı dışı. Abstract sayıları VERİ'ye alınmadı.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Bu kayıtta Fig-seviyesinde omurga/T377/T370/T355-dışı sibling-dirençli tekrar YOK (doğrulanmış Fig yok → repeat-YOK, TASLAK). REST 503 nedeniyle first-25 triyajı yapılamadı; SIBLING-TAVANI uygulanacak hit yok.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Tekrar yoktur" göstermiyor — yalnızca "bu kayıtta Fig-doğrulanmış tekrar yoktur" gösterir. Servis-hatası yokluk-kanıtı değildir. "Null kesindir" de göstermiyor.
- **SIBLING-TAVANI uygulaması (her hit):** Hit-listesi alınamadığı için uygulanamadı → tüm hipotez-hitler `TAVAN-DEĞERLENDİRİLEMEZ → tekrar-sayılmaz`. Omurga/T377/T370/T355 kümeleri bu sayımın dışındadır (yeniden okunmadı, sayılmadı).
- **Nedensellik etiketi (K6):** DEĞERLENDİRİLEMEZ (TASLAK) · **Gerekçe:** Fig/Tab/supplement açılmadan within-oranı kurulamaz; aday-seviyede KORELE'yi aşan etiket verilemez
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET (gebelik-maruziyeti → çocuk/obezite-sırası) ; ayrıştırıcı veri YOK (Fig görülmedi; within/between Hausman katsayıları doğrulanmadı)
- **İnsana çeviri mesafesi:** değerlendirilemez (Fig-seviyesi ölçüm-türü doğrulanmadı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** — (hiçbir hit'in yazar-iddiası bu kayda alınmadı; abstract-iddialar VERİ değildir)
- **Veriyle uyumlu mu:** değerlendirilemez (Fig görülmedi) → TASLAK

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-string `TITLE_ABS` taraması dar-duyarlıklıdır; Europe PMC 2026-11-05'te `503 Search service is temporarily unavailable` döndü (webfetch + curl çift-deneme, `pageSize=25&resultType=core`); servis-hatası hitCount/first-25'i engelledi; RETRY-gerekir.
- **İstatistik sorunları:** hitCount yok; within-gücü (diskordant-kardeş n) doğrulanmadı; çoklu-hit taraması Fig-seviyesinde ele alınmadı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı.
- **Tekrarlanabilirlik (K10):** bu kayıt kendisi tekrar-avıdır; bağımsız tekrar sayılmaz; Fig-doğrulaması yapılmadan etki-tekrarda doğrulanmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yazılmadı (iddia-defterine dokunulmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yazılmadı
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** REST düzelince aynı tek-string'in first-25'i + Fig/Tab/supplement (xtreg-denklem; sibling within/between) — yeni okuma sentez-onayıyla
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — yazılmaz) maternal → offspring-adiposite sibling within/between Fig-doğrulaması + diabetes-alt-küme within-oranlı tekrar gerekli

---

*Fig/Suppl-damgası: hiçbir Fig/Tab/Supplement doğrulanmadı — TASLAK. SIBLING-TAVANI: uygulanacak hit yok (REST 503) → Fig-seviyesinde repeat-YOK. K6 DEĞERLENDİRİLEMEZ; K7 ayrıştırıcı-YOK. REST hitCount=alınamadı-503 (2026-11-05).*
