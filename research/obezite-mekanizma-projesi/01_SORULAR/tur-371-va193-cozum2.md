# TUR 371: VA-193 — GÖÇMEN AJAR-ÇÖZÜM-2 TURU (İSASİ-PRO + MARTİNEZ-NULL İKİLİĞİ)

`#VA-193` `#gocmen` `#AJAR-cozum2` `#Isasi` `#Martinez`

**Tarih:** 2026-11-05
**Hedef:** VA-193 AJAR-çözüm-2 (T356/1401-1404-bağlam): seçim-dirençli-sinyal-avı + Isasi-bağımsız-tekrar-avı + maruziyet-ayarlı-validasyon-arama + Martinez-tekrarı. İkinci-AJAR-çözüm-turu (T370-kalıbı). Omurga T356 + T299-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-seçim-dirençli-sinyal + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (gradyan-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Seçim-tavanı:** seçim-ayarsız-gradyan nedensel-kanıt DEĞİL. **Maruziyet-tavanı:** maruziyet-karışık-G2-pik bağımsız-neden-kanıtı DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1459+ (disk-doğrulamalı: 1456 satır, max 1458, tekil).
**Sıra-güvenliği:** max-id + VA-193-yeni-dosya-yokluğu (va193-cozum2-*) yazım-ÖNCESİ diskten doğrulandı (T340–T370 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T371-satırı eklenecek, tavan-aşılırsa T353-T354-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-göçmen
- **Operasyonel tanım:** Isasi/Martinez-ikiliğini-çözen-yeni-bağımsız-kanıt (seçim-dirençli-sinyal veya seçim-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + seçim/maruziyet-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Seçim-ayarsız-gradyan çözüm-kanıtı DEĞİL (seçim-tavanı ayrı-satırda).

### Seçim-tavanı
- **Operasyonel tanım:** Sağlıklı-göçmen-seçilimi/dönüş-seçiliminin kuşak-gradyanı-çözümü-olarak taşınamazlığı; seçim-duyarlılık-analizi tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Seçim-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Isasi-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Maruziyet-ayarlı-validasyon-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Martinez-tekrarı + seçim-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Ülke/SES + ölçüm-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — seçim-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (sekizinci); Ö4-kalibrasyonu %60 (T370'te AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-seçim-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (gradyan-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (seçim-dirençli-avı + Isasi-tekrarı) + K5b Martinez-tekrarı + K5c maruziyet-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, seçim-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-193; çapraz-chunk iddia-no takibi (1401-1404 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va193-cozum2-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + seçim + doz) + Z5 (maruziyet-duyarlılık + validasyon) ayrı ayaklarda; seçim-ayarsız-gradyan çözüm-kanıtı sayılmayacak (seçim-tavanı).
- **Yanlış varsayımlar:** (a) kuşak-gradyan = neden (seçim-tavanı çürütür); (b) maruziyet-karışık = ayarlı (maruziyet-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) null = etkisizlik-değil-tavan. Ucuz alternatif: seçim-tekrarı + maruziyet önce okunur (tek Fig).
- **Revizyon:** K5c'ye maruziyet-ayar-denetimi eklendi (T356-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("migrant" OR migration) AND TITLE_ABS:(trend OR generation) AND TITLE_ABS:(obesity OR BMI))` | göçmen-serisi-güncellemesi |
| L2 | `TITLE_ABS((migration AND TITLE_ABS:(selection) AND TITLE_ABS:(obesity OR BMI)))` | seçim-tekrar-avı |
| L3 | 2024–2026: göçmen-maruziyet-ayarlı-güncelleme | yeni-pencere |
| K5a | En-güçlü-pro (seçim-dirençli + Isasi-tekrarı) | aleyhte-çekirdek |
| K5b | Martinez-tekrarı + seçim-tavanı | ayrım/tavan |
| K5c | Maruziyet-ayarı + ülke/SES/ölçüm | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va193-cozum2-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 162-hit ilk-25 → 0 dörtlü-eklemli (5-TASLAK-aday-sayılmadı); kayıt: va193-cozum2-trend-gocmen.md (TASLAK) → 1459.
- L2: seçim-tekrar-avı → ADay-VAR (Fu/VanLandingham-2012-dönüş-null-Fig); kayıt: va193-cozum2-secim-tekrar.md (Fig) → 1459-bağlamı + 1460-kolu.
- L3: 2024-26-Fig-doğrulanmış-YOK (umbrella/scoping/NYC/snippet-sadece); kayıt: va193-cozum2-guncelleme.md (TASLAK) → 1459-bağlamı.
- K5a: Kinra-2020-IMS-Fig (n=2464-sibling; kentsel/kırsal-yağ/BMI/alım/harcama; PMC7413404) + Fu-dönüş-direnç → 1460-YENİ-PRO.
- K5b: Diaz-2016-Fig (N=2654; sınır-anı-obezite-ayarlı-ters; deport-0,549; PMC5735845) → 1461-öldürücü-tavan.
- K5c: uniform-distrib-validasyon-YOK (V1-V4/C1-C3/E1-E3-hepsi-tavan; Juarez/HIC-kilo-ikincil) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Kinra sibling-FE taşır (paylaşılan-ev + genetik-kısmi + boy/eğitim-null) + Fu-dönüş-null-direnç → seçim-gradyanı-aile-içi-doğrulanır.
- En-güçlü-tavan Diaz: sınır-anı-obezite-TERS + deport-güçlü-ters + 5/6-hastalık-ters → salmon-obezitede-çalışmaz (koşul-seçici).
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1459) + yeni-seçim-dirençli-pro-tavanlı (1460) + seçim-ters-null-tavanlı (1461) → **VA-193 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1462). Revival: ön-kayıtlı-seçim-çözen.

## 6. K13 SONCU

| Ö1 (seçim-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | Kinra-sibling + Fu-dönüş Fig-düzeyinde-geldi |
| Ö2 (Isasi-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Isasi-tekrar-YOK |
| Ö3 (maruziyet-ayarlı-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Diaz-ters (öldürücü) |
| Ö5 (ülke/SES-tavanı) | ✅ **TUTTU** | Validasyon-YOK + registry-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — sibling-pro Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Seçim-tavanı sinyali-öldürmedi, AJAR-güçlendirdi |

## 7. YENİ İDDİALAR (1459+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1459 | Eklemli-sıfır + sibling-aday + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1460 | Kinra-sibling-pro + Fu-dönüş-direnç (seçim-dirençli) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1461 | Diaz-ters + salmon-kırılması (öldürücü) | D2/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1462 | T371 ara-hüküm: VA-193 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-193'e betik YOK (tavan-kolu; stale borcu yok); omurga + T356 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.
## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-371-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va193-cozum2-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1459+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va193 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** seçim-tavanı; maruziyet-karışması; binational-karışık.
