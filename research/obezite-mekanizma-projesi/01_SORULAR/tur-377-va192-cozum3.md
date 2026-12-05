# TUR 377: VA-192 — BEBEKLİK AJAR-ÇÖZÜM-3 TURU (WRİGHT-TRİO + BOND-NULL İKİLİĞİ; T370-KESİTİ)

`#VA-192` `#bebeklik` `#AJAR-cozum3` `#Wright` `#Bond`

**Tarih:** 2026-11-05
**Hedef:** VA-192 AJAR-çözüm-3 (T370/1455-1458-bağlam): Wright-bağımsız-tekrar-avı + Bond-null-tekrar-avı + validasyonlu-maruziyet-arama + sibling-çözen-avı. Üçüncü-AJAR-çözüm-turu (T376-kalıbı). Omurga T370 + T297-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-sibling/trio-dirençli-sinyal + validasyonlu-set → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Sibling-tavanı:** sibling-ayarsız-maternal-sinyal nedensel-kanıt DEĞİL. **Validasyon-tavanı:** valide-edilmemiş-regain-seti AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1483+ (disk-doğrulamalı: 1480 satır, max 1482, tekil).
**Sıra-güvenliği:** max-id + VA-192-yeni-dosya-yokluğu (va192-cozum3-*) yazım-ÖNCESİ diskten doğrulandı (T340–T376 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T377-satırı eklenecek, tavan-aşılırsa T361-T363-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-bebeklik-3
- **Operasyonel tanım:** Wright/Bond-ikiliğini-çözen-yeni-bağımsız-kanıt (trio-dirençli-sinyal veya validasyonlu-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + sibling/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Sibling-siz-pozitif çözüm-kanıtı DEĞİL (sibling-tavanı ayrı-satırda).

### Validasyon-tavanı
- **Operasyonel tanım:** Regain-prediktif-validasyonu-olmayan-trait-setinin AJAR-çözüm-kanıtına taşınamazlığı; set-kullanımı tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Trio-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Wright-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-maruziyet-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Bond-tekrarı + ölçüm-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Anne-ladder + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — trio-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-üçüncü); Ö4-kalibrasyonu %60 (T376'da AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-trio-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (trio-dirençli-avı + Wright-tekrarı) + K5b Bond-tekrarı + K5c ölçüm-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, validasyon-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-192; çapraz-chunk iddia-no takibi (1455-1458 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va192-cozum3-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + sibling + doz) + Z5 (ölçüm-duyarlılık + validasyon) ayrı ayaklarda; sibling-siz-pozitif çözüm-kanıtı sayılmayacak (sibling-tavanı).
- **Yanlış varsayımlar:** (a) maternal-pozitif = neden (sibling-tavanı çürütür); (b) ölçüm-var = validasyon (ölçüm-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) null = etkisizlik-değil-tavan. Ucuz alternatif: Bond-tekrarı + ölçüm-tavanı önce okunur (tek Fig).
- **Revizyon:** K5c'ye validasyon-arama-denetimi eklendi (T370-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("birth cohort" OR infant) AND TITLE_ABS:(trend) AND TITLE_ABS:(obesity OR adiposity))` | bebeklik-trend-güncellemesi |
| L2 | `TITLE_ABS((maternal AND TITLE_ABS:(offspring) AND TITLE_ABS:(obesity) AND TITLE_ABS:(sibling OR "paternal negative")))` | trio/sibling-tekrar-avı |
| L3 | 2024–2026: infant-adiposity-validation-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (trio-dirençli + Wright-tekrarı) | aleyhte-çekirdek |
| K5b | Bond-tekrarı + DXA-validasyon-null | ayrım/tavan |
| K5c | Ölçüm-validasyonu + anne-ladder + SES | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va192-cozum3-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 211-hit ilk-25 → 0 dörtlü-eklemli (5-başlık-adayı-Fig-bekler-sayılmadı); kayıt: va192-cozum3-trend-bebeklik.md (TASLAK) → 1483.
- L2: trio-tekrar-avı → repeat-YOK (34-hit-0-Fig); kayıt: va192-cozum3-trio-tekrar.md (TASLAK) → 1483-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (5-hit-validasyon-0); kayıt: va192-cozum3-validasyon.md (TASLAK) → 1483-bağlamı.
- K5a: Dabelea-2000-Pima-TASLAK (sibling-diskordant + paternal-null + citedBy-857; kapalı-erişim-Fig-borcu) → 1484-TASLAK-pro.
- K5b: Richmond-2017-Fig (ALSPAC + Generation-R-pooled; MV-pozitif→MR-null; Tablo-2-Fig-2) → 1485-öldürücü-tavan.
- K5c: uniform-distrib-validasyon-YOK (regain-prediktif-hiçbirinde-YOK; trait-seti-kayıtsız) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Dabelea TASLAK-taşır (sibling + paternal-negatif + citedBy-857) ama kapalı-erişim → iddia-üretmez.
- En-güçlü-tavan Richmond: MV-MR-çöküşü + pooled-replikasyon + DXA-FMI + IV-validasyon → maternal-null-genetik-düzeyde.
- Falsifikatör: ATEŞLENMEDİ (karışık-kol). Eklemli-sıfır (1483) + TASLAK-pro-sadece (1484) + MR-null-tavanlı (1485) → **VA-192 AJAR (SÜRER; GÜÇLENMEDİ-ZAYIFLAMADI)** (1486). Revival: ön-kayıtlı-sibling-çözen.

## 6. K13 SONCU

| Ö1 (trio-dirençli-yok) | ✅ **TUTTU (Fig-düzeyinde-yok)** | TASLAK-aday-sayılmadı |
| Ö2 (Wright-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Wright-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Richmond-MR-null (öldürücü) |
| Ö5 (ladder/SES-tavanı) | ✅ **TUTTU** | Öznel-SES + regain-YOK |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku boşa çıktı — Fig-düzeyinde-sinyal-gelmedi |
| Kendi hatam | — | Plan-hatası yok; Ö1-yok-yönünde-tuttu |

## 7. YENİ İDDİALAR (1483+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1483 | Eklemli-sıfır + trio-aday-YOK + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1484 | Dabelea-TASLAK-pro (Fig-borcu) | D4/E4 | katkılı (TASLAK) | kanıtlı (tavanlı) |
| 1485 | Richmond-null + DXA-tavanı (öldürücü) | D4/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1486 | T377 ara-hüküm: VA-192 AJAR-sürer | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-192'ye betik VAR (uniform-tur-betik-çıktısı-kullanmadı); omurga + T370 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-377-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va192-cozum3-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1483+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va192 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** sibling-tavanı; ölçüm-tavanı; maruziyet-karışması.
