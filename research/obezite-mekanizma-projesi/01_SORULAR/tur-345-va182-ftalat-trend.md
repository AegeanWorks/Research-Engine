# TUR 345: VA-182 — FTALAT METABOLİT-TRENDİ + PROSPEKTİF-ADİPOZİTE (TEK-SPOT-TAVANI)

`#VA-182` `#ftalat` `#DEHP` `#tek-spot-tavanı` `#kesitsel-tavan`

**Tarih:** 2026-11-04
**Hedef:** VA-182 — ftalat metabolit-trendi + eklemli-seri + prospektif-avı + 2024-26-güncelleme + K5 (Stahlhut/Hatch/Trasande dahil) + kısa-yarılanma-tavanı. Omurga yeniden okunmaz; bu tur trend-avı + prospektif-av + güncelleme + K5-aleyhte + registry/konfounderdan ibarettir.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. Tetikleyici-iddiası bu turun değil (tavan-testi); AJAR çıkarsa T335/T336/T339/T341 kalıbı. VA betiği YOK (stale riski yok). H-kartı/enventer satırı YALNIZ Z-değişirse. Omurga kayıtları yeniden okunmaz; aynı Fig'e ikinci iddia numarası yazılmaz. **Kesitsel≠prospektif:** NHANES-kesitsel-sinyal kohort-kanıtı DEĞİL. **Tek-spot-tavanı:** tek-idrar-ölçümü kronik-maruziyet-kanıtı DEĞİL. **Polimer-ayrımı:** DEHP/MEP/MBP/MiBP-farklı-kaynak ayrı-satırda. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1354+ (disk-doğrulamalı: 1351 satır, max 1353, tekil).
**Sıra-güvenliği:** max-id yazım-ÖNCESİ diskten doğrulandı (T340–T344 dersi).
**K0-güvenliği:** INDEX 35.7 KB (tavan-altı); T345-satırı eklenecek, tavan-aşılırsa arşiv-kuralı işletilir (T341 kalıbı).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Eklemli-ftalat-serisi
- **Operasyonel tanım:** Aynı-popülasyonda ftalat-metabolit-düzeyi + obezite-prevalansının birlikte modellendiği seri (joint-model veya dönem-örtüşmeli karşılaştırma, metabolit-ayrımlı).
- **Ölçüm:** Metabolit-paneli + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Ayrı-trendlerin yan-yana-konması eklemli-analiz DEĞİL; tek-spot-ölçüm kronik-seri-girdisi DEĞİL.

### Prospektif-ftalat-adipozite
- **Operasyonel tanım:** Ftalat-maruziyeti (idrar-metabolit, tercihen tekrarlı) ölçülmüş, sonlanımı kilo/BMI-değişimi olan ileriye-dönük izlem (kesitsel DEĞİL).
- **Ölçüm:** Maruziyet-türü + izlem-süresi + sonlanım; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** NHANES-kesitseli prospektif-kanıt DEĞİL; PVC-ambalaj-ortak-kaynağı ayrı-satırda tutulur.

### Tek-spot-tavanı
- **Operasyonel tanım:** Yarılanma-ömrü-saatler-mertebesindeki ftalatlar için tek-idrar-ölçümünün kronik-maruziyeti temsil-edememesi; tavan-aşımı hüküm-dışı bırakılır.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Eklemli-ftalat + obezite-trend-serisi YOK çıkar · güven: yüksek (%70) · doğrulama ölçütü: seri-taraması kayıtlı sonucu
### Ö2 — Ftalat × prospektif-adipozite sinyali çıkmaz · güven: orta (%55) · doğrulama ölçütü: kohort-taraması (Stahlhut/Hatch/Trasande K5'te yüzleşilir)
### Ö3 — 2024–26 güncellemesi boş döner · güven: orta (%55) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö4 — Aleyhte BULUNACAK: ftalat × adipozite sinyali · güven: yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — NHANES-paneli + metabolit-ayrımı + kısa-yarılanma-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: panel-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2 — NHANES-kesitsel-sinyali güçlüdür (prospektif-ayrımı kritik).
### Taban-oran tahmini: EDC-kapanış sınıfı (yedinci); Ö4-kalibrasyonu %65 (EDC'de sinyal-neredeyse-kesin).
### FALSİFİKATÖR: Eklemli-sıfır + prospektif-sıfır → "ftalat-sürücüsü" ÖLÜR (VA-182 kapanır). Tersi (prospektif-adipozite-sinyali): AJAR (deneysel-duruma-göre kapanış-tartılır).

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web + ClinicalTrials.gov/NHANES, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(phthalate ...) AND TITLE_ABS:(trend ...) AND TITLE_ABS:(decline ...)` | 40+ (pencere-büyütüldü) | Zota-Fig/Tab + ikame-kompozisyon; eklemli 0 |
| L2 | `TITLE_ABS:(phthalate/DEHP) AND TITLE_ABS:(BMI/obesity ...) AND TITLE_ABS:(prospective ...)` | 153 (ilk-25) + kesitsel-ayrı | GenR/Taiwan/JECS/Wang/Xiamen; yön-karışık |
| L3 | 2024–2026: ftalat × adipozite-güncellemesi | 1155-iz (5-başlık-aday) | Fig-doğrulama-yok (TASLAK) |
| K5a | En-güçlü-pro (Harley/Gao ± kesitsel-demeti) | Harley-Fig + Gao-TASLAK | Tez KISMEN YIKILDI (AJAR) |
| K5b | ClinicalTrials.gov + NHANES-paneli | Kayıt-yok/RKÇ-yok; panel-analitli | LOD + dönem-kırılmalı |
| K5c | Kısa-yarılanma + PVC + karışım | ICC-0,06-0,29; UPF-aracılı | Tek-spot-tavanı |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va182-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. Omurga yeniden okunmaz — zincir o makalelerden birine varırsa mevcut iddia-no'ya bağlanır, yeniden çıkarım yazılmaz.

### 2.2 Metabolit-trendi + eklemli-seri (L1+K5b)
- **Trend-sayısal + eklemli-sıfır (kayıt: va182-ftalat-trend, Fig-düzeyi):** Zota-2014 (n=11.071): regüle-metabolitler-DÜŞÜŞ (MEP-%42 + MnBP-%17 + MBzP-%32 + ΣDEHP-%37) + ikameler-ARTIŞ (MiBP-+%206 + MCOP-+%149). LOD-kuralı-dönemli; Koch-ESB-%90-düşüş-uyumlu. Joint-model-YOK → 1354.
- **Panel-tavanı (kayıt: va182-registry-konfounder, TASLAK-ağırlıklı + REST-iz):** Kilo-birincil-RKÇ-yok (NCT06571994-maruziyet-azaltmalı); NHANES-paneli-analitli + dönem-kırılmalı; ICC-DEHP-0,06-0,29; UPF-aracılı-BMI-DEHP → 1354 (ikinci yarısı) + tavan-notu.

### 2.3 Prospektif-bağ + güncelleme (L2+L3+K5c-tavan)
- **Kohort-demeti-karışık (kayıt: va182-ftalat-prospektif-bag, TASLAK-ağırlıklı + REST-iz):** GenR-erken-negatif/geç-pozitif + Taiwan-pozitif-trajektori + JECS-kız-zayıf + Xiamen-BMI-null + Wang-etkileşimli; kesitseller-elendi. Tek-spot-tavanı: Taiwan-tavan-içi; GenR/JECS-kısmen-aşar; Wang-tavan-dışı-en-güçlü → 1356.
- **Güncelleme-boş-değil-sürücü-yok (kayıt: va182-2024-2026, TASLAK:** 1155-izde 5-başlık-aday (prenatal-maruziyet + DEHP-HFD-hayvan + derleme + IF-keşif); Fig-doğrulama-yok → D4/E3-tavanında → 1357-Ö3 (kısmen).

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a (kayıt: va182-k5a, adversarial Fig-düzeyi):** En-güçlü Harley-CHAMACOS (doubling-OR-1,2-1,4 + Q4-2,0-2,2 + multi-sonlanım + yaşla-güçlenme; K7-açık) + Gao-Ma'anshan (TASLAK-aynı-yön). Hatch/Stahlhut/Trasande-kesitsel-ELENDİ. Omurga-1062/1063-hükmü-değişmez. **Tez KISMEN YIKILDI: prospektif-sıfır-ayağı-düştü, eklemli-ayağı-ayakta → AJAR.**
- **Falsifikatör hükmü: NE ÖLDÜ NE DİRİLDİ — AJAR (T335/T336/T339/T341 kalıbı).** Eklemli-sıfır (1354) + prospektif-sinyal-var-ama-tavanlı (1355-1356; K7-açık + karışık-yön + tek-spot). Killer-ateşlenmedi (kohort-var); revival-kısmen (eklemli-seri + PAF + pre-kayıtlı-replikasyon-borcu-açık) → **VA-182 AJAR kalır** (1357). Omurga-1062-1066-aynen.

## 3. K13 SONUCU (swarm dönüşünde)

| Ö1 (eklemli-sıfır) | ✅ **TUTTU** | Joint-model 0 (makas-sayısal) |
| Ö2 (prospektif-sinyal-çıkmaz) | ⛔ **YANLIŞ** | CHAMACOS/Gao-sinyali var (beklenen-yanlış) |
| Ö3 (güncelleme-boş) | ⚠️ **KISMEN** | Fig-sürücü-yok (başlık-aday-var) |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Altıncı temiz Ö4: Harley-Fig + kohort-demeti |
| Ö5 (panel + tavan-sayısal) | ✅ **TUTTU** | Zota-%leri + ICC + UPF-aracılı |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korku gerçekleşti — sinyal-vardı (kalibrasyon-doğruydu) |
| Kendi hatam | — | Bu turda plan-hatası yapmadım; Ö2-yanlışı öngörülmüş-risktin |

## 4. YENİ İDDİALAR (1354+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1354 | Trend-sayısal + eklemli-sıfır (Zota-%leri + ikame-kompozisyonu) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1355 | Harley-CHAMACOS: doubling-OR-1,2-1,4 + Q4-2,0-2,2 (tavanlı) | D3/E1 | korele (tavanlı) | kanıtlı (tavanlı) |
| 1356 | Kohort-demeti-karışık + negatif-cephe + tek-spot-tavanı | D9/E4 | korele (tavanlı) | kanıtlı (yokluk-ağırlıklı) |
| 1357 | T345 ara-hüküm: VA-182 AJAR; H10 ne öldü ne dirildi | D9 | korele (ajar) | belirsiz (tavanlı-sinyal) |

Stale-check: VA-182'e betik/rapor YOK (stale borcu yok); omurgaya hüküm-değişikliği yok (yalnızca zincir-bağlantıları; 1062-1066 aynen). Peer kayıtları alıntılanmadı. Taslak kayıtlar (trend/prospektif/güncelleme/registry) iddia-üretmedi; K5a-Fig'i 1355'i taşıdı (aynı-Fig-ikinci-sayı-yok).

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-182'ye not düşülür.
- AI-START-HERE "Sonraki görev" satırındaki bayat maddeler (VA-77 T194-kapalı; VA-162/163/164/165/166 T310/325-328'de; VA-168/169 T306/308'de işlem gördü) — liste temizliği ayrı bakım-turunda.

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)
- `pmid.ps1 7 PMID`: **7/7 bulundu, 0 geri çekilmiş** (24425099, 28426647, 36068761, 40023387, 38898267, 39419254, 23234290).
- `uret.py`: **TAMAM** (1355 tekil, max 1357 + T344-sıra-çakışması DAHİL yakalandı ve 1354–1357'ye taşındı; kayıpsızlık testi geçti).
- `sentez_uret.py`: **[OK]** 1355 satır → 1241 verified, 114 backfill; 3 dosya.
- `python -m pytest tests/ -q`: **10 passed, 149 subtests passed** (test_sentez T345-satırı eklendi: 1355/1241/758).
- `kontrol.ps1`: §1/§1b/§2/§3/§4/§4.5/§11/§12/§13 ✅; toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162; T303'ten beri sabit bileşim, bu turdan yeni SORUN yok).
- `aikit.py check`: önce guidelines FAIL (codebase_map stale — yeni dosyalar) → `update_knowledge_base.py` ile onarıldı → **4/4 PASS**.
- K14: sayılar birincil Fig/Tab-doğrulamalı (Harley-Tab4/Fig1 + Zota-Tablo-S3-izli); PMID'ler Europe PMC ile doğrulandı (7/7); T344-sıfır-çakışma (disk-ön-doğrulamalı).
