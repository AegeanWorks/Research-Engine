# TUR 295: VA-180-HPF — HPF/UPF/HED ÜÇLÜ AYRIMI + REKLAM DOĞAL DENEYİ + REWARD NEDENSELLİK

`#VA-180` `#H01` `#HPF` `#reklam` `#reward`

**Tarih:** 2026-11-04
**Hedef:** VA-180-HPF — T292'de taranMAyan üç alt-tasarım: (a) ED/protein/lif-eşli izokalorik HPF-izolasyonu, (b) reklam-kısıtlaması doğal deneyi, (c) food-reward nedensellik (çift-yön/MR). H01-bağımsızın killer-alt-tasarımı.
**Kullanılan operasyonel tanımlar:** HPF / ED / mediation-payı / CDE (tanimlar.md, mevcut) + aşağıda 2 tur-kapsamlı tanım (okuma ÖNCESİ yazıldı).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. H-kartı YOK (H01 kartı yok; envanter satırı aynen). Peer untracked dosyalara dokunulmayacak (`betik/va66b_ac_ses_cdd.py`, S01.22 dosyası).
**İlgili iddialar:** T285 bloğu 1150–1155 · T288 1162–1166 · T292 1181–1185 (H01 bağımsız-aday şerhli) · yeni 1192+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### HPF-izolasyonu
- **Operasyonel tanım:** Fazzino-HPF eşiğini geçen menü ile ED (kcal/g, dörtlü) + protein (%E) + lif (g/1000 kcal) eşlenmiş kontrol menüsünün izokalorik karşılaştırması.
- **Ölçüm:** ΔEI kcal/gün + %E + CI/p + ED-dörtlüsü + eşleşme-tablosu; süre-katmanı (tek-öğün/günlük/çok-günlük).
- **Hüküm kuralı:** ED-eşliği yazılmadan bağımsızlık hükmü kurulmaz; eksikse veri-açığı.

### Reklam-doğal-deneyi
- **Operasyonel tanım:** Reklam kısıtlaması/banı öncesi-sonrası + kısıtlanmamış kontrol bölgesi/zamanı ile DID/ITS tasarımlı politika kesiti.
- **Ölçüm:** DID katsayısı (ΔBMI/obezite-pp/alım-kcal) + %95 CI + paralellik-varsayımı şerhi.
- **Hüküm kuralı:** Kontrol-kolu yoksa nedensel dil yasak; akut-maruziyet etkisi kronik-obezite kanıtı sayılmaz.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — ED/protein/lif-eşli izokalorik HPF-vs-matched RCT'de ad-lib alım farkı null/sönümlü çıkar · güven: orta (%55) · doğrulama ölçütü: Fig-düzeyi Δkcal/gün + ED-dörtlüsü
### Ö2 — Prospektif HPF-obezite ED/UPF-ayarında söner (HR→1.0) · güven: orta (%55) · doğrulama ölçütü: ayarlı HR Fig/Tab hücresi
### Ö3 — Reklam-kısıtlaması doğal deneyinde kilo/obezite etkisi null/küçük çıkar · güven: orta (%60) · doğrulama ölçütü: öncesi-sonrası + kontrollü DID katsayısı
### Ö4 — Aleyhte BULUNACAK: ≥1 ED-eşli HPF-pozitif VEYA ad-ban-pozitif VEYA reward→alım nedensel kanıt · güven: orta (%55) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-düzeyi kayıt
### Ö5 — Food-reward nedenselliği çift-yönlü/ters-yönlü çıkar (obezite→reward) · güven: orta (%50) · doğrulama ölçütü: longitudinal/MR Fig'i
### En çok yanlış çıkmasını beklediğim: Ö1 — HPF-RCT literatürünü küçümsüyor olabilirim; Fazzino-tabanlı besleme çalışması çıkabilir.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: ED-eşli HPF RCT null + reklam-doğal-deney null + prospektif HPF-pay ED-ayarında sönerse → "H01-bağımsız" ÖLÜR (H01 H06-mediatörü kalır; VA-180 tasarım-borcu netleşir). Tersi: ≥1 Fig-düzeyi ED-bağımsız HPF/CDE-pozitif → H01-bağımsız güçlenir.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(hyperpalatable OR "hyper-palatable") AND TITLE_ABS:(obesity OR "weight gain" OR BMI OR adiposity) AND TITLE_ABS:(prospective OR cohort OR longitudinal)` | — | — |
| L2 | `TITLE_ABS:(hyperpalatable OR "food reward") AND TITLE_ABS:(randomized OR trial OR "ad libitum" OR crossover) AND TITLE_ABS:("energy intake" OR weight OR intake)` | — | — |
| L3 | `TITLE_ABS:(advertising OR advertisement OR marketing OR "ad ban" OR HFSS) AND TITLE_ABS:(ban OR restriction OR regulation OR policy OR "natural experiment") AND TITLE_ABS:(obesity OR BMI OR "body weight" OR intake)` | — | — |
| K5a | `TITLE_ABS:(hyperpalatable OR "food reward") AND TITLE_ABS:(null OR "no association" OR "no effect" OR "failed to" OR "did not")` | — | — |
| K5b | `TITLE_ABS:(advertising OR marketing) AND TITLE_ABS:(obesity OR weight) AND TITLE_ABS:(null OR longitudinal OR "no effect" OR compensation)` | — | — |
| K5c | `TITLE_ABS:("food reward" OR dopamine OR "neural response") AND TITLE_ABS:(obesity) AND TITLE_ABS:(predisposition OR reverse OR bidirectional OR Mendelian)` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir.

### 2.2 HPF-prospektif ayrımı (L1)
- **Fazzino 2021 (PMID 34245802, D3/E1, n=82):** tek büfe CSOD-oranı → 1-yıl kilo std β=0.354 [0.251-0.458] p=.003, yağ β=0.247 p=.036 (Tablo 3); HED-birlikte β=0.434 p<.001, UPF-birlikte β=0.350 p=.004; HED/UPF/F SOD-null. ED/UPF-ayarında SÜRER (1194).
- Kayıt: `02_LITERATUR/kayitlar/2021-fazzino-hpf-kohort.md` (Fig/Tab-düzeyi; supplement-kısıtı kayıtta beyanlı).

### 2.3 HPF-RCT izolasyonu (L2)
- **YOKLUK BULGUSU:** 152 vuruşta 0 HPF-izolasyonlu besleme denemesi (tokenizasyon tuzağı: `hyperpalatable` bitişik ≠ `hyper-palatable` tireli; kayıtta belgeli).
- **Hall 2019 (PMID 31105044, D1/E1, n=20):** +508±106 kcal/gün p=.0001, +0.9/-0.9 kg — ama HPF ölçülmedi → HPF-sorusu için NEGATİF-KONTROL (1195).
- **Fazzino 2023 (PMID 37117850, D3-tavan/E1):** ED-%HPF r=0.768 (ayrışmaz); mediation ED %45.08/HPF %41.90 — ayrışmamış; yayın-özet/preprint-Tablo çelişkisi → Fig-borcu, HPF-hükmü yok.
- **Barros 2026 (PMID 42633852, TASLAK):** UPF −24.5 / ED −41.6 (ikisi de null) — abstract-only, hükümsüz.
- Kayıtlar: `2019-hall-ultra-islenmis.md` · `2023-fazzino-hpf-ogun.md` · `2026-barros-upf-ed.md`.

### 2.4 Reklam doğal deneyi (L3)
- **Yau 2022 (PMID 35176022, D9-CITS/E1):** −1.001 kcal/hane/hf [−1.546,−456] −%6.7 (Fig 3/Tab 3); paralel-trend sağlandı; AMA sonlanım satın-alma, BMI YOK.
- **Royo 2025 (PMID 41316303, D9-zayıf/E1):** kontrolsüz pre-post, DID üretilemez; yalnızca maruziyet-sonlanımı.
- **Boyland 2026 (PMID 42034311, TASLAK):** akut +58.73/+72.93 ≈ +131.7 kcal aynı-gün; telafi ölçülmedi → akut-only, iddia üretmez (1197).
- Kayıtlar: `2022-yau-tfl-adban.md` · `2025-royo-portugal-adban.md` · `2026-boyland-akut-alim-taslak.md`.

### 2.5 K5 aleyhte + falsifikatör hükmü
- **K5a-HPF (3 kayıt):** Forde 2026 (PMID 41314613, D1/E1): beğeni-eşliyken ER-kontrastı −369 [221-517] p<.0001, beğeni null (F=0.28 p=.596) — ödül-kanalı sıfırlanmışken doku-hızı açıklar (1196). Fazzino-içi FSOD-null (β=0.009 p=.937) — üniter-HPF ölür, CSOD-kolu kalır. Bernardino 2026 ekolojik (D9/E4): HPF-yaygınlığı düşük-risk grubunda — zayıf-kanıt.
- **K5b-reklam (3 kayıt):** Fretes 2023 (PMID 37016430, D9/E1): okul−11.8pp → diğer +5.8pp, toplam-gün −2.4pp (telafi). Powell 2017 (PMID 28947838, D3/E1): FE-tüketim −0.000 NS + BMI 5/5 NS. Boyland-WHO 2022 (PMID 35384238, D9/E1): 44 değerlendirmede 0 kilo-çalışması — terminal-düğüm boş (1197).
- **K5c-reward (3 kayıt):** Stice 2010 (PMID 20881128, D3/E1): kazanç → kaudat-körlenmesi r=−0.35. Johnson-Kenny 2010 (PMID 20348917, D6/E1): D2R-kaybı kazanç-sonrası; chow-knockdown etkisiz. Lapo Pais 2025 (PMID 40877587, D3/E1): post-bariatrik ≈ normal-kilo + OB %19 ters-işaret (1198).
- **Falsifikatör hükmü:** ölüm-kolu ÜRETİLEMEDİ (ED-eşli HPF RCT yok → H01-bağımsız öldürülemedi); ters-yönde zayıf-yaşatma üretildi (CSOD-ayarlı-persistans, D3/n=82) → H01-bağımsız ZAYIFLARAK YAŞAR (1199). Killer durur: ED-eşli HPF RCT.

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (HPF-RCT null) | ⚠️ **ÖLÇÜLEMEDİ** | ED-eşli HPF RCT yok (0/152); yokluk-hükmü `olası/veri yok`; korkum ters-yönde gerçekleşti (literatür varlığı değil yokluğu) |
| Ö2 (prospektif sönme) | ❌ **YANLIŞ** | Fazzino CSOD HED/UPF-ayarında sürdü (β=0.434/0.350); ama yalnızca CSOD-kolu (FSOD null) |
| Ö3 (ad-ban null) | ⚠️ **KISMEN** | Satın-alma düştü (−%6.7) ama kilo-düğümü boş; telafi + 5/5 NS + 0 kilo-çalışması |
| Ö4 (aleyhte bulunacak) | ✅ **TUTTU** | Üç cephede güçlü K5: doku-hızı −369, telafi/NS, ters-yön üçlüsü |
| Ö5 (reward ters-yön) | ✅ **TUTTU** | Stice + Johnson-Kenny + Lapo Pais; işaret-tersliği dahil |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korkum gerçekleşti ama yön farklı: RCT-null değil RCT-yokluğu çıktı |
| Kendi hatam | — | Bu turda plan-PMID hatası yok (15/15 batch-doğrulandı); T292'deki sıra-bozma tekrarlanmadı (peer 1192/1193 görüldü, 1194+ kullanıldı) |

## 4. YENİ İDDİALAR (1194-1199; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1194 | Fazzino CSOD prospektif, HED/UPF-ayarlı sürer | D3/E1 | katkılı | kanıtlı (kısmi-Fig) |
| 1195 | ED-eşli HPF RCT yok; Hall negatif-kontrol | D9/E4 + D1/E1 | necessary (negatif) | olası/veri yok |
| 1196 | Forde doku-hızı −369, beğeni-eşli | D1/E1 | korele (aleyhte) | kanıtlı |
| 1197 | Reklam: satın-alma düşer, kilo-düğümü boş | D9/D3/E1 | katkılı + etkisiz | kanıtlı (karışık) |
| 1198 | Reward ters-yön üçlüsü (K7) | D3+D6/E1 | korele (aleyhte) | kanıtlı |
| 1199 | T295 kapanış: H01-bağımsız zayıflayarak yaşar | D9 | contributory | olası/veri yok (kapanış) |

Stale-check: VA betiği çalıştırılmadı (VA-180'e betik yok); sayılar birincil Fig/Tab'lardan; VA raporuna dokunulmadı. Peer kayıtları/dosyaları alıntılanmadı (T296 kayıtlarına dokunulmadı; 1192/1193 sıra-çakışması görülüp kaçınıltı).

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-180'e not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py`; `python -m pytest tests/ -q`; `kontrol.ps1 -Yeni <yeni-nolar>` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı.
