# TUR 380: VA-195 — MAKRO AJAR-ÇÖZÜM-3 TURU (HARA-PRO + SAWADA-NULL İKİLİĞİ; T373-KESİTİ)

`#VA-195` `#makro` `#AJAR-cozum3` `#Hara` `#Sawada`

**Tarih:** 2026-11-05
**Hedef:** VA-195 AJAR-çözüm-3 (T373/1467-1470-bağlam): faz-dirençli-sinyal-avı + Hara-bağımsız-tekrar-avı + validasyonlu-dağılım-arama + Sawada-tekrarı. Üçüncü-AJAR-çözüm-turu (T379-kalıbı). Omurga T373 + T358-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-faz-dirençli-sinyal + validasyonlu-dağılım → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (dağılım-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Faz-tavanı:** faz-1-pozitifi faz-2-kanıtı DEĞİL. **Dağılım-tavanı:** valide-edilmemiş-dağılım AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1495+ (disk-doğrulamalı: 1492 satır, max 1494, tekil).
**Sıra-güvenliği:** max-id + VA-195-yeni-dosya-yokluğu (va195-cozum3-*) yazım-ÖNCESİ diskten doğrulandı (T340–T379 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T380-satırı eklenecek, tavan-aşılırsa T367-T368-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-makro-3
- **Operasyonel tanım:** Hara/Sawada-ikiliğini-çözen-yeni-bağımsız-kanıt (faz-dirençli-sinyal veya validasyonlu-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + faz/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Faz-1-pozitifi çözüm-kanıtı DEĞİL (faz-tavanı ayrı-satırda).

### Faz-tavanı-3
- **Operasyonel tanım:** Faz-dirençli-tercihin faz-2-adipozite-kanıtı-olarak taşınamazlığı; faz-ayrımlı-analiz tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Faz-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Hara-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-dağılım-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Sawada-tekrarı + faz-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Dağılım/ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — faz-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-beşinci); Ö4-kalibrasyonu %60 (T379'da AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-faz-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (dağılım-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (faz-dirençli-avı + Hara-tekrarı) + K5b Sawada-tekrarı + K5c dağılım-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, faz-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-195; çapraz-chunk iddia-no takibi (1467-1470 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va195-cozum3-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + faz + doz) + Z5 (dağılım-duyarlılık + validasyon) ayrı ayaklarda; faz-1-pozitifi çözüm-kanıtı sayılmayacak (faz-tavanı).
- **Yanlış varsayımlar:** (a) wanting = alım (faz-tavanı çürütür); (b) dağılım-var = validasyon (dağılım-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) null = etkisizlik-değil-tavan. Ucuz alternatif: Sawada-tekrarı + faz-ayrımı önce okunur (tek Fig).
- **Revizyon:** K5c'ye TZP-DOM/Japon-karşılaştırma-denetimi eklendi (T373-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("macronutrient preference" OR wanting) AND TITLE_ABS:(trend OR distribution) AND TITLE_ABS:(obesity))` | makro-serisi-güncellemesi |
| L2 | `TITLE_ABS((wanting AND TITLE_ABS:(weight OR intake) AND TITLE_ABS:(prospective OR cohort)))` | faz-tekrar-avı |
| L3 | 2024–2026: makro-dağılım-validasyonu-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (faz-dirençli + Hara-tekrarı) | aleyhte-çekirdek |
| K5b | Sawada-tekrarı + faz-tavanı | ayrım/tavan |
| K5c | Dağılım-validasyonu + TZP-DOM + SES | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va195-cozum3-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 12-hit ilk-25 → 0 dörtlü-eklemli (1-başlık-adayı-Fig-borcu-sayılmadı); kayıt: va195-cozum3-trend-makro.md (TASLAK) → 1495.
- L2: faz-tekrar-avı → ADay-VAR (Alves-2026-Fig-borcu + FOODY/Play-gürültü-sayılmadı); kayıt: va195-cozum3-faz-tekrar.md (TASLAK) → 1495-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (69-hit-snippet-sadece); kayıt: va195-cozum3-guncelleme.md (TASLAK) → 1495-bağlamı.
- K5a: Wharton-2023-STEP-5-CoEQ-Fig (n=174-RKÇ; craving/yağ-seçici-sürekli + tatlı-geçici; kilo-ETD-−12,4pp; PMID-36655300) → 1496-YENİ-PRO.
- K5b: Wilson-vending-RKÇ-Fig (enerji-−%76 + mutlak-−1016 + görece-YOK + EE/RQ-NS + faz-köprü-kopuk; PMID-29596853) → 1497-öldürücü-tavan.
- K5c: uniform-distrib-validasyon-YOK (DLW/regression/registry-hepsi-tavanlı) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Wharton RCT-taşır (randomizasyon + plasebo + 2-yıl-3-nokta + Hara-desen-tekrarı) ama sekonder + n-küçük + alım-köprüsü-YOK → bağımsız-sürücü kuramaz.
- En-güçlü-tavan Wilson: D1-vending-randomizasyon + enerji-çökerken-%E-oynamaz (+ EE/RQ-hepsi-NS) → tercih-neden-kanıtı kurulamaz.
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1495) + yeni-faz-dirençli-pro-tavanlı (1496) + faz-köprü-null-tavanlı (1497) → **VA-195 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1498). Revival: ön-kayıtlı-faz-çözen.

## 6. K13 SONCU

| Ö1 (faz-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | Wharton-CoEQ Fig-düzeyinde-geldi |
| Ö2 (Hara-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Hara-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Wilson-köprü-null (öldürücü) |
| Ö5 (dağılım/SES-tavanı) | ✅ **TUTTU** | DLW-tavanı + registry-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — faz-pro Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Faz-tavanı sinyali-öldürmedi, AJAR-güçlendirdi; T373-kesiti-korundu |

## 7. YENİ İDDİALAR (1495+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1495 | Eklemli-sıfır + faz-aday + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1496 | Wharton-pro: CoEQ-seçici-sürekli + kilo-kuplaj | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1497 | Wilson-null + köprü-kopuk (öldürücü) | D1/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1498 | T380 ara-hüküm: VA-195 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-195'e betik YOK (dağılım-kolu; stale borcu yok); omurga + T373 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-380-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va195-cozum3-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1495+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va195 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** faz-tavanı; dağılım-tavanı; TZP-karışması.
