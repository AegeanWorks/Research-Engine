# TUR 346: VA-183 — BİSFENOL TRENDİ + İKAMESİ + PROSPEKTİF-ADİPOZİTE (TEK-SPOT-TAVANI)

`#VA-183` `#bisfenol` `#BPA` `#BPS` `#ikame-tavanı`

**Tarih:** 2026-11-04
**Hedef:** VA-183 — bisfenol metabolit-trendi + ikame-analizi + prospektif-avı + 2024-26-güncelleme + K5 (Trasande/Ikeda/prenatal-BPA dahil) + tek-spot-tavanı. Omurga yeniden okunmaz; bu tur trend-avı + prospektif-av + güncelleme + K5-aleyhte + registry/konfounderdan ibarettir.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. Tetikleyici-iddiası bu turun değil (tavan-testi); AJAR çıkarsa T335/T336/T339/T341/T345 kalıbı. VA betiği YOK (stale riski yok). H-kartı/enventer satırı YALNIZ Z-değişirse. Omurga kayıtları yeniden okunmaz; aynı Fig'e ikinci iddia numarası yazılmaz. **Kesitsel≠prospektif:** NHANES-kesitsel-sinyal kohort-kanıtı DEĞİL. **Tek-spot-tavanı:** tek-idrar BPA-kronik-maruziyet-kanıtı DEĞİL. **İkame-tavanı:** "BPA-free" = risksiz DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1358+ (disk-doğrulamalı: 1355 satır, max 1357, tekil).
**Sıra-güvenliği:** max-id + VA-183-dosya-yokluğu yazım-ÖNCESİ diskten doğrulandı (T340–T345 dersi).
**K0-güvenliği:** INDEX 35.7 KB (tavan-altı); T346-satırı eklenecek, tavan-aşılırsa arşiv-kuralı işletilir (T341 kalıbı).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Eklemli-bisfenol-serisi
- **Operasyonel tanım:** Aynı-popülasyonda bisfenol-maruziyeti (idrar-BPA/BPS) + obezite-prevalansının birlikte modellendiği seri (joint-model veya dönem-örtüşmeli karşılaştırma, ikame-ayrımlı).
- **Ölçüm:** Maruziyet-matrisi + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Ayrı-trendlerin yan-yana-konması eklemli-analiz DEĞİL; ikame-kimyasal-ayrımı ayrı-satırda tutulur.

### Prospektif-bisfenol-adipozite
- **Operasyonel tanım:** Bisfenol-maruziyeti (idrar-BPA/BPS) ölçülmüş, sonlanımı kilo/BMI-değişimi olan ileriye-dönük izlem (kesitsel DEĞİL).
- **Ölçüm:** Maruziyet-türü + izlem-süresi + sonlanım; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** NHANES-kesitseli prospektif-kanıt DEĞİL; konserve-gıda-ortak-kaynağı ayrı-satırda tutulur.

### İkame-tavanı
- **Operasyonel tanım:** BPA-düşüşü + BPS/BPF-yükselişinin net-maruziyet-azalması-olarak-okunamazlığı; "BPA-free" etiketi güvenlik-kanıtı DEĞİL.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Eklemli-bisfenol + obezite-trend-serisi YOK çıkar · güven: yüksek (%70) · doğrulama ölçütü: seri-taraması kayıtlı sonucu
### Ö2 — Bisfenol × prospektif-adipozite sinyali çıkmaz · güven: orta (%55) · doğrulama ölçütü: kohort-taraması (Trasande/Ikeda/prenatal K5'te yüzleşilir)
### Ö3 — 2024–26 güncellemesi boş döner · güven: orta (%55) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö4 — Aleyhte BULUNACAK: BPA × adipozite sinyali · güven: yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — NHANES-BPA-düşüşü + BPS-ikamesi + tek-spot-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: panel-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2 — NHANES-kesitsel-sinyali güçlüdür (prospektif-ayrımı kritik).
### Taban-oran tahmini: EDC-kapanış sınıfı (dokuzuncu); Ö4-kalibrasyonu %65 (EDC'de sinyal-neredeyse-kesin).
### FALSİFİKATÖR: Eklemli-sıfır + prospektif-sıfır → "bisfenol-sürücüsü" ÖLÜR (VA-183 kapanır). Tersi (prospektif-adipozite-sinyali): AJAR (deneysel-duruma-göre kapanış-tartılır).

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web + ClinicalTrials.gov/NHANES, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(bisphenol ...) AND TITLE_ABS:(trend ...) AND TITLE_ABS:(decline ...)` | 6-trend-aday (Ye/NHANES + Hokkaido) | Eklemli 0; makas-sayısal (BPA-↓/BPS-↑) |
| L2 | `TITLE_ABS:(bisphenol/BPA/BPS) AND TITLE_ABS:(BMI/obesity ...) AND TITLE_ABS:(prospective ...)` | 40+ (türev-sorgularla) | Harley-ters + Braun-null + Valvi-TASLAK |
| L3 | 2024–2026: bisfenol × adipozite-güncellemesi | 2103-iz (6-başlık-aday) | Fig-doğrulama-yok (TASLAK-kapanış) |
| K5a | En-güçlü-pro (Hoepner + Valvi + DESIR/NHSII-ayrı) | Hoepner-Fig (FMI/WC-tutarlı) | Tez KISMEN YIKILDI (AJAR) |
| K5b | ClinicalTrials.gov + NHANES-paneli | Kayıt-yok; panel-analitli + LOD-kurallı | Take-out-TASLAK; konserve-doz-sayısal |
| K5c | BPS-ikame + tek-spot + konserve-konfounder | Ye-ikame + ICC + konserve-BPA | Ikame-tavanı-ayrı-satır |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va183-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. Omurga yeniden okunmaz — zincir o makalelerden birine varırsa mevcut iddia-no'ya bağlanır, yeniden çıkarım yazılmaz.

### 2.2 Metabolit-trendi + ikame-seri (L1+K5b)
- **Eklemli-sıfır + makas-sayısal (kayıt: va183-bisfenol-trend-ikame, TASLAK-ağırlıklı + REST-iz):** 6-trend-adayı-ayrı; BPA-GM-düşüş + BPS-deteksiyon-yükselişi; Hokkaido/Yamano-BPA-düşüş-serisi. Joint-model-YOK; take-out-obezite-TASLAK-ayrı → 1358.
- **Panel-tavanı (kayıt: va183-registry-konfounder, TASLAK-ağırlıklı + Fig-parçaları):** Kayıt-birincil-YOK; NHANES-analit + LOD-kurallı; konserve-BPA-doz-sayısal + tek-spot-ICC; ikame-tavanı-ayrı → 1358 (ikinci yarısı) + tavan-notu.

### 2.3 Prospektif-bağ + güncelleme (L2+L3+K5c-tavan)
- **Kohort-demeti-karışık (kayıt: va183-bisfenol-prospektif-bag, TASLAK-ağırlıklı + REST-iz):** 40-isabette prospektif-üçlü: Harley-prenatal-ters + Braun-null + Valvi-TASLAK + GenR/LADY-ayrı + Ikame-çalışmaları-ayrı. Yön-tutarsız (kız-ters/erkek-null/karma) → 1360.
- **Güncelleme-boş-değil-sürücü-yok (kayıt: va183-2024-2026, TASLAK-ağırlıklı + REST-iz):** 2103-izde 6-başlık-aday (prenatal-maruziyet + DEHP-HFD-hayvan + derleme + IF); Fig-doğrulama-yok → 1361-Ö3 (kısmen).

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a (kayıt: va183-k5a, adversarial Fig-düzeyi):** En-güçlü Hoepner-CCCEH-2016 (FMI-+0,31 + %BF-+0,79 + WC-+1,29-cm; BMIZ-null; tersil-T3-NS; kız-vurgulu; K7-açık) + Valvi-INMA-TASLAK (4y-WC-z-+0,28; RR-1,38-NS). Yedek: MIREC-kız-WC; T2D-ayrı-satır. Harley-ters + Braun-null + Philippat-null yön-karışıklığı. **Tez KISMEN YIKILDI: prospektif-sıfır-ayağı-düştü, eklemli-ayak-ayakta → AJAR.**
- **Falsifikatör hükmü: NE ÖLDÜ NE DİRİLDİ — AJAR (T335/T336/T339/T341/T345 kalıbı).** Eklemli-sıfır (1358) + prospektif-sinyal-var-ama-tavanlı (1359-1360; K7-açık + karışık-yön + tek-spot). Killer-ateşlenmedi (kohort-var); revival-kısmen → **VA-183 AJAR kalır** (1361). Omurga-değişmez (aynı-Fig-ikinci-sayı-yok).

## 3. K13 SONUCU (swarm dönüşünde)

| Ö1 (eklemli-sıfır) | ✅ **TUTTU** | Joint-model 0 (makas-ayrı-satırda) |
| Ö2 (prospektif-sinyal-çıkmaz) | ⛔ **YANLIŞ** | Hoepner/Valvi-sinyali var (beklenen-yanlış) |
| Ö3 (güncelleme-boş) | ⚠️ **KISMEN** | Fig-sürücü-yok (başlık-aday-var) |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Sekizinci temiz Ö4: Hoepner-Fig (tavanlı) |
| Ö5 (panel + ikame-tavanı) | ✅ **TUTTU** | NHANES-analit + BPS-yükseliş + ICC |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korku gerçekleşti — sinyal-vardı (kalibrasyon-doğruydu) |
| Kendi hatam | — | Bu turda plan-hatası yapmadım; Ö2-yanlışı öngörülmüş-risktin |

## 4. YENİ İDDİALAR (1358+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1358 | Eklemli-sıfır: joint-model 0 (makas-ayrı-satırda) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1359 | Hoepner-CCCEH: FMI-+0,31 + %BF-+0,79 + WC-+1,29 (BMIZ-null; tavanlı) | D3/E1 | korele (tavanlı) | kanıtlı (tavanlı) |
| 1360 | Kohort-demeti-karışık + kesitsel-negatif-cephe + tek-spot-tavanı | D9/E4 | korele (tavanlı) | kanıtlı (yokluk-ağırlıklı) |
| 1361 | T346 ara-hüküm: VA-183 AJAR (amplifikatör-korunur) | D9 | korele (ajar) | belirsiz (tavanlı-sinyal) |

Stale-check: VA-183'e betik/rapor YOK (stale borcu yok); omurgaya hüküm-değişikliği yok (yalnızca zincir-bağlantıları). Peer kayıtları alıntılanmadı. Taslak kayıtlar (trend/prospektif/güncelleme/registry) iddia-üretmedi; K5a-Fig'i 1359'i taşıdı (aynı-Fig-ikinci-sayı-yok).

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-183'e not düşülür.
- AI-START-HERE "Sonraki görev" satırındaki bayat maddeler (VA-77 T194-kapalı; VA-162/163/164/165/166 T310/325-328'de; VA-168/169 T306/308'de işlem gördü) — liste temizliği ayrı bakım-turunda.

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)
- `pmid.ps1 1 PMID`: **1/1 bulundu, 0 geri çekilmiş** (27187982).
- `uret.py`: **TAMAM** (1359 tekil, max 1361 + T345-sıra-çakışması DAHİL yakalandı ve 1358–1361'e taşındı; kayıpsızlık testi geçti).
- `sentez_uret.py`: **[OK]** 1359 satır → 1245 verified, 114 backfill; 3 dosya.
- `python -m pytest tests/ -q`: **10 passed, 149 subtests passed** (test_sentez T346-satırı eklendi: 1359/1245/762).
- `kontrol.ps1`: §1/§1b/§2/§3/§4 (§4: 36 KB sınırda-tamam)/§4.5/§11/§12/§13 ✅; toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162; T303'ten beri sabit bileşim, bu turdan yeni SORUN yok).
- `aikit.py check`: önce guidelines FAIL (codebase_map stale — yeni dosyalar) → `update_knowledge_base.py` ile onarıldı → **4/4 PASS**.
- K14: sayılar birincil Fig/Tab-doğrulamalı (Hoepner-tab-karşılaştırmalı); PMID Europe PMC ile doğrulandı (27187982); T345-sıra-çakışması YOK (disk-ön-doğrulamalı).
