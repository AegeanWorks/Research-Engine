# TUR 367: VA-183 — BİSFENOL AJAR-ÇÖZÜM TURU (HOEPNER-CCCEH + KOHORT-DEMETİ)

`#VA-183` `#bisfenol` `#AJAR-cozum` `#Hoepner`

**Tarih:** 2026-11-04
**Hedef:** VA-183 AJAR-çözüm (T346/1358-1361-bağlam): kohort-demeti-tekrarı + Hoepner-bağımsız-tekrar-avı + yeni-pencere (BPA-düşüş/BPS-yükseliş) + ikame-tavanı (BPS/BPF) + cinsiyet-karışması. Üçüncü-AJAR-açık-soru (T366-kalıbı). Omurga T346-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-bağımsız-bisfenol-sinyal → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (amplifikatör-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Tekrar-tavanı:** aynı-kohort-uzantısı bağımsız-tekrar DEĞİL. **İkame-tavanı:** BPA-düşüş/BPS-yükseliş maruziyet-azalış-kanıtı DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1443+ (disk-doğrulamalı: 1440 satır, max 1442, tekil).
**Sıra-güvenliği:** max-id + VA-183-yeni-dosya-yokluğu (va183-cozum-*) yazım-ÖNCESİ diskten doğrulandı (T340–T366 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T367-satırı eklenecek, tavan-aşılırsa T345-T346-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-bisfenol
- **Operasyonel tanım:** Bisfenol-AJAR-hükmünü-çözen-yeni-bağımsız-kanıt (kohort-tekrar-sinyali veya null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + cinsiyet-kolu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Aynı-kohort-uzantısı çözüm-kanıtı DEĞİL (tekrar-tavanı ayrı-satırda).

### İkame-tavanı-bisfenol
- **Operasyonel tanım:** BPA-yer-değişiminin (BPS/BPF) toplam-bisfenol-yükü-azalışı-olarak taşınamazlığı; ikame-analizi tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kohort-demeti-tekrarı BULUNUR · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Hoepner-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Yeni-pencere-BPS-yükseliş-sinyalsiz · güven: orta (%55) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö4 — Aleyhte BULUNACAK: kız-null/karışık + ikame-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — BPS/BPF-ikame-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — bağımsız-tekrar-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (dördüncü); Ö4-kalibrasyonu %60 (T366'da sürücü-öldü).
### FALSİFİKATÖR (çift-yönlü): Yeni-bağımsız-sinyal → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (amplifikatör-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Hoepner-tekrar-avı + doz-penceresi) + K5b null/karışık + K5c ikame-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, ikame-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-183; çapraz-chunk iddia-no takibi (1358-1361 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va183-cozum-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + cinsiyet + doz) + Z5 (ikame-duyarlılık + kohort-bağımsızlık) ayrı ayaklarda; uzantı tekrar sayılmayacak (tekrar-tavanı).
- **Yanlış varsayımlar:** (a) kohort-demeti = bağımsızlık (tavanı çürütür); (b) BPA-düşüş = azalış (ikame-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) kız-null = etkisizlik-değil-tavan. Ucuz alternatif: null/karışık + ikame önce okunur (tek Fig).
- **Revizyon:** K5c'ye BPS/BPF-yer-değişimi-denetimi eklendi (T346-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-04 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(bisphenol AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))` | bisfenol-trend-güncellemesi |
| L2 | `TITLE_ABS((Hoepner OR CCCEH OR bisphenol) AND TITLE_ABS:(adiposity OR obesity OR BMI) AND TITLE_ABS:(prospective OR cohort))` | kohort-tekrar-avı |
| L3 | 2024–2026: bisfenol-adipozite-güncellemesi + BPS-ikame | yeni-pencere |
| K5a | En-güçlü-pro (Hoepner-tekrar + doz-penceresi) | aleyhte-çekirdek |
| K5b | Null/karışık + cinsiyet-kolu | ayrım/tavan |
| K5c | İkame-tavanı (BPA/BPS/BPF) + kohort-bağımsızlık | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va183-cozum-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 37-hit ilk-25 → 0 dörtlü-eklemli (Vogel-temporal-ayrı + ~9-11-bağ-ayrı); kayıt: va183-cozum-trend-bisfenol.md (TASLAK) → 1443.
- L2: kohort-tekrar-avı → repeat-YOK (HOME/CHAMACOS/MIREC-abstract-adayı-sayılmadı; CCCEH-uzantı-tavan-dışı); kayıt: va183-cozum-kohort-tekrar.md (TASLAK) → 1443-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (8-aday-izleme-listesi); kayıt: va183-cozum-guncelleme.md (TASLAK) → 1443-bağlamı.
- K5a: Guo-2020-Maanshan-TASLAK (n=430-kız; 3.trimester-adj-OR-1,584-2,885; p-trend-0,022; tam-metin-kapalı) → 1444-TASLAK-pro.
- K5b: Harley-2013-CHAMACOS-Fig-tamamlama (n=311; prenatal-kız-ters-OR-0,38 + erkek-null + sex-NS; 9y-kesit-pozitif-karşıtı) → 1445-öldürücü-tavan.
- K5c: ikame-tavanı-her-satırda (BPA↓/BPS↑-Ye + ubikiter-Lehmler + Prop65 + DINCH-ters-Hunt; ikame-joint-yok; kohort-çapası-CHAMACOS-aynı) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Guo TASLAK-taşır (Hoepner-bağımsız + monoton-pencere + büyük-OR) ama tam-metin-kapalı → iddia-üretmez.
- En-güçlü-tavan Harley-ters: prenatal-kız-TERS (OR-0,38) + erkek-null + sex-NS + aynı-kohort-kesit-karşıtı → bisfenol-neden-kanıtı kurulamaz.
- Falsifikatör: ATEŞLENDİ (ölüm-kolu). Eklemli-sıfır (1443) + tekrar-YOK/update-YOK + TASLAK-pro-sadece (1444) + prenatal-ters-tavan (1445) → **BİSFENOL-SÜRÜCÜSÜ ÖLDÜ; VA-183 KAPANDI** (1446). Amplifikatör-hükmü-korundu. Revival: ön-kayıtlı-bağımsız-bisfenol-sinyali.

## 6. K13 SONCU

| Ö1 (demet-tekrarı) | ✅ **TUTTU (yok-yönünde)** | Tekrar-YOK |
| Ö2 (Hoepner-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-tekrar-YOK |
| Ö3 (yeni-pencere-sinyalsiz) | ✅ **TUTTU** | Fig-doğrulanmış-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Harley-ters-tavan (öldürücü) |
| Ö5 (ikame-tavanı) | ✅ **TUTTU** | Düşüş≠yük + tekrar-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku boşa çıktı — bağımsız-sinyal Fig-düzeyinde-gelmedi |
| Kendi hatam | — | Plan-hatası yok; Ö1-yok-yönünde-tuttu |

## 7. YENİ İDDİALAR (1443+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1443 | Eklemli-sıfır + tekrar-YOK + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1444 | Guo-TASLAK-pro (Fig-borcu) | D3/E1 | katkılı (TASLAK) | kanıtlı (tavanlı) |
| 1445 | Harley-ters-Fig-tamamlama (öldürücü) | D3/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1446 | T367 kapanış: bisfenol-sürücüsü öldü; VA-183 kapandı | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-183'e betik YOK (tavan-kolu; stale borcu yok); omurga-va183 yeniden-okunmadı (Harley-Fig-tamamlama-tek-boyut-Fig-derinleştirme). Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-367-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va183-cozum-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1443+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va183 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** tekrar=uzantı-sanılması; ikame-tavanı; cinsiyet-karışması.
