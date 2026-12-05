# TUR 384: VA-192 — BEBEKLİK AJAR-ÇÖZÜM-4 TURU (DABELEA-TASLAK + RİCHMOND-NULL İKİLİĞİ; T377-KESİTİ)

`#VA-192` `#bebeklik` `#AJAR-cozum4` `#Dabelea` `#Richmond`

**Tarih:** 2026-11-05
**Hedef:** VA-192 AJAR-çözüm-4 (T377/1483-1486-bağlam): Dabelea-bağımsız-tekrar-avı + Richmond-tekrar-avı + validasyonlu-maruziyet-arama + sibling-çözüm-avı. Dördüncü-AJAR-çözüm-turu (T383-kalıbı). Omurga T377 + T370-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-Dabelea-dirençli-sinyal + validasyonlu-set → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Sibling-tavanı:** sibling-ayarsız-maternal-sinyal nedensel-kanıt DEĞİL. **Validasyon-tavanı:** valide-edilmemiş-regain-seti AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1511+ (disk-doğrulamalı: 1508 satır, max 1510, tekil).
**Sıra-güvenliği:** max-id + VA-192-yeni-dosya-yokluğu (va192-cozum4-*) yazım-ÖNCESİ diskten doğrulandı (T340–T383 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T384-satırı eklenecek, tavan-aşılırsa T379-T380-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-bebeklik-4
- **Operasyonel tanım:** Dabelea/Richmond-ikiliğini-çözen-yeni-bağımsız-kanıt (Dabelea-dirençli-sinyal veya validasyonlu-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + sibling/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Sibling-siz-pozitif çözüm-kanıtı DEĞİL (sibling-tavanı ayrı-satırda).

### Validasyon-tavanı-4
- **Operasyonel tanım:** Regain-prediktif-validasyonu-olmayan-trait-setinin AJAR-çözüm-kanıtına taşınamazlığı; set-kullanımı tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Dabelea-tam-metin-erişimi BULUNUR · güven: düşük (%35) · doğrulama ölçütü: erişim-taraması kayıtlı sonucu
### Ö2 — Dabelea-bağımsız-tekrar BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-maruziyet-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Richmond-tekrarı + ölçüm-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Anne-ladder + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — kapalı-erişim-açılabilir (TASLAK-çözülür).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-sekizinci); Ö4-kalibrasyonu %60 (T383'te AJAR-sürdü).
### FALSİFİKATÖR (çift-yönlü): Yeni-Dabelea-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Dabelea-erişim-avı + Dabelea-tekrarı) + K5b Richmond-tekrarı + K5c ölçüm-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, validasyon-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-192; çapraz-chunk iddia-no takibi (1483-1486 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va192-cozum4-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + sibling + doz) + Z5 (ölçüm-duyarlılık + validasyon) ayrı ayaklarda; sibling-siz-pozitif çözüm-kanıtı sayılmayacak (sibling-tavanı).
- **Yanlış varsayımlar:** (a) TASLAK = yokluk (değil — erişim-tavanı; Ö1-ayrı); (b) ölçüm-var = validasyon (ölçüm-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) null = etkisizlik-değil-tavan. Ucuz alternatif: erişim-yoklaması + Richmond-tekrarı önce okunur (tek Fig).
- **Revizyon:** K5a'ya Dabelea-erişim-yoklaması eklendi (T377-dersi: kapalı-erişim-TASLAK-kaldı). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("birth cohort" OR infant) AND TITLE_ABS:(trend) AND TITLE_ABS:(obesity OR adiposity))` | bebeklik-serisi-güncellemesi |
| L2 | `TITLE_ABS((maternal AND TITLE_ABS:(offspring) AND TITLE_ABS:(obesity)) AND TITLE_ABS:(sibling OR diabetes))` | Dabelea-erişim + tekrar-avı |
| L3 | 2024–2026: infant-adiposity-validation-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (Dabelea-erişimi + Dabelea-tekrarı) | aleyhte-çekirdek |
| K5b | Richmond-tekrarı + ölçüm-tavanı | ayrım/tavan |
| K5c | Ölçüm-validasyonu + anne-ladder + SES | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va192-cozum4-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 73-hit-ilk-25 → 0 dörtlü-eklemli (Fig-açılmadı); kayıt: va192-cozum4-trend-bebeklik.md (TASLAK) → 1511.
- L2: sibling-tekrar-avı → repeat-YOK (uniform-ARAMA; Fig-doğrulanamadı); kayıt: va192-cozum4-sibling-tekrar.md (TASLAK) → 1511-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (159-hit-snippet); kayıt: va192-cozum4-validasyon.md (TASLAK) → 1511-bağlamı.
- K5a: Lawlor-2011-Fig (n=146894-sibling; MWG→18y-BMI; obez-annede-within-+0,06-vs-between-+0,02; PMID-21562086) → 1512-YENİ-PRO.
- K5b: Lawlor-2008-Fig (n=4091-trio + 3263-IV; paternal-negatif + FTO-IV-çöküş; PMID-18336062) → 1513-öldürücü-tavan.
- K5c: uniform-distrib-validasyon-YOK (V1-V5 + M1-M3 + R1-R4) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Lawlor-2011 sibling-direnç taşır (46k-kardeşli + within/between + diyabet-ayarlı + Hausman-p=0,16) ama obez-altgrup-kırılgan + T370-dışı-bağımsızlık-sınırlı → bağımsız-sürücü kuramaz.
- En-güçlü-tavan Lawlor-2008: çift-triangülasyon (paternal-null + IV-çöküş) + DXA-FMI + HWE + non-paternity-robust → maternal-null-genetik-düzeyde.
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1511) + yeni-sibling-dirençli-pro-tavanlı (1512) + triangülasyon-null-tavanlı (1513) → **VA-192 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1514). Revival: ön-kayıtlı-sibling-çözen.

## 6. K13 SONCU

| Ö1 (Dabelea-erişim-açılır) | ❌ **YANLIŞ (kapalı-kaldı)** | Erişim-2026-da-açılmadı (TASLAK-sürer) |
| Ö2 (Dabelea-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Dabelea-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Lawlor-2008-triangülasyon (öldürücü) |
| Ö5 (ladder/SES-tavanı) | ✅ **TUTTU** | Öznel-SES + regain-YOK |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku boşa çıktı — erişim-açılmadı |
| Kendi hatam | — | Plan-hatası yok; Ö1-yok-yönünde-tuttu |

## 7. YENİ İDDİALAR (1511+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1511 | Eklemli-sıfır + sibling-aday-YOK + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1512 | Lawlor-2011-pro: sibling-dirençli-MWG→BMI | D2/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1513 | Lawlor-2008-null + triangülasyon (öldürücü) | D4/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1514 | T384 ara-hüküm: VA-192 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-192'ye betik VAR (uniform-tur-betik-çıktısı-kullanmadı); omurga + T377 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-384-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va192-cozum4-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1511+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va192 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** sibling-tavanı; ölçüm-tavanı; erişim-tavanı (TASLAK-kalabilir).
