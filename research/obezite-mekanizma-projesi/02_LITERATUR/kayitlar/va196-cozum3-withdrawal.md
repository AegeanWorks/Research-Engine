# VA-196 ÇÖZÜM-3 WITHDRAWAL — TEK-SORGU TARAMASI (T381 VA-196 AJAR-resolution-3, semaglutide/LookAHEAD, T359/T360-HARİÇ) — TASLAK

> **DURUM: TASLAK** — figür + supplement doğrulanmadı; abstracttan iddia üretilmez.
> Gather-only. Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.
> Omurga/T374/T359/T360 yeniden okunmadı; aynı Fig'e yeni iddia no yok; yeni dosya (overwrite).
> Kural: figures+supplements only, never abstracts. Şablon: `99_SABLONLAR/calisma-kaydi.md`.
> Ölçüt: PROSPEKTİF-WITHDRAWAL (withdrawal/treatment-withdrawal maruziyeti + regain/weight sonlanımı + semaglutide/"Look AHEAD" kesiti üçlüsünün AYNI kohortta Fig/Tab joint'i, T359/T360 HARİÇ) + **WITHDRAWAL-TAVANI (withdrawal-regain doğal-plato-kanıtı DEĞİL; randomize-withdrawal ≠ gözlemsel-bırakma)** + **R1-TAVANI (R1-ayarsız-kontrast nedensel-kanıt DEĞİL)** + **KESİT-AYRIMI (semaglutide/LookAHEAD kesiti T359/T360-kaydından ayrı; T359/T360 Fig'i taşınmaz, karışık havuz taşınamaz)**. Her satırda uygulanır.
> Tek-çalışma değil; arama-tur kaydıdır. T359/T360 kesitleri bu tur DIŞIDIR.

---

## KÜNYE (arama-tur kaydı — tek-çalışma değil)
- **Başlık:** VA-196 çözüm-3 — prospektif-withdrawal TEK arama-dizesi taraması (withdrawal-kontrast: semaglutide / LookAHEAD; T359/T360 HARİÇ)
- **Yazarlar / yıl / dergi:** tarama kaydı (deney değil); kaydeden: literature-swarm-worker / 2026-11-05
- **DOI / PMID:** yok (tarama kaydı)
- **Tam metne erişildi mi:** hayır (arama-tur kaydı → **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 (UTC) / T381-VA-196-cozum3 worker
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md` (VERİ bölümü boş — tek-çalışma Fig sayısı yok)

## SINIFLANDIRMA
- **D kodu:** belirlenemedi (Fig-düzeyinde doğrulanmış withdrawal → regain joint'i yok)
- **E kodu:** belirlenemedi · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat
- **İlgili katman(lar):** belirlenemedi (L-kayıt; L1–L10 biyoloji katmanına bulgu taşınmaz)
- **İlgili hipotez kartı/kartları:** yok (gather-only; H-kartına bulgu taşınmaz)
- **Rakip model bağlantısı:** yok (M-EBM/M-CIM ayrımı yapılmadı)
- **Tavan notu (tüm satırlara uygulanır):** **WITHDRAWAL-TAVANI** — withdrawal-sonrası regain eğrisi doğal-plato kanıtı DEĞİL; randomize-withdrawal (ilaç→plasebo re-randomizasyon) ≠ gözlemsel bırakma/non-random stop; abstract bırakma-oranı Fig-regain sayısı DEĞİL; Fig/supplement eğrisi görülmeden plato/şekil hükmü YOK. **R1-TAVANI** — R1-ayar-durumu etiketsiz kontrast nedensel-kanıt DEĞİL; R1-ayarsız tablo nedensellik taşımaz; R1-uneliminated ayrı-satırda tutulur, senteze taşınmaz. **KESİT-AYRIMI (T359/T360-hariç)** — bu kesit yalnızca semaglutide/"Look AHEAD"tir; T359/T360 kayıtlarındaki Fig/Tab yeniden okunmadı, sayılmadı, taşınmadı; tirzepatid/SURMOUNT-karışık derleme-havuzlar kesit-dışıdır, molekül-özgü plato-hükmü ÜRETEMEZ.

---

## ARAMA — EXACTLY ONE STRING
- **Search string (tek, değiştirilmedi):**
  `(withdrawal OR "treatment withdrawal") AND TITLE_ABS:(regain OR weight) AND TITLE_ABS:(semaglutide OR "Look AHEAD")`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%28withdrawal%20OR%20%22treatment%20withdrawal%22%29%20AND%20TITLE_ABS%3A%28regain%20OR%20weight%29%20AND%20TITLE_ABS%3A%28semaglutide%20OR%20%22Look%20AHEAD%22%29&format=json&pageSize=25&resultType=core`
- **hitCount:** alınamadı — Europe PMC `search` bu TEK-dizede 2026-11-05 08:2x UTC'de HTTP 503 döndü (non-2xx); kontrol sorgusu (`query=semaglutide`, pageSize=1) aynı dakikada HTTP 200 + `version=6.9` + `hitCount=18534` verdi → servis-genel değil sorgu-özgül 503; indeks-anlık sayı üretilemedi, sayı uydurulmadı
- **Tarih (UTC):** 2026-11-05 (hitCount anlıktır; bu turda alınamadı, tekrar-gerektirir)
- **API version:** bu sorguda alınamadı (503; `version` alanı okunamadı) · kontrol-sorgu version: 6.9
- **pageSize:** 25 · **resultType:** core (hedeflenen ilk sayfa) · **cursorMark:** `*` (hedeflenen ilk sayfa; 503 nedeniyle dilim çekilemedi)
- **Not:** Tek-kloz `(withdrawal OR "treatment withdrawal")` TITLE_ABS-kısıtsızdır. Servis bu dizeye 503 verdiğinden ilk-25 başlık+meta taraması bu turda YAPILAMADI; sayı uydurulmadı. T359/T360 terimi sorguda YOK ancak görev gereği T359/T360 kesiti HARİÇ tutuldu (yeniden okunmadı). Omurga/T374/T359/T360 yeniden okunmadı.

---

## TASARIM
- **Model sistemi:** insan-literatür taraması (deney değil). Withdrawal-maruziyeti + regain/weight-sonlanımı + semaglutide/"Look AHEAD" kesiti üçlüsü arandı (T359/T360-hariç).
- **n:** sorgu-hitCount alınamadı (sorgu-özgül 503) + dilim elenemedi (0/25 bu turda).
- **Süre:** tarama-anlık (2026-11-05).
- **Maruziyet / müdahale:** yok (tarama).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (tarama düzeyi).
- **Randomizasyon:** yok · **Körleme:** yok.
- **Birincil sonlanım (bu taramanın):** "Fig/Tab düzeyinde doğrulanmış semaglutide/LookAHEAD withdrawal → regain joint'i var mı?" → **YOK (withdrawal-YOK, Fig-düzeyi, bu tur, T359/T360-hariç kesit)**.
- **Ölçüm yöntemi:** Europe PMC REST `search?query=...&format=json` hedeflendi (`hitCount` + `resultList.result[]` üstverisi); sorgu-özgül 503 nedeniyle çekilemedi. Tam-metin/Fig okunmadı.
- **Kayıt (registry) no ve protokol uyumu:** yok (registry sorgusu bu görevde yok).

### Tasarım kontrol listesi
Hayvan (§3.3) / hücre (§3.4) uygulanamaz (insan-literatür taraması).
> Not: bu kayıt prospektif-withdrawal taraması olduğundan §3.3/§3.4 işletilmedi.

---

## TARAMA — İLK 25 (bu turda çekilemedi; sorgu-özgül 503)
| # | EuropePMC ID | Yıl | Başlık | Dergi | DOI | Eleme gerekçesi (figür bakılmadı) | WITHDRAWAL-TAVANI + R1-TAVANI + KESİT-AYRIMI |
|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | 503 — dilim yok; eleme yapılmadı, sayı uydurulmadı | uygulanamaz (dilim yok) |

Not: Eleme yalnızca başlık+meta düzeyinde ön-tarama olacaktı; abstract kanıt sayılmazdı. Figür/supplement okunmadı. Servis/sorgu düzelince aynı TEK-dize ile 25'lik dilim çekilip bu tablo doldurulmalıdır; T359/T360 kayıtları yine açılmayacak/sayılmayacak.

---

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek (K8):** yok
- **Doz–yanıt (K4):** yok (withdrawal dozu Fig'de kurulmadı)
- **Zaman seyri:** yok
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok (tarama; kohort-kayıp Fig-düzeyinde çekilmedi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı — K1)
- **Sorgu-izi:** tek-sorgu dizesi birebir yukarıda; 2026-11-05 anlık denemede hitCount=alınamadı (sorgu-özgül HTTP 503; kontrol `query=semaglutide` 200/version 6.9/hitCount 18534); indeks zamanla değişir, tekrar-gerektirir.
- **Geri çekilme:** tarama düzeyinde çekilmedi (aday Fig yok).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Hiçbir şey (figür doğrulanmadı). TEK-string taramada doğrulanmış semaglutide/LookAHEAD withdrawal → regain Fig/Tab joint'i **YOK (withdrawal-YOK, Fig-düzeyi, bu tur, T359/T360-hariç kesit)**. 503 nedeniyle dilim-pozitifi dahi listelenemedi; YOKLUK yalnızca "bu turda Fig-doğrulaması yok" demektir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu YOKLUK, withdrawal-sonrası regain'in yokluğunu GÖSTERMEZ; yalnızca Fig-düzeyinde-doğrulanmış kesit-içi üçlünün bu turda üretilemediğini gösterir. Semaglutide-bırakma gözlemsel-stop randomize-withdrawal DEĞİL (WITHDRAWAL-TAVANI). LookAHEAD davranışsal-idame içi seyir ilaç-withdrawal kontrastı DEĞİL; kesit-içi olsa dahi Fig'siz taşınmaz. T359/T360 Fig'leri bu tura taşınamaz (KESİT-AYRIMI). Tirzepatid/SURMOUNT-karışık havuzlar dönerse KESİT-DIŞI elenecektir.
- **Nedensellik etiketi (K6):** KORELE bile verilemez — **belirlenemedi** · **Gerekçe:** Fig-düzeyinde maruziyet-sonuç çifti görülmedi; aynı-popülasyon withdrawal × regain joint figürü yok; WITHDRAWAL-TAVANI + R1-TAVANI + KESİT-AYRIMI uygulanmadan nedensellik kurulamaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi **hayır (bu turda)** ; ayrıştırıcı veri var mı **yok** — Fig-düzeyinde yön-testi yok; withdrawal-önceliği abstract-iddiasından kurulamaz.
- **İnsana çeviri mesafesi:** değerlendirilemedi (TASLAK; Fig-düzeyi sıfır).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** kayda geçirilmedi (figures+supplements only, never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Europe PMC `search` bu TEK-dizede 2026-11-05'te 503 verdi; hitCount + ilk-25 dilimi çekilemedi (kontrol `query=semaglutide` aynı dakikada 200/version 6.9 döndü → sorgu-özgül hata, örn. TITLE_ABS+tırnaklı-kloz backend hatası). (2) Sayı uydurulmadı; tablo boş bırakıldı. (3) Omurga/T374/T359/T360 bilerek okunmadı (görev yasağı); zincir-bağı kurulmadı. (4) T359/T360 terimi sorguda YOK ancak kesit-dışı bırakıldı; servis dönünce T359/T360 kayıtları yine açılmayacak/sayılmayacak, semaglutide/LookAHEAD kesit-ayrımı korunacak.
- **İstatistik sorunları:** hitCount yok (503); abstract-sayılarına CI/güç uygulanamaz. Sıfır-Fig-bulgusu, yokluğun-kanıtı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı (tarama düzeyi) → değerlendirilemez.
- **Tekrarlanabilirlik (K10):** REST URL + tarih ile tekrarlanabilir (sorgu/sunucu düzelince); sonuç kümesi tarih-bağımlı.

## WITHDRAWAL-SAYIM (WITHDRAWAL-TAVANI + R1-TAVANI + KESİT-AYRIMI, T359/T360-HARİÇ)
- **withdrawal-count (Fig-düzeyinde doğrulanmış):** 0 — **withdrawal-YOK (Fig-düzeyi, bu tur, semaglutide/LookAHEAD kesiti, T359/T360-hariç)**
- **Figür-kontrol adayı (sayılmadı):** yok (dilim çekilemedi; sorgu-özgül 503)
- **Kesit-dışı (sayılmadı, taşınmadı):** T359/T360 kayıtları + tirzepatid/SURMOUNT-karışık havuzlar (sorguda yok; dönerse KESİT-DIŞI)
- **WITHDRAWAL-TAVANI uygulaması:** dilim yokluğunda hüküm kurulmadı; Fig görülmeden plato-hükmü YOK.
- **R1-TAVANI uygulaması:** R1-ayar-durumu bilinmediğinden nedensel-kanıt YOK.
- **KESİT-AYRIMI uygulaması:** semaglutide/LookAHEAD kesiti T359/T360-kaydından ayrı tutuldu; T359/T360 Fig'i taşınmadı; karışık havuz molekül-özgü hüküm üretmedi.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK, iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (Fig-düzeyi YOK; aleyhte-kanıt taşınmaz)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (dilim çekilemedi; sorgu düzelince aynı TEK-dize ilk-25 Fig-borcu listesi çıkarılacak)
- **Açtığı veri açığı:** semaglutide/LookAHEAD kesitinde ilaç-withdrawal → regain hızının aynı-popülasyon Fig joint'iyle gösterilmesi açığı sürüyor (T359/T360-hariç); REST sorgu-özgül-503 tekrar-gerektirir

## SONRAKİ ADIM (bu turda yapılmadı)
1. Sorgu/sunucu düzelince aynı TEK-dize ile `hitCount` + ilk-25 başlık+meta çekimi (cursorMark `*`), Fig/supplement kontrolü (R1-ayarıyla, kesit-içi, T359/T360-hariç).
2. Gerekirse cursorMark ile 26+ taraması (bu tur kapsam dışı — exactly ONE string, first-25 screen).
