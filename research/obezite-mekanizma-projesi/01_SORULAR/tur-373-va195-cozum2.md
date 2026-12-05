# TUR 373: VA-195 — MAKRO AJAR-ÇÖZÜM-2 TURU (DOM-PRO + BLUNDELL-NULL İKİLİĞİ)

`#VA-195` `#makro` `#AJAR-cozum2` `#DOM` `#Blundell`

**Tarih:** 2026-11-05
**Hedef:** VA-195 AJAR-çözüm-2 (T358/1409-1412-bağlam): faz-dirençli-sinyal-avı + DOM-bağımsız-tekrar-avı + validasyonlu-dağılım-arama + Blundell-tekrarı. İkinci-AJAR-çözüm-turu (T372-kalıbı). Omurga T358 + T302-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-faz-dirençli-sinyal + validasyonlu-dağılım → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (dağılım-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Faz-tavanı:** faz-1-pozitifi faz-2-kanıtı DEĞİL. **Dağılım-tavanı:** valide-edilmemiş-dağılım AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1467+ (disk-doğrulamalı: 1464 satır, max 1466, tekil).
**Sıra-güvenliği:** max-id + VA-195-yeni-dosya-yokluğu (va195-cozum2-*) yazım-ÖNCESİ diskten doğrulandı (T340–T372 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T373-satırı eklenecek, tavan-aşılırsa T357-T358-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-makro
- **Operasyonel tanım:** DOM/Blundell-ikiliğini-çözen-yeni-bağımsız-kanıt (faz-dirençli-sinyal veya validasyonlu-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + faz/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Faz-1-pozitifi çözüm-kanıtı DEĞİL (faz-tavanı ayrı-satırda).

### Faz-tavanı
- **Operasyonel tanım:** Faz-1-wanting-sinyalinin faz-2-adipozite-kanıtı-olarak taşınamazlığı; faz-ayrımlı-analiz tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Faz-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — DOM-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-dağılım-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Blundell-tekrarı + faz-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Dağılım/ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — faz-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (onuncu); Ö4-kalibrasyonu %60 (T372'de AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-faz-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (dağılım-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (faz-dirençli-avı + DOM-tekrarı) + K5b Blundell-tekrarı + K5c dağılım-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, faz-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-195; çapraz-chunk iddia-no takibi (1409-1412 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va195-cozum2-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + faz + doz) + Z5 (dağılım-duyarlılık + validasyon) ayrı ayaklarda; faz-1-pozitifi çözüm-kanıtı sayılmayacak (faz-tavanı).
- **Yanlış varsayımlar:** (a) wanting = alım (faz-tavanı çürütür); (b) dağılım-var = validasyon (dağılım-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) null = etkisizlik-değil-tavan. Ucuz alternatif: Blundell-tekrarı + faz-ayrımı önce okunur (tek Fig).
- **Revizyon:** K5c'ye TZP-DOM/Japon-karşılaştırma-denetimi eklendi (T358-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("macronutrient preference" OR wanting) AND TITLE_ABS:(trend OR distribution) AND TITLE_ABS:(obesity))` | makro-serisi-güncellemesi |
| L2 | `TITLE_ABS((wanting AND TITLE_ABS:(weight OR intake) AND TITLE_ABS:(prospective OR cohort)))` | faz-tekrar-avı |
| L3 | 2024–2026: makro-dağılım-validasyonu-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (faz-dirençli + DOM-tekrarı) | aleyhte-çekirdek |
| K5b | Blundell-tekrarı + faz-tavanı | ayrım/tavan |
| K5c | Dağılım-validasyonu + TZP-DOM + SES | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va195-cozum2-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 12-hit ilk-25 → 0 dörtlü-eklemli (2-Fig-adayı-sayılmadı); kayıt: va195-cozum2-trend-makro.md (TASLAK) → 1467.
- L2: faz-tekrar-avı → ADay-VAR (Alves-2026-UPF-intake + striatal-cue + adiposity-gain; Fig-borcu); kayıt: va195-cozum2-faz-tekrar.md (TASLAK) → 1467-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (69-hit-snippet-sadece); kayıt: va195-cozum2-guncelleme.md (TASLAK) → 1467-bağlamı.
- K5a: Hara-2026-Fig (n=13-sema/Japon-T2D; JFPQ-CHO-−15 + yağ-−13; 3→6ay-faz-dirençli; PMC13195457) → 1468-YENİ-PRO.
- K5b: Sawada-oral-sema-Fig (enerji-−414-kcal + kilo-−3,8kg-AMA-üçlü-%E-NS; faz-köprüsü-null) → 1469-öldürücü-tavan.
- K5c: uniform-distrib-validasyon-YOK (V1-V3/C1-C3/R1-R5-hepsi-tavanlı; jRCT-visseral-BT≠%E) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Hara DOM-desenini bağımsız-eksende tekrarlar (semaglutid/Japon-T2D/JFPQ; CHO+non-sweet-yağ-seçici; 3→6ay-iki-zaman) ama retrospektif + n-küçük + kontrolsüz → bağımsız-sürücü kuramaz.
- En-güçlü-tavan Sawada: toplam-alım-çökerken-%E-oynamaz (faz-köprüsü-kopar) + dağılım-validasyon-YOK → tercih-neden-kanıtı kurulamaz.
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1467) + yeni-faz-dirençli-pro-tavanlı (1468) + faz-köprü-null-tavanlı (1469) → **VA-195 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1470). Revival: ön-kayıtlı-faz-çözen.

## 6. K13 SONCU

| Ö1 (faz-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | Hara-JFPQ Fig-düzeyinde-geldi |
| Ö2 (DOM-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-DOM-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Sawada-köprü-null (öldürücü) |
| Ö5 (dağılım/SES-tavanı) | ✅ **TUTTU** | Validasyon-YOK + registry-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — faz-pro Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Faz-tavanı sinyali-öldürmedi, AJAR-güçlendirdi |

## 7. YENİ İDDİALAR (1467+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1467 | Eklemli-sıfır + faz-aday + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1468 | Hara-pro: JFPQ-seçici-tercih (faz-dirençli) | D3z/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1469 | Sawada-null + dağılım-tavanı (öldürücü) | D1/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1470 | T373 ara-hüküm: VA-195 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-195'e betik YOK (dağılım-kolu; stale borcu yok); omurga + T358 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-373-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va195-cozum2-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1467+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va195 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** faz-tavanı; dağılım-tavanı; TZP-karışması.
