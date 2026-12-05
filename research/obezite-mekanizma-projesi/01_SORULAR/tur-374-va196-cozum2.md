# TUR 374: VA-196 — SONLANDIRMA AJAR-ÇÖZÜM-2 TURU (SURMOUNT-4-PRO + R1-TAVAN İKİLİĞİ; T359-KESİTİ)

`#VA-196` `#sonlandirma` `#AJAR-cozum2` `#SURMOUNT-4` `#R1`

**Tarih:** 2026-11-05
**Hedef:** VA-196 AJAR-çözüm-2 (T359/1413-1416-bağlam): R1-dirençli-sinyal-avı + SURMOUNT-4-bağımsız-tekrar-avı (T359-kesiti-dışı-kesit; STEP-4/STEP-1-ext/NWCR) + validasyonlu-ek-dağılım-arama + R1-tekrarı. İkinci-AJAR-çözüm-turu (T373-kalıbı). Omurga T359 + T298-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-R1-dirençli-sinyal + validasyonlu-ek-dağılım → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (TTWP-korunur; supplement-ölür); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Kesit-ayrımı-kuralı:** T359-SURMOUNT-4-kesiti yeniden-sayılmaz (STEP-4/STEP-1-ext/NWCR-kesitiyle-sınırlı). **R1-tavanı:** R1-ayarsız-withdrawal nedensel-kanıt DEĞİL. **Ölçüm-tavanı:** valide-edilmemiş-ek-dağılım AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1471+ (disk-doğrulamalı: 1468 satır, max 1470, tekil).
**Sıra-güvenliği:** max-id + VA-196-yeni-dosya-yokluğu (va196-cozum2-*) yazım-ÖNCESİ diskten doğrulandı (T340–T373 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T374-satırı eklenecek, tavan-aşılırsa T359-T360-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-sonlandırma
- **Operasyonel tanım:** SURMOUNT-4/R1-ikiliğini-çözen-yeni-bağımsız-kanıt (R1-dirençli-sinyal veya validasyonlu-ek-dağılım-null-tekrarı; T359-kesiti-dışı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + R1/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** T359-kesiti-tekrarı çözüm-kanıtı DEĞİL (kesit-ayrımı ayrı-satırda).

### Kesit-ayrımı-kuralı-196
- **Operasyonel tanım:** T359-SURMOUNT-4-kesitinin bu-turda-yeniden-sayılmaması (STEP-4/STEP-1-ext/NWCR-kesitiyle-sınırlılık); ihlali çift-sayım-hükmündedir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — R1-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — SURMOUNT-4-dışı-bağımsız-tekrar BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-ek-dağılım-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: R1-tekrarı + ölçülmüyor-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — TTWP-eşik + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — R1-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-birinci); Ö4-kalibrasyonu %60 (T373'te AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-R1-dirençli + validasyonlu-ek-dağılım → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (TTWP-korunur; supplement-ölür); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (R1-dirençli-avı + SURMOUNT-4-dışı-tekrar) + K5b R1-tekrarı + K5c ölçülmüyor-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım + kesit-ayrımı-kuralı (AJAR-çözüm-kanıtı, R1-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-196; çapraz-chunk iddia-no takibi (1413-1416 + omurga; T359-kesiti-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va196-cozum2-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + timing + eşik) + Z5 (R1-duyarlılık + ölçülmüyor) ayrı ayaklarda; withdrawal-regain doğal-plato sayılmayacak.
- **Yanlış varsayımlar:** (a) ek-yok=nötr (ölçülmüyor-tavanı çürütür); (b) withdrawal=doğal (withdrawal-tavanı); (c) T359-tekrar=bağımsız (kesit-tavanı); (d) R1-ayarsız=neden (R1-tavanı). Ucuz alternatif: R1-duyarlılık + ek-taraması önce okunur (tek Fig).
- **Revizyon:** K5c'ye T359-kesit-ayrımı-denetimi eklendi (T360-ikizi-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("STEP 4" OR "STEP-1" OR NWCR) AND TITLE_ABS:(regain OR plateau) AND TITLE_ABS:(obesity))` | STEP/NWCR-serisi (T359-dışı-kesit) |
| L2 | `TITLE_ABS(((withdrawal OR "treatment withdrawal") AND TITLE_ABS:(regain OR weight) AND TITLE_ABS:(semaglutide OR "Look AHEAD")))` | withdrawal-kontrast (SURMOUNT-4-dışı) |
| L3 | 2024–2026: STEP-ek-dağılım-güncellemesi (STEP-ekleri) | yeni-pencere |
| K5a | En-güçlü-pro (R1-dirençli + SURMOUNT-4-dışı-tekrar) | aleyhte-çekirdek |
| K5b | R1-uneliminated + ölçülmüyor-devam (STEP-ekleri) | ayrım/tavan |
| K5c | TTWP-eşik + ülke/SES + registry | konfounder/tarih |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va196-cozum2-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga + T359 yeniden okunmaz; T359-kesiti-TEKRAR-YOK). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: Europe-PMC-503 (hitCount-doğrulanamadı; first-25-açılamadı); kayıt: va196-cozum2-trend-step.md (TASLAK) → 1471.
- L2: 544/6090-benzeri-arama → withdrawal-YOK (Europe-PMC-503; Fig-düzeyi-0); kayıt: va196-cozum2-withdrawal.md (TASLAK) → 1471-bağlamı.
- L3: supplement-%E-dağılım-YOK (2024-26-doğrulanamadı); kayıt: va196-cozum2-supplement-dagilim.md (TASLAK) → 1471-bağlamı.
- K5a: STEP-4-Rubino-2021-Fig (n=803; ETD-−14,8-pp; +%6,9-vs-−%7,9; R1-uneliminated; alım/EE-ölçülmedi) → 1472-YENİ-PRO (VA-196-içi-ilk; VA-197-1418-ile-aynı-Fig-farklı-VA-kullanımı).
- K5b: STEP-4-R1-uneliminated + supplement-%E-total-YOK (enrichment + etkileşim-satırı-YOK; e-liste-%E-iz-YOK) → 1473-öldürücü-tavan (VA-196-içi-ilk).
- K5c: TTWP-eşik-YOK (Horn-working-eşik≠TTWP; STEP-1/NWCR-tanım-karışık; NCT03548935) + SES-taşınamaz → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro STEP-4 gerçek sinyal taşır (randomize-withdrawal + büyük-etki + monoton-regain) ama R1-elenemedi + enrichment + mekanizma-ölçülmedi → bağımsız-termination kuramaz.
- En-güçlü-tavan STEP-4-R1: withdrawal=doğal-plato okuması çöker ama R1-sönümü gösterilemez → termination-tamamlanamaz.
- Falsifikatör: ATEŞLENMEDİ (ara-kol). Eklemli-sıfır (1471) + yeni-pro-tavanlı (1472; kohort-var) + uneliminated-tavan (1473) → **VA-196 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1474). Revival: eklemli-seri + R1-çözen + ek-dağılım. T359-ikiziyle-birleştirilemez (kesit-ayrımı; VA-197-1418-aynı-Fig-farklı-VA).

## 6. K13 SONCU

| Ö1 (R1-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | STEP-4-ETD-−14,8 Fig-düzeyinde-geldi (VA-196-içi-ilk) |
| Ö2 (dışı-tekrar-yok) | ❌ **YANLIŞ (sinyal-var)** | SURMOUNT-4-dışı-STEP-4 Fig-düzeyinde-geldi |
| Ö3 (ek-dağılım-sinyalsiz) | ✅ **TUTTU** | Ölçülmüyor-sürer |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | R1-uneliminated + ölçülmüyor (öldürücü) |
| Ö5 (eşik/SES-tavanı) | ✅ **TUTTU** | Eşik-YOK + SES-taşınamaz |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — sinyal Fig-düzeyinde-geldi |
| Kendi hatam | Ö1/Ö2-yönü | Kesit-ayrımı T359-dışını-korudu-ama-T360-kesitiyle-çakıştı (VA-197-1418-notu-düşüldü) |

## 7. YENİ İDDİALAR (1471+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1471 | Eklemli-sıfır + withdrawal-YOK + ek-YOK (STEP-kesiti) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1472 | STEP-4-pro: kesinti→regain (R1-açık) | D2/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1473 | R1-uneliminated + %E-YOK (öldürücü) | D1/E1 | korele (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1474 | T374 ara-hüküm: VA-196 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-196'ya betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga-va196 + T359 yeniden-okunmadı; T360-kesiti-ayrı-VA-notu-düşüldü. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-374-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va196-cozum2-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1471+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va196 + T359-kayıtları (yeniden-okuma-yok; T359-kesiti-TEKRAR-YOK).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** R1-konfounder; ek-dağılım-YOK; kesit-çift-sayımı (T359-ayrımı-şart); eşik-genelleme.
