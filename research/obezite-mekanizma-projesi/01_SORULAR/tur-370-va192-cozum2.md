# TUR 370: VA-192 — BEBEKLİK AJAR-ÇÖZÜM-2 TURU (DENG-PRO + HAWKİNS-NULL İKİLİĞİ)

`#VA-192` `#bebeklik` `#AJAR-cozum2` `#Deng` `#Hawkins`

**Tarih:** 2026-11-05
**Hedef:** VA-192 AJAR-çözüm-2 (T355/1397-1400 + T297/1200-1204-bağlam): sibling-dirençli-sinyal-avı + Deng-bağımsız-tekrar-avı + validasyonlu-ölçüm-arama + Hawkins-tekrar-avı. İkinci-AJAR-çözüm-turu (T364-T369-kalıbı). Omurga T355 + T297-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-sibling-dirençli-sinyal + validasyonlu-set → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Sibling-tavanı:** sibling-siz-pozitif nedensel-kanıt DEĞİL. **Ölçüm-tavanı:** validate-edilmemiş-set AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1455+ (disk-doğrulamalı: 1452 satır, max 1454, tekil).
**Sıra-güvenliği:** max-id + VA-192-yeni-dosya-yokluğu (va192-cozum2-*) yazım-ÖNCESİ diskten doğrulandı (T340–T369 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T370-satırı eklenecek, tavan-aşılırsa T341-T344-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-bebeklik
- **Operasyonel tanım:** Deng/Hawkins-ikiliğini-çözen-yeni-bağımsız-kanıt (sibling-dirençli-sinyal veya validasyonlu-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + sibling/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Sibling-siz-pozitif çözüm-kanıtı DEĞİL (sibling-tavanı ayrı-satırda).

### Sibling-tavanı
- **Operasyonel tanım:** Sibling-ayarsız-maternal-sinyalin nedensel-kanıt-olarak taşınamazlığı; sibling-duyarlı-analiz tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Sibling-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Deng-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-ölçüm-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Hawkins-tekrarı + ölçüm-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Anne-ladder + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — sibling-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (yedinci); Ö4-kalibrasyonu %60 (T369'da AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-sibling-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (sibling-dirençli-avı + Deng-tekrarı) + K5b Hawkins-tekrarı + K5c ölçüm-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, sibling-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-192; çapraz-chunk iddia-no takibi (1397-1400 + 1200-1204 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va192-cozum2-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + sibling + doz) + Z5 (ölçüm-duyarlılık + validasyon) ayrı ayaklarda; sibling-siz-pozitif çözüm-kanıtı sayılmayacak (sibling-tavanı).
- **Yanlış varsayımlar:** (a) maternal-pozitif = neden (sibling-tavanı çürütür); (b) ölçüm-var = validasyon (ölçüm-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) null = etkisizlik-değil-tavan. Ucuz alternatif: sibling-null-tekrarı + ölçüm-tavanı önce okunur (tek Fig).
- **Revizyon:** K5c'ye validasyon-arama-denetimi eklendi (T355-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("infant" OR "early life") AND TITLE_ABS:(trend) AND TITLE_ABS:(obesity OR adiposity))` | bebeklik-trend-güncellemesi |
| L2 | `TITLE_ABS((maternal AND TITLE_ABS:(offspring) AND TITLE_ABS:(obesity) AND TITLE_ABS:(sibling)))` | sibling-tekrar-avı |
| L3 | 2024–2026: bebeklik-adipozite-ölçüm-validasyonu-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (sibling-dirençli + Deng-tekrarı) | aleyhte-çekirdek |
| K5b | Hawkins-tekrarı + sibling-null | ayrım/tavan |
| K5c | Ölçüm-validasyonu + anne-ladder + SES | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va192-cozum2-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 172-hit ilk-25 → 0 dörtlü-eklemli (3-Fig-adayı-sayılmadı); kayıt: va192-cozum2-trend-bebeklik.md (TASLAK) → 1455.
- L2: sibling-tekrar-avı → ADay-VAR (Lawlor-2011-within-sibling-diyabet-Fig); kayıt: va192-cozum2-sibling-tekrar.md (Fig) → 1455-bağlamı + 1456-kolu.
- L3: 2024-26-Fig-doğrulanmış-YOK (MIBCRS-abstract-adayı-sadece); kayıt: va192-cozum2-validasyon.md (TASLAK) → 1455-bağlamı.
- K5a: Wright-2025-trio-MR-Fig (n=2630; maternal-fenotipik + paternal-null; MR-maternal + direkt-kalıtım-blokeli; PMID-40763113) + Lawlor-sibling-direnç → 1456-YENİ-PRO.
- K5b: Bond-2022-MR-null-Fig (non-transmitted-PRS; MV-çöker-MRda; DXA-FMI-validasyonlu; PMID-35101027) → 1457-öldürücü-tavan.
- K5c: ölçüm-validasyon-YOK (regain-prediktif-hiçbirinde; maternal-ladder-sadece-öz-bildirim) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Wright trio-MR taşır (direkt-kalıtım-blokeli + paternal-negatif-kontrol + maternal-özgül-indirect) + Lawlor-sibling-direnç → sibling-tavanı-aşılır.
- En-güçlü-tavan Bond: MV-MR-çöküşü + DXA-validasyon + BW-pozitif-kontrol → maternal-null-genetik-düzeyde.
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1455) + yeni-sibling-dirençli-pro-tavanlı (1456) + MR-null-tavanlı (1457) → **VA-192 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1458). Revival: ön-kayıtlı-sibling-çözen.

## 6. K13 SONCU

| Ö1 (sibling-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | Wright-trio + Lawlor-within Fig-düzeyinde-geldi |
| Ö2 (Deng-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Deng-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Bond-MR-null (öldürücü) |
| Ö5 (ladder/SES-tavanı) | ✅ **TUTTU** | Öznel-SES + regain-YOK |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — trio-MR Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Sibling-tavanı sinyali-öldürmedi, AJAR-güçlendirdi |

## 7. YENİ İDDİALAR (1455+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1455 | Eklemli-sıfır + sibling-aday + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1456 | Wright-trio-pro + Lawlor-direnç (sibling-dirençli) | D4/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1457 | Bond-null + DXA-tavanı (öldürücü) | D4/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1458 | T370 ara-hüküm: VA-192 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-192'ye betik VAR (uniform-tur-betik-çıktısı-kullanmadı); omurga + T355 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-370-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va192-cozum2-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1455+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va192 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** sibling-tavanı; ölçüm-tavanı; maruziyet-karışması.
