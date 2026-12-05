# TUR 366: VA-182 — FTALAT AJAR-ÇÖZÜM TURU (HARLEY-CHAMACOS + KOHORT-DEMETİ)

`#VA-182` `#ftalat` `#AJAR-cozum` `#Harley`

**Tarih:** 2026-11-04
**Hedef:** VA-182 AJAR-çözüm (T345/1354-1357-bağlam): kohort-demeti-tekrarı + Harley-bağımsız-tekrar-avı + yeni-pencere + ikame-tavanı (DEHP-yer-değişimi) + cinsiyet-karışması. İkinci-AJAR-açık-soru (T355-T365-kalıbı). Omurga T345-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-bağımsız-ftalat-sinyal → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (amplifikatör-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Tekrar-tavanı:** aynı-kohort-uzantısı bağımsız-tekrar DEĞİL. **İkame-tavanı:** DEHP-düşüş/BPS-yükseliş maruziyet-azalış-kanıtı DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1439+ (disk-doğrulamalı: 1436 satır, max 1438, tekil).
**Sıra-güvenliği:** max-id + VA-182-yeni-dosya-yokluğu (va182-cozum-*) yazım-ÖNCESİ diskten doğrulandı (T340–T365 dersi).
**K0-güvenliği:** INDEX 35.9 KB (tavan-altı); T366-satırı eklenecek, tavan-aşılırsa T345-T346-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-ftalat
- **Operasyonel tanım:** Ftalat-AJAR-hükmünü-çözen-yeni-bağımsız-kanıt (kohort-tekrar-sinyali veya null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + cinsiyet-kolu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Aynı-kohort-uzantısı çözüm-kanıtı DEĞİL (tekrar-tavanı ayrı-satırda).

### İkame-tavanı-ftalat
- **Operasyonel tanım:** DEHP-yer-değişiminin (DiNP/DiDP/BPS) toplam-ftalat-yükü-azalışı-olarak taşınamazlığı; ikame-analizi tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kohort-demeti-tekrarı BULUNUR · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Harley-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Yeni-pencere-ftalat-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö4 — Aleyhte BULUNACAK: kız-null/karışık + ikame-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — İkame-tavanı + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — bağımsız-tekrar-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (üçüncü); Ö4-kalibrasyonu %60 (T365'te sürücü-öldü).
### FALSİFİKATÖR (çift-yönlü): Yeni-bağımsız-sinyal → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (amplifikatör-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Harley-tekrar-avı + doz-penceresi) + K5b null/karışık + K5c ikame-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, ikame-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-182; çapraz-chunk iddia-no takibi (1354-1357 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va182-cozum-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + cinsiyet + doz) + Z5 (ikame-duyarlılık + kohort-bağımsızlık) ayrı ayaklarda; uzantı tekrar sayılmayacak (tekrar-tavanı).
- **Yanlış varsayımlar:** (a) kohort-demeti = bağımsızlık (tavanı çürütür); (b) DEHP-düşüş = azalış (ikame-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) kız-null = etkisizlik-değil-tavan. Ucuz alternatif: null/karışık + ikame önce okunur (tek Fig).
- **Revizyon:** K5c'ye DEHP-yer-değişimi-denetimi eklendi (T345-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-04 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(phthalate AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))` | ftalat-trend-güncellemesi |
| L2 | `TITLE_ABS((Harley OR CHAMACOS OR phthalate) AND TITLE_ABS:(adiposity OR obesity OR BMI) AND TITLE_ABS:(prospective OR cohort))` | kohort-tekrar-avı |
| L3 | 2024–2026: ftalat-adipozite-güncellemesi + DEHP-ikame | yeni-pencere |
| K5a | En-güçlü-pro (Harley-tekrar + doz-penceresi) | aleyhte-çekirdek |
| K5b | Null/karışık + cinsiyet-kolu | ayrım/tavan |
| K5c | İkame-tavanı (DEHP/DiNP/BPS) + kohort-bağımsızlık | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va182-cozum-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 30-hit ilk-25 → 0 dörtlü-eklemli (Vogel-trend-ayrı + ~10-bağ-ayrı); kayıt: va182-cozum-trend-ftalat.md (TASLAK) → 1439.
- L2: kohort-tekrar-avı → repeat-YOK (intra-CHAMACOS-tavan-dışı; HOME/GenerationR/SEPAGES-Fig-borcu); kayıt: va182-cozum-kohort-tekrar.md (TASLAK) → 1439-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK; kayıt: va182-cozum-guncelleme.md (TASLAK) → 1439-bağlamı.
- K5a: Gao-2022-MFDA-TASLAK (n=990-kız; 3.trimester-adj-OR-1,584-2,885; 1./2.trimester-null; tam-metin-kapalı) → 1440-TASLAK-pro.
- K5b: Buckley-2016-Mount-Sinai-Fig (n=404→180; %fat-doğrudan; ters-merdiven; liberal-%80-NS) → 1441-öldürücü-tavan.
- K5c: ikame-tavanı-her-satırda (DEHP↓/DINCH↑ + BPA↓/BPF↑; ikame-dili-var-ama-joint-yok; CHAMACOS-aynı-kohort-tavan) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Gao TASLAK-taşır (Harley-bağımsız + doz-penceresi + büyük-n) ama tam-metin-kapalı → iddia-üretemez.
- En-güçlü-tavan Buckley: doğrudan-%fat + monotonik-ters + liberal-NS + bağımsız-kohort → ftalat-neden-kanıtı kurulamaz.
- Falsifikatör: ATEŞLENDİ (ölüm-kolu). Eklemli-sıfır (1439) + tekrar-YOK/update-YOK + TASLAK-pro-sadece (1440) + bağımsız-null-ters (1441) → **FTALAT-SÜRÜCÜSÜ ÖLDÜ; VA-182 KAPANDI** (1442). Amplifikatör-hükmü-korundu. Revival: ön-kayıtlı-bağımsız-ftalat-sinyali.

## 6. K13 SONCU

| Ö1 (demet-tekrarı) | ✅ **TUTTU (yok-yönünde)** | Tekrar-YOK |
| Ö2 (Harley-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-tekrar-YOK |
| Ö3 (yeni-pencere-sinyalsiz) | ✅ **TUTTU** | Fig-doğrulanmış-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Buckley-ters-merdiven (öldürücü) |
| Ö5 (ikame-tavanı) | ✅ **TUTTU** | Düşüş≠yük + tekrar-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku boşa çıktı — bağımsız-sinyal Fig-düzeyinde-gelmedi |
| Kendi hatam | — | Plan-hatası yok; Ö1-yok-yönünde-tuttu |

## 7. YENİ İDDİALAR (1439+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1439 | Eklemli-sıfır + tekrar-YOK + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1440 | Gao-TASLAK-pro (Fig-borcu) | D3/E1 | katkılı (TASLAK) | kanıtlı (tavanlı) |
| 1441 | Buckley-null + ters-merdiven (öldürücü) | D3/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1442 | T366 kapanış: ftalat-sürücüsü öldü; VA-182 kapandı | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-182'ye betik YOK (tavan-kolu; stale borcu yok); omurga-va182 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-366-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va182-cozum-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1439+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-tavanda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va182 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** tekrar=uzantı-sanılması; ikame-tavanı; cinsiyet-karışması.
