# TUR 376: VA-170 — PFAS AJAR-ÇÖZÜM-2 TURU (ZHANG-PRO + HARTMAN-NULL İKİLİĞİ; T369-KESİTİ)

`#VA-170` `#PFAS` `#AJAR-cozum2` `#Zhang` `#Hartman`

**Tarih:** 2026-11-05
**Hedef:** VA-170 AJAR-çözüm-2 (T369/1451-1454-bağlam): Cardenas-dışı-dirençli-sinyal-avı + Zhang-bağımsız-tekrar-avı + validasyonlu-maruziyet-arama + Hartman-tekrarı. İkinci-AJAR-çözüm-turu (T375-kalıbı). Omurga T369 + T336-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-dirençli-sinyal + validasyonlu-maruziyet → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Plasebo-tavanı:** plasebo-etkileşimi nedensel-kanıt DEĞİL. **İkame-tavanı:** GenX/ADONA-yükseliş PFOA-düşüş-kanıtı DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1479+ (disk-doğrulamalı: 1476 satır, max 1478, tekil).
**Sıra-güvenliği:** max-id + VA-170-yeni-dosya-yokluğu (va170-cozum2-*) yazım-ÖNCESİ diskten doğrulandı (T340–T375 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T376-satırı eklenecek, tavan-aşılırsa T361-T363-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-PFAS-2
- **Operasyonel tanım:** Zhang/Hartman-ikiliğini-çözen-yeni-bağımsız-kanıt (dirençli-sinyal veya validasyonlu-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + maruziyet/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Aynı-kohort-uzantısı çözüm-kanıtı DEĞİL (tekrar-tavanı ayrı-satırda).

### Plasebo-tavanı
- **Operasyonel tanım:** Plasebo-kolu-etkileşiminin (Cardenas-paterni) nedensel-kanıt-olarak taşınamazlığı; etkileşim-analizi tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Cardenas-dışı-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Zhang-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-maruziyet-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Hartman-tekrarı + ikame-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — GenX/ADONA-ikame-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-ikinci); Ö4-kalibrasyonu %60 (T375'te AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (dirençli-avı + Zhang-tekrarı) + K5b Hartman-tekrarı + K5c ikame-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, plasebo-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-170; çapraz-chunk iddia-no takibi (1451-1454 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va170-cozum2-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + cinsiyet + doz) + Z5 (ikame-duyarlılık + kohort-bağımsızlık) ayrı ayaklarda; uzantı tekrar sayılmayacak (tekrar-tavanı).
- **Yanlış varsayımlar:** (a) kohort-demeti = bağımsızlık (tavanı çürütür); (b) PFOA-düşüş = azalış (ikame-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) plasebo-etkileşim = neden (plasebo-tavanı). Ucuz alternatif: null/karışık + ikame önce okunur (tek Fig).
- **Revizyon:** K5c'ye GenX/ADONA-yer-değişimi-denetimi eklendi (T369-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(PFAS AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))` | PFAS-trend-güncellemesi |
| L2 | `TITLE_ABS((Cardenas AND TITLE_ABS:(adiposity OR obesity)) OR TITLE_ABS:(PFAS AND placental AND prospective))` | dirençli-tekrar-avı |
| L3 | 2024–2026: PFAS-maruziyet-validasyonu-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (dirençli + Zhang-tekrarı) | aleyhte-çekirdek |
| K5b | Hartman-tekrarı + kız-null-tavanı | ayrım/tavan |
| K5c | İkame-tavanı (PFOA/GenX/ADONA) + kohort-bağımsızlık | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va170-cozum2-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 19-hit ilk-25 → 0 dörtlü-eklemli (2-Fig-adayı-sayılmadı); kayıt: va170-cozum2-trend-pfas.md (TASLAK) → 1479.
- L2: dirençli-tekrar-avı → repeat-YOK (469-hit-ilk-25; 2-aday Cardenas-ortak-yazarlı/Fig-kapalı-sayılmadı); kayıt: va170-cozum2-direnc-tekrar.md (TASLAK) → 1479-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (24-hit-0-joint); kayıt: va170-cozum2-guncelleme.md (TASLAK) → 1479-bağlamı.
- K5a: Ding-2021-SWAN-Fig (n=1381; PFOS +4,3-kg + yağ +2,7-kg + hız-3x; n-PFOA +4,6-kg; PMC8384652) → 1480-YENİ-PRO.
- K5b: Frangione-2024-meta-Fig (prenatal-PFOS +0,001-z + WCz-−0,001 + postnatal-ters; PMC10824662) → 1481-öldürücü-tavan.
- K5c: ikame-joint-YOK (GenX/ADONA-0-saptama + NHANES-<%0,4-LOD; joint-model-YOK) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Ding Cardenas-dirençli taşır (doğal-trajektori + normal-kilo-dahil + DXA+hız + PFOS/PFOA-yön-uyumu + T369da-TASLAK-olan-çıkarım) → bağımsız-sürücü kuramaz (tekrar-tavanı-sürer).
- En-güçlü-tavan Frangione: preregistereli-meta + prenatal-sıkı-sıfır + postnatal-ters + kısa-zincir-ters → plasebo-penceresi-driver-kurulamaz.
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1479) + yeni-dirençli-pro-tavanlı (1480) + meta-ters-tavanlı (1481) → **VA-170 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1482). Revival: ön-kayıtlı-PFAS-tekrarı.

## 6. K13 SONCU

| Ö1 (dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | Ding-Fig-düzeyinde-geldi (T369-tekrar-tavanlıydı) |
| Ö2 (Zhang-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Zhang-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Frangione-ters (öldürücü) |
| Ö5 (ikame-tavanı) | ✅ **TUTTU** | Joint-YOK + tekrar-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Kısmi-gerçekleşti — kohort-tekrar-YOK-ama-mekanik-pro-VAR |
| Kendi hatam | Ö1-yönü | Direnç-tavanı sinyali-öldürmedi, AJAR-güçlendirdi; T369-kesiti-korundu |

## 7. YENİ İDDİALAR (1479+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1479 | Eklemli-sıfır + dirençli-tekrar-YOK + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1480 | Ding-pro: PFOS/PFOA-doğal-trajektori (+4,3/+4,6-kg) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1481 | Frangione-meta-ters + kısa-zincir-ters (öldürücü) | D3/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1482 | T376 ara-hüküm: VA-170 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-170'e betik YOK (tavan-kolu; stale borcu yok); omurga + T369 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-376-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va170-cozum2-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1479+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va170 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** plasebo-etkileşim-sanılması; ikame-tavanı; kohort-tekrarı.
