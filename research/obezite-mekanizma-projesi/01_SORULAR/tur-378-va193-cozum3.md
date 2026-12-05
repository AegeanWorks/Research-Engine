# TUR 378: VA-193 — GÖÇMEN AJAR-ÇÖZÜM-3 TURU (KİNRA-SİBLİNG + DİAZ-NULL İKİLİĞİ; T371-KESİTİ)

`#VA-193` `#gocmen` `#AJAR-cozum3` `#Kinra` `#Diaz`

**Tarih:** 2026-11-05
**Hedef:** VA-193 AJAR-çözüm-3 (T371/1459-1462-bağlam): seçim-dirençli-sinyal-avı + Kinra-bağımsız-tekrar-avı + Diaz-tekrar-avı + validasyonlu-maruziyet-arama + ülke/SES-tavanı. Üçüncü-AJAR-çözüm-turu (T377-kalıbı). Omurga T371 + T299-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-seçim-dirençli-sinyal + validasyonlu-maruziyet → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (gradyan-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Seçim-tavanı:** seçim-ayarsız-gradyan nedensel-kanıt DEĞİL. **Maruziyet-tavanı:** maruziyet-karışık-G2-pik bağımsız-neden-kanıtı DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1487+ (disk-doğrulamalı: 1484 satır, max 1486, tekil).
**Sıra-güvenliği:** max-id + VA-193-yeni-dosya-yokluğu (va193-cozum3-*) yazım-ÖNCESİ diskten doğrulandı (T340–T377 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T378-satırı eklenecek, tavan-aşılırsa T364-T366-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-göçmen-3
- **Operasyonel tanım:** Kinra/Diaz-ikiliğini-çözen-yeni-bağımsız-kanıt (seçim-dirençli-sinyal veya validasyonlu-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + seçim/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Seçim-ayarsız-gradyan çözüm-kanıtı DEĞİL (seçim-tavanı ayrı-satırda).

### Maruziyet-tavanı
- **Operasyonel tanım:** Maruziyet-karışık-G2-pikinin bağımsız-neden-kanıtı-olarak taşınamazlığı; maruziyet-ayarlı-analiz tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Seçim-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Kinra-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-maruziyet-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Diaz-tekrarı + seçim-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Ülke/SES + ölçüm-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — seçim-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-dördüncü); Ö4-kalibrasyonu %60 (T377'de AJAR-sürdü).
### FALSİFİKATÖR (çift-yönlü): Yeni-seçim-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (gradyan-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (seçim-dirençli-avı + Kinra-tekrarı) + K5b Diaz-tekrarı + K5c maruziyet-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, maruziyet-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-193; çapraz-chunk iddia-no takibi (1459-1462 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va193-cozum3-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + seçim + doz) + Z5 (maruziyet-duyarlılık + validasyon) ayrı ayaklarda; seçim-ayarsız-gradyan çözüm-kanıtı sayılmayacak (seçim-tavanı).
- **Yanlış varsayımlar:** (a) kuşak-gradyan = neden (seçim-tavanı çürütür); (b) maruziyet-karışık = ayarlı (maruziyet-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) null = etkisizlik-değil-tavan. Ucuz alternatif: seçim-tekrarı + maruziyet önce okunur (tek Fig).
- **Revizyon:** K5c'ye maruziyet-ayar-denetimi eklendi (T371-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("migrant" OR migration) AND TITLE_ABS:(trend OR generation) AND TITLE_ABS:(obesity OR BMI))` | göçmen-serisi-güncellemesi |
| L2 | `TITLE_ABS((migration AND TITLE_ABS:(selection) AND TITLE_ABS:(obesity OR BMI)))` | seçim-dirençli-tekrar-avı |
| L3 | 2024–2026: göçmen-maruziyet-validasyonu-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (seçim-dirençli + Kinra-tekrarı) | aleyhte-çekirdek |
| K5b | Diaz-tekrarı + seçim-tavanı | ayrım/tavan |
| K5c | Maruziyet-ayarı + ülke/SES/ölçüm | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va193-cozum3-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 162-hit ilk-25 → 0 dörtlü-eklemli (5-Fig-adayı-sayılmadı); kayıt: va193-cozum3-trend-gocmen.md (TASLAK) → 1487.
- L2: seçim-tekrar-avı → repeat-YOK (Miwa-iHS + Zhou-rGE Fig-önizleme-ama-non-migration/sibling-dışı); kayıt: va193-cozum3-secim-tekrar.md (TASLAK) → 1487-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (28-hit); kayıt: va193-cozum3-guncelleme.md (TASLAK) → 1487-bağlamı.
- K5a: PAC-ballot-randomized-Fig (Stillman/Gibson/McKenzie; n=90-ICT; kontrol-%13→%42 + BMI-z-0,52→1,50; PMID-22329049) → 1488-YENİ-PRO.
- K5b: Diaz-2018-MxFLS-replikasyon-Fig (N=8485; obezite-ayarlı-null + HAMda-daha-ağır; PMID-30270953) → 1489-öldürücü-tavan.
- K5c: uniform-distrib-validasyon-YOK (V1-ROC + V2-kappa + V3-BMI/WHtR + V4-persentil + V5-ICC) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro PAC-lottery taşır (ballot-randomizasyon + ITT/IV + sibling/Fu-PINZMS-üçgeni) ama kohort-tek + kesit-HAM + çocuk-küçük-n → bağımsız-sürücü kuramaz.
- En-güçlü-tavan Diaz-2018: aynı-ekip + ölçümlü-BMI + 3-kıyaslı-null + ters-seçim → salmon-obezitede-çalışmaz.
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1487) + yeni-seçim-dirençli-pro-tavanlı (1488) + seçim-ters-null-tavanlı (1489) → **VA-193 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1490). Revival: ön-kayıtlı-seçim-çözen.

## 6. K13 SONCU

| Ö1 (seçim-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | PAC-lottery Fig-düzeyinde-geldi |
| Ö2 (Kinra-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Kinra-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Diaz-ters (öldürücü) |
| Ö5 (ülke/SES-tavanı) | ✅ **TUTTU** | ROC/kappa-tavanı + registry-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — lottery-pro Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Seçim-tavanı sinyali-öldürmedi, AJAR-güçlendirdi; T371-kesiti-korundu |

## 7. YENİ İDDİALAR (1487+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1487 | Eklemli-sıfır + sibling-aday + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1488 | PAC-lottery-pro (seçim-dirençli) | D2/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1489 | Diaz-replikasyon + ters-seçim (öldürücü) | D2/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1490 | T378 ara-hüküm: VA-193 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-193'e betik YOK (tavan-kolu; stale borcu yok); omurga + T371 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-378-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va193-cozum3-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1487+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va193 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** seçim-tavanı; maruziyet-karışması; binational-karışık.
