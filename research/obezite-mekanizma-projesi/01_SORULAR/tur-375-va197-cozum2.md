# TUR 375: VA-197 — SONLANDIRMA-İKİZ AJAR-ÇÖZÜM-2 TURU (STEP-4 + STEP-1-EXT İKİLİĞİ; T360-KESİTİ)

`#VA-197` `#sonlandirma-ikiz` `#AJAR-cozum2` `#STEP-4` `#STEP-1-ext`

**Tarih:** 2026-11-05
**Hedef:** VA-197 AJAR-çözüm-2 (T360/1417-1420-bağlam): STEP-4-dışı-tekrar-avı (STEP-1-ext/NWCR/LookAHEAD/Arroyo/Dulloo-kesiti) + R1-dirençli-sinyal-avı + validasyonlu-ek-dağılım-arama + attenüasyon-null. İkinci-AJAR-çözüm-turu (T374-kalıbı). Omurga T360 + T298-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-STEP-4-dışı-dirençli-sinyal + validasyonlu-ek-dağılım → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (TTWP-korunur; supplement-ölür); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Kesit-ayrımı-ikiz-kuralı:** T360-STEP-4-kesiti + T359-SURMOUNT-4-kesiti bu-turda-yeniden-sayılmaz. **R1-tavanı:** R1-ayarsız-withdrawal nedensel-kanıt DEĞİL. **Ölçüm-tavanı:** valide-edilmemiş-ek-dağılım AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1475+ (disk-doğrulamalı: 1472 satır, max 1474, tekil).
**Sıra-güvenliği:** max-id + VA-197-yeni-dosya-yokluğu (va197-cozum2-*) yazım-ÖNCESİ diskten doğrulandı (T340–T374 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T375-satırı eklenecek, tavan-aşılırsa T361-T362-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-ikiz
- **Operasyonel tanım:** STEP-4-ikiz-hükmünü-çözen-yeni-bağımsız-kanıt (STEP-4-dışı-dirençli-sinyal veya validasyonlu-ek-dağılım-null-tekrarı; T360+T359-kesitleri-dışı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + R1/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** T360/T359-kesitleri-tekrarı çözüm-kanıtı DEĞİL (kesit-ayrımı-ikiz ayrı-satırda).

### Kesit-ayrımı-ikiz-kuralı
- **Operasyonel tanım:** T360-STEP-4-kesiti + T359-SURMOUNT-4-kesitinin bu-turda-yeniden-sayılmaması (STEP-1-ext/NWCR/LookAHEAD/Arroyo/Dulloo-kesitiyle-sınırlılık); ihlali çift-sayım-hükmündedir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — STEP-4-dışı-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — STEP-1-ext/NWCR-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-dağılım-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: attenüasyon-null + ölçülmüyor-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — TTWP-eşik + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — ikiz-kesit-dışı-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-birinci); Ö4-kalibrasyonu %60 (T374'te AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-ikiz-dışı-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (TTWP-korunur; supplement-ölür); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (ikiz-dışı-dirençli-avı + STEP-1-ext-tekrarı) + K5b attenüasyon-null + K5c ölçülmüyor-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım + kesit-ayrımı-ikiz-kuralı (AJAR-çözüm-kanıtı, R1-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-197; çapraz-chunk iddia-no takibi (1417-1420 + omurga; T360/T359-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va197-cozum2-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + timing + eşik) + Z5 (R1-duyarlılık + ölçülmüyor) ayrı ayaklarda; withdrawal-regain doğal-plato sayılmayacak.
- **Yanlış varsayımlar:** (a) ek-yok=nötr (ölçülmüyor-tavanı çürütür); (b) withdrawal=doğal (withdrawal-tavanı); (c) T360/T359-tekrarı=bağımsız (kesit-tavanı); (d) R1-ayarsız=neden (R1-tavanı). Ucuz alternatif: attenüasyon + ek-taraması önce okunur (tek Fig).
- **Revizyon:** K5c'ye ikiz-kesit-ayrımı-denetimi eklendi (T360-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("STEP-1" OR NWCR OR "Look AHEAD") AND TITLE_ABS:(regain OR plateau) AND TITLE_ABS:(obesity))` | ikiz-serisi (T360/T359-kesitleri-dışı) |
| L2 | `TITLE_ABS(((withdrawal OR "treatment withdrawal") AND TITLE_ABS:(regain OR weight) AND TITLE_ABS:(STEP OR "Look AHEAD")))` | withdrawal-kontrast (ikiz-dışı) |
| L3 | 2024–2026: STEP-ek/NWCR-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (ikiz-dışı-dirençli + STEP-1-ext-tekrarı) | aleyhte-çekirdek |
| K5b | Attenüasyon-null + ölçülmüyor-tavanı | ayrım/tavan |
| K5c | TTWP-eşik + ülke/SES + registry | konfounder/tarih |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va197-cozum2-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga + T360 yeniden okunmaz; T360/T359-kesitleri-TEKRAR-YOK). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: ikiz-trend ilk-25 → 0 dörtlü-eklemli (Europe-PMC-503; TASLAK); kayıt: va197-cozum2-trend-ikiz.md (TASLAK) → 1475.
- L2: withdrawal-kontrast → withdrawal-YOK (T360/T359-hariç; Europe-PMC-503); kayıt: va197-cozum2-withdrawal.md (TASLAK) → 1475-bağlamı.
- L3: supplement-dağılım-YOK (Fig-doğrulanamadı); kayıt: va197-cozum2-supplement-dagilim.md (TASLAK) → 1475-bağlamı.
- K5a: Prater-2026-LookAHEAD-sekonder-Fig (Y1-denk-kayıp → Y1→Y4-üç-bağımsız-ayrışma; PMID-41599940) → 1476-YENİ-PRO.
- K5b: LookAHEAD-8y-RKÇ-attenüasyon-Fig (n=5145; Y1-−%8,5 → Y8-net-−%4,7 + %50,3-≥%5-koruma; PMID-24307184) → 1477-öldürücü-tavan.
- K5c: uniform-TTWP-eşiği-YOK (Horn-working + uzlaşı-yokluğu; TwinLife/MTFS; T360/T359-hariç) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Prater ikiz-dışı-sinyal taşır (Y1-denk-başlangıç + 3-bağımsız-ayrışma + yağ-%E-rebound) ama sekonder + kohort-tek + mekanizma-yok → bağımsız-sürücü kuramaz.
- En-güçlü-tavan LookAHEAD-8y: en-büyük/en-uzun-randomize-kontrast + plato + OR-merdiveni + %E/DLW/FPQ-YOK → ikiz-terminasyon kurulamaz.
- Falsifikatör: ATEŞLENMEDİ (ara-kol). Eklemli-sıfır (1475) + yeni-ikiz-dışı-pro-tavanlı (1476) + attenüasyon-tavanı (1477) → **VA-197 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1478). Revival: eklemli-seri + R1-çözen + ek-dağılım. T360/T359-birleştirilemez (kesit-ayrımı).

## 6. K13 SONCU

| Ö1 (ikiz-dışı-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | Prater-3-ayrışma Fig-düzeyinde-geldi |
| Ö2 (STEP-1-ext-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-STEP-1-ext-tekrar-YOK |
| Ö3 (validasyonlu-dağılım-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | LookAHEAD-8y-attenüasyon (öldürücü) |
| Ö5 (eşik/SES-tavanı) | ✅ **TUTTU** | Eşik-YOK + SES-taşınamaz |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — sinyal Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Kesit-ayrımı sinyali-öldürmedi, AJAR-güçlendirdi; T360/T359-kesitleri-korundu |

## 7. YENİ İDDİALAR (1475+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1475 | Eklemli-sıfır + withdrawal-YOK + ek-YOK (ikiz-kesiti) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1476 | Prater-pro: Y1→Y4-üç-ayrışma + yağ-rebound | D2/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1477 | LookAHEAD-8y-null + attenüasyon + %E-YOK (öldürücü) | D1/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1478 | T375 ara-hüküm: VA-197 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-197'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + T360 yeniden-okunmadı; T360/T359-kesitleri-TEKRAR-YOK-denetlendi. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-375-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va197-cozum2-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1475+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va197 + T360-kayıtları (yeniden-okuma-yok; T360/T359-kesitleri-TEKRAR-YOK).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** ikiz-kesit-çift-sayımı (kesit-ayrımı-şart); R1-konfounder; ek-dağılım-YOK; eşik-genelleme.
