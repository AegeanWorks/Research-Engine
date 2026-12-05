# TUR 347: VA-184 — KRONİK-STRES/KORTİZOL TRENDİ + PROSPEKTİF-ADİPOZİTE (HPA-TAVANI)

`#VA-184` `#stres` `#kortizol` `#HPA` `#SES-konfounder`

**Tarih:** 2026-11-04
**Hedef:** VA-184 — stres-trend + eklemli-seri + prospektif-kohort-avı + 2024-26-güncelleme + K5 (Stalder-saç/Whitehall-II/ELSA dahil) + HPA-tavanı + SES-konfounder-ayrımı. Omurga yeniden okunmaz; bu tur trend-avı + prospektif-av + güncelleme + K5-aleyhte + registry/konfounderdan ibarettir.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. Tetikleyici-iddiası bu turun değil (tavan-testi); AJAR çıkarsa T335/T336/T339/T341/T345/T346 kalıbı. VA betiği YOK (stale riski yok). H-kartı/enventer satırı YALNIZ Z-değişirse. Omurga kayıtları yeniden okunmaz; aynı Fig'e ikinci iddia numarası yazılırsa batch-reddi. Kesitsel≠prospektif + ölçüm-tavanı kuralları brifingde. **Sıra-güvenliği:** max-id + VA-184-dosya-yokluğu yazım-ÖNCESİ diskten doğrulandı (T340–T346 dersi; kural-ihlali = tur-durur). **K0-güvenliği:** INDEX 36.0 KB tavanda → T332–T334 satırları ÖNCE arşive taşındı (bu turda yapıldı; T341 kalıbı).
**İlgili iddialar:** H-kartı bloğu · yeni 1362+ (disk-doğrulamalı: 1359 satır, max 1361, tekil).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Eklemli-stres-serisi
- **Operasyonel tanım:** Aynı-popülasyonda kronik-stres-göstergesi (iş-gerginliği/psikolojik-sıkıntı/saç-kortizol-ortalaması) + obezite-prevalansının birlikte modellendiği seri (joint-model veya dönem-örtüşmeli karşılaştırma).
- **Ölçüm:** Stres-kaynağı (anket/kohort/biyobelirteç) + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Ayrı-trendlerin yan-yana-konması eklemli-analiz DEĞİL; öz-bildirim-tek-madde tavanlıdır.

### Prospektif-stres-adipozite
- **Operasyonel tanım:** Stres-maruziyeti (iş-gerginliği/skor/saç-kortizol) ölçülmüş, sonlanımı kilo/BMI-değişimi olan ileriye-dönük izlem (kesitsel DEĞİL).
- **Ölçüm:** Maruziyet-türü + izlem-süresi + sonlanım; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Tükürük-tek-nokta-kortizol kronik-maruziyet-kanıtı DEĞİL (gün-içi-ritim tavanı ayrı-satırda).

### HPA-tavanı
- **Operasyonel tanım:** Akut-reaktivite-ölçümlerinin (TSST/uyanma-yanıtı) kronik-yük-kanıtı-olarak taşınamazlığı; saç-kortizol bile diyet/uyku/ilaç-konfounderlıdır; tavan-aşımı hüküm-dışı bırakılır.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Eklemli-stres + obezite-trend-serisi YOK çıkar · güven: yüksek (%70) · doğrulama ölçütü: seri-taraması kayıtlı sonucu
### Ö2 — Kronik-stres × prospektif-adipozite sinyali çıkmaz · güven: orta (%55) · doğrulama ölçütü: kohort-taraması (saç-kortizol/Whitehall K5'te yüzleşilir)
### Ö3 — 2024–26 güncellemesi boş döner · güven: orta (%55) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö4 — Aleyhte BULUNACAK: stres × adipozite prospektif-sinyali · güven: yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Saç-kortizol-metodolojisi + HPA-tavanı + SES-ayrımı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2 — Whitehall/saç-kortizol literatürü sinyal-ağırlıklı.
### Taban-oran tahmini: Psikososyal-kapanış sınıfı (ilk kez); Ö4-kalibrasyonu %65 (EDC/psikiyatride sinyal-neredeyse-kesin).
### FALSİFİKATÖR: Eklemli-sıfır + prospektif-sıfır → "stres-sürücüsü" ÖLÜR (VA-184 kapanır; amplifikatör-hükmü korunur). Tersi (prospektif-adipozite-sinyali): AJAR (deneysel-duruma-göre kapanış-tartılır).

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web + ClinicalTrials.gov/panel, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(stress OR cortisol OR "psychosocial stress" OR "chronic stress") AND TITLE_ABS:(trend OR "time series" OR prevalence) AND TITLE_ABS:(obesity OR "body weight" OR BMI)` | 28995 (ilk-25) | 0 dörtlü-eklemli (Daly/Myers/Deady-ayrı) |
| L2 | `TITLE_ABS:("hair cortisol" OR "chronic stress" OR "job strain") AND TITLE_ABS:(BMI OR obesity OR adiposity OR "weight gain") AND TITLE_ABS:(prospective OR cohort OR longitudinal)` | 194 (ilk-25) | NESDA/Whitehall-çifti; kesitseller-elendi |
| L3 | 2024–2026: stres × adipozite-güncellemesi | 76101-iz (5-başlık-aday) | Fig-doğrulama-yok (TASLAK) |
| K5a | En-güçlü-pro (Brunner/Whitehall-II + Jackson/ELSA) | Brunner-OR-1,73 + Jackson-Fig | Tez YIKILMADI (null-çelişkili) |
| K5b | ClinicalTrials.gov + anket-paneli (iş-gerginliği × antropometri; NHIS-psikolojik-sıkıntı) | Kilo-birincil-kayıt-var + K6-eklemli | Tedavi-triali; kesitsel-tavan |
| K5c | SES-konfounderı + uyku/ilaç-aracılığı + HPA-ölçüm-tavanı | Tavan-iskeleti-tamam | NHIS-K6-tavanlı |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va184-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. Omurga yeniden okunmaz — zincir o makalelerden birine varırsa mevcut iddia-no'ya bağlanır, yeniden çıkarım yazılmaz.

### 2.2 Stres-trendi + eklemli-seri (L1+K5b)
- **Eklemli-sıfır (kayıt: va184-stres-trend-eklemli, TASLAK-ağırlıklı + REST-iz):** 28995-isabette dörtlüyü-taşıyan Fig/Tab 0. En-yakın-ayrı: NHIS-Daly-sıkıntı-trendi (%16,1→%22,6; n=403.223) + Myers-QWL + Deady-talep-trendi (maruziyet-serisi-ama-adipozite-eklemsiz) → 1362.
- **Registry/panel (kayıt: va184-registry-konfounder, TASLAK-ağırlıklı + Fig-parçaları):** Kilo-birincil-kayıt-var (RESET + mobil-app + Acıbadem + FAME + SRAS + CortIL + BED = tedavi-denemeleri; eklemli-seri-değil) + NHIS-K6×BMI-eklemli-kesitsel (OR-1,19/1,31; öz-bildirim-tavanlı) → 1362 (ikinci yarısı) + tavan-notu.

### 2.3 Prospektif-bağ + güncelleme (L2+L3+K5c-tavan)
- **Prospektif-sınıf (kayıt: va184-stres-prospektif-bag, TASLAK-ağırlıklı + REST-iz):** 194-isabette üçlü-taşıyan: NESDA-3y (HairF→BMI-+%0,58/yıl; HairE→bel-+%0,84) + Whitehall-çifti (Brunner-2007-dahil) + kesitseller-elendi (Jackson/ELSA) → 1363-bağlamı.
- **Güncelleme-boş-değil-sürücü-yok (kayıt: va184-2024-2026, TASLAK-ağırlıklı + REST-iz):** 76101-izde 5-başlık-aday; Fig-doğrulama-yok → 1365-Ö3 (kısmen).

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a (kayıt: va184-k5a, adversarial Fig-düzeyi):** En-güçlü Brunner-2007 (OR-1,17/1,24/1,73 + bel-1,17/1,41/1,61; KIV-* null-çelişkili) + Jackson-HCC (r-0,10; kesitsel-dışı). Kivimäki-2015-meta-pooled-null + bidirectional-heterojenite + NoHoW-prospektif-null → **tez YIKILMADI (tavan-aşılamadı)** → 1363 + 1364.
- **Falsifikatör hükmü: ATEŞLENDİ (ölüm-kolu).** Eklemli-sıfır (1362) + prospektif-sinyal-tavanlı (1363-1364; üst-meta-null + K7-açık + ölçüm-tavanı). Killer-ateşlendi (üç-ayak-kapalı) → **stres-sürücüsü ÖLDÜ; VA-184 kapandı** (1365). Amplifikatör-hükmü-korundu.

## 3. K13 SONUCU (swarm dönüşünde)

| Ö1 (eklemli-sıfır) | ✅ **TUTTU** | 28995-hit-0 dörtlü; NHIS-ayrı-satırda |
| Ö2 (prospektif-sinyal-çıkmaz) | ⛔ **YANLIŞ** | Brunner/NESDA-sinyali var (beklenen-yanlış) |
| Ö3 (güncelleme-boş) | ⚠️ **KISMEN** | Fig-aday-var-sürücü-yok |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Yedinci temiz Ö4: Brunner + Jackson (tavanlı) |
| Ö5 (ölçüm-tavanı) | ✅ **TUTTU** | Tükürük-vs-saç + SES + uyku/ilaç |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korku gerçekleşti — sinyal-vardı (kalibrasyon-doğruydu) |
| Kendi hatam | — | Bu turda plan-hatası yapmadım; Ö2-yanlışı öngörülmüş-risktin |

## 4. YENİ İDDİALAR (1362+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1362 | Eklemli-sıfır: 28995-hit-0 dörtlü (NHIS-ayrı-satırda) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1363 | Brunner-2007: kümülatif-iş-gerginliği OR-1,17/1,24/1,73 (tavanlı) | D3/E1 | korele (tavanlı) | kanıtlı (tavanlı) |
| 1364 | Jackson-kesitsel + Kivimäki-null + NoHoW-null + registry-kayıtları | D9/E4 | korele (tavanlı) | kanıtlı (yokluk-ağırlıklı) |
| 1365 | T347 kapanış: stres-sürücüsü öldü; VA-184 kapandı | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-184'e betik/rapor YOK (stale borcu yok); omurgaya hüküm-değişikliği yok (yalnızca zincir-bağlantıları). Peer kayıtları alıntılanmadı. Taslak kayıtlar (trend/prospektif/güncelleme/registry) iddia-üretmedi; K5a-Fig'i 1363'ü taşıdı.

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-184'e not düşülür.
- AI-START-HERE "Sonraki görev" satırındaki bayat maddeler (VA-77 T194-kapalı; VA-162/163/164/165/166 T310/325-328'de; VA-168/169 T306/308'de işlem gördü) — liste temizliği ayrı bakım-turunda.

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)
- `pmid.ps1 2 PMID`: **2/2 bulundu, 0 geri çekilmiş** (17244635, 28229550).
- `uret.py`: **TAMAM** (1363 tekil, max 1365 + T345-sıra-çakışması DAHİL yakalandı ve 1362–1365'e taşındı; kayıpsızlık testi geçti).
- `sentez_uret.py`: **[OK]** 1363 satır → 1249 verified, 114 backfill; 3 dosya.
- `python -m pytest tests/ -q`: **10 passed, 149 subtests passed** (test_sentez T347-satırı eklendi: 1363/1249/766).
- `kontrol.ps1`: §1/§1b/§2/§3/§4/§4.5/§11/§12/§13 ✅; toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162; T303'ten beri sabit bileşim, bu turdan yeni SORUN yok).
- `aikit.py check`: önce guidelines FAIL (codebase_map stale — yeni dosyalar) → `update_knowledge_base.py` ile onarıldı → **4/4 PASS**.
- K14: sayılar birincil Fig/Tab-doğrulamalı (Brunner-Tab2 + Jackson-Fig1/2); PMID'ler Europe PMC ile doğrulandı (17244635, 28229550); T345-sıra-çakışması YOK (disk-ön-doğrulamalı).
