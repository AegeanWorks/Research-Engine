# TUR 388: VA-196 — SONLANDIRMA AJAR-ÇÖZÜM-4 TURU (HOLLİS-PRO + WİLDİNG-NULL İKİLİĞİ; T374-KESİTİ)

`#VA-196` `#sonlandirma` `#AJAR-cozum4` `#Hollis` `#Wilding`

**Tarih:** 2026-11-05
**Hedef:** VA-196 AJAR-çözüm-4 (T374/1471-1474-bağlam): R1-dirençli-sinyal-avı + Hollis-bağımsız-tekrar-avı + validasyonlu-ek-dağılım-arama + Wilding-tekrarı. Dördüncü-AJAR-çözüm-turu (T387-kalıbı). Omurga T374 + T298-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-R1-dirençli-sinyal + validasyonlu-ek-dağılım → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (TTWP-korunur; supplement-ölür); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Kesit-ayrımı-kuralı-4:** T374/T359/T360-kesitleri yeniden-sayılmaz. **R1-tavanı:** R1-ayarsız-withdrawal nedensel-kanıt DEĞİL. **Ölçüm-tavanı:** valide-edilmemiş-ek-dağılım AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1527+ (disk-doğrulamalı: 1524 satır, max 1526, tekil).
**Sıra-güvenliği:** max-id + VA-196-yeni-dosya-yokluğu (va196-cozum4-*) yazım-ÖNCESİ diskten doğrulandı (T340–T387 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T388-satırı eklenecek, tavan-aşılırsa T379-T380-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-sonlandırma-4
- **Operasyonel tanım:** Hollis/Wilding-ikiliğini-çözen-yeni-bağımsız-kanıt (R1-dirençli-sinyal veya validasyonlu-null-tekrarı; T374/T359/T360-kesitleri-dışı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + R1/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** T374/T359/T360-kesit-tekrarı çözüm-kanıtı DEĞİL (kesit-ayrımı-4 ayrı-satırda).

### Kesit-ayrımı-kuralı-4
- **Operasyonel tanım:** T374-SURMOUNT-4-kesiti + T359-SURMOUNT-4-kesiti + T360-ikiz-kesitinin bu-turda-yeniden-sayılmaması (bağımsız-kesitle-sınırlılık); ihlali çift-sayım-hükmündedir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — R1-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Hollis-bağımsız-tekrar BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-ek-dağılım-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Wilding-tekrarı + ölçülmüyor-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — TTWP-eşik + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-tavanı
### En çok yanlış çıkmasını beklediğim: Ö1 — R1-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-sekizinci); Ö4-kalibrasyonu %60 (T387'de AJAR-sürdü).
### FALSİFİKATÖR (çift-yönlü): Yeni-R1-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (TTWP-korunur; supplement-ölür); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (R1-dirençli-avı + Hollis-tekrarı) + K5b Wilding-tekrarı + K5c ölçülmüyor-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım + kesit-ayrımı-kuralı-4 (AJAR-çözüm-kanıtı, R1-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-196; çapraz-chunk iddia-no takibi (1471-1474 + omurga; T374/T359/T360-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va196-cozum4-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + timing + eşik) + Z5 (R1-duyarlılık + ölçülmüyor-duyarlılık) ayrı ayaklarda; withdrawal-regain doğal-plato sayılmayacak.
- **Yanlış varsayımlar:** (a) ek-yok=nötr (ölçülmüyor-tavanı çürütür); (b) withdrawal=doğal (withdrawal-tavanı); (c) T374/T359/T360-tekrar=bağımsız (kesit-tavanı); (d) R1-ayarsız=neden (R1-tavanı). Ucuz alternatif: R1-duyarlılık + ek-taraması önce okunur (tek Fig).
- **Revizyon:** K5c'ye T374-üçlü-kesit-ayrımı-denetimi eklendi (T360-ikizi-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("STEP 4" OR "STEP-1" OR NWCR) AND TITLE_ABS:(regain OR plateau) AND TITLE_ABS:(obesity))` | STEP/NWCR-serisi (üç-kesit-dışı) |
| L2 | `TITLE_ABS(((withdrawal OR "treatment withdrawal") AND TITLE_ABS:(regain OR weight) AND TITLE_ABS:(semaglutide OR "Look AHEAD")))` | withdrawal-kontrast (bağımsız-kesit) |
| L3 | 2024–2026: STEP-ek-dağılım-güncellemesi (STEP-ekleri) | yeni-pencere |
| K5a | En-güçlü-pro (R1-dirençli + Hollis-tekrarı) | aleyhte-çekirdek |
| K5b | Wilding-tekrarı + R1-ölçülmemiş-tavanı | ayrım/tavan |
| K5c | TTWP-eşik + ülke/SES + registry | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va196-cozum4-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga + T374 yeniden okunmaz; T374/T359/T360-kesitleri-TEKRAR-YOK). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 73-hit ilk-25 → 0 dörtlü-eklemli (Fig-açılmadı; 1-Fig-adayı-sayılmadı); kayıt: va196-cozum4-trend-step.md (TASLAK) → 1527.
- L2: withdrawal-tekrar-avı → repeat-YOK (uniform-ARAMA; Omurga-identity + Drapeau/Quebec/T357-aday-ayrı; SOS-10y-R1-arayüz-sayılmadı); kayıt: va196-cozum4-withdrawal.md (TASLAK) → 1527-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (159-hit-snippet-sadece); kayıt: va196-cozum4-guncelleme.md (TASLAK) → 1527-bağlamı.
- K5a: pro-YOK (en-güçlü-aday Hollis-Hansen-DOI-10.1002/osp4.70194 T381/1500-ile-aynı-Fig; ikiz-dışı-bağımsız-Fig-bulunamadı) → 1528-TASLAK (çift-sayım-yasağı).
- K5b: null-TEKRAR-YOK (en-güçlü-aday Wilding-STEP-1-ext-PMID-35441470 T381/1501-ile-aynı-Fig; ikiz-dışı-bağımsız-null-bulunamadı) → 1528-bağlamı (iddia-yok).
- K5c: uniform-TTWP-eşiği-YOK (Horn-working + T2-uzlaşı-YOK + TwinLife/MTFS; NCT03574597/SELECT + NCT03552757/STEP-2) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro BULUNAMADI: ikiz-dışı-bağımsız-Hollis-tekrar-YOK (tek-aday-aynı-kağıt-T381-kayıtlı).
- En-güçlü-null BULUNAMADI (yeni): ikiz-dışı-bağımsız-null-YOK (tek-aday-Wilding-aynı-Fig-T381-kayıtlı).
- Falsifikatör: ATEŞLENMEDİ (ara-kol; Fig-pro-YOK). Eklemli-sıfır (1527) + pro-YOK-tavanlı (1528) + uniform-tavan (1527-bağlamı) → **VA-196 AJAR (SÜRER; GÜÇLENMEDİ-ZAYIFLAMADI)** (1529). Revival: ön-kayıtlı-quasi-çözen.

## 6. K13 SONCU

| Ö1 (R1-dirençli-yok) | ✅ **TUTTU (Fig-düzeyinde-yok)** | Pro-aday-sayılmadı (TASLAK/tekrar) |
| Ö2 (Hollis-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Hollis-tekrar-YOK |
| Ö3 (dağılım-sinyalsiz) | ✅ **TUTTU** | Ölçülmüyor-sürer |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Wilding-tavan-zaten-kayıtlı (öldürücü-olarak-korunur) |
| Ö5 (eşik/SES-tavanı) | ✅ **TUTTU** | Eşik-YOK + SES-taşınamaz |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku boşa çıktı — Fig-pro-çıkmadı |
| Kendi hatam | Brief-kapsamı | K5-brief T381-dahil-etmedi; ana-yargı-düzeltti (çift-sayım-yok) |

## 7. YENİ İDDİALAR (1527+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1527 | Eklemli-sıfır + withdrawal-YOK + ek-YOK (bağımsız-kesit) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1528 | K5-pro-YOK + K5-null-TEKRAR-YOK (en-güçlü-adaylar-T381-kayıtlı) | D9/E4 | korele (yokluk-ağırlıklı) | kanıtlı (tavanlı) |
| 1529 | T388 ara-hüküm: VA-196 AJAR (sürer; güçlenmedi-zayıflamadı) | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-196'ya betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + T374 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-388-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va196-cozum4-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1527+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va196 + T374-kayıtları (yeniden-okuma-yok; T374/T359/T360-kesitleri-TEKRAR-YOK).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** R1-konfounder; ek-dağılım-YOK; kesit-çift-sayımı (T374/T359/T360-ayrımı-şart); eşik-genelleme.
