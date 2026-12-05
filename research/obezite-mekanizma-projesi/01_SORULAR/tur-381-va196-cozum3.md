# TUR 381: VA-196 — SONLANDIRMA AJAR-ÇÖZÜM-3 TURU (STEP-4-PRO + R1-TAVAN İKİLİĞİ; T374-KESİTİ)

`#VA-196` `#sonlandirma` `#AJAR-cozum3` `#STEP-4` `#R1`

**Tarih:** 2026-11-05
**Hedef:** VA-196 AJAR-çözüm-3 (T374/1471-1474-bağlam): R1-dirençli-sinyal-avı + STEP-4-bağımsız-tekrar-avı + validasyonlu-ek-dağılım-arama + R1-tekrarı + TTWP-eşik + ülke/SES-tavanı. Üçüncü-AJAR-çözüm-turu (T380-kalıbı). Omurga T374 + T298-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-R1-dirençli-sinyal + validasyonlu-ek-dağılım → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (TTWP-korunur; supplement-ölür); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Kesit-ayrımı-kuralı:** T359-SURMOUNT-4-kesiti + T360-ikiz-kesiti yeniden-sayılmaz. **R1-tavanı:** R1-ayarsız-withdrawal nedensel-kanıt DEĞİL. **Ölçüm-tavanı:** valide-edilmemiş-ek-dağılım AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1499+ (disk-doğrulamalı: 1500 satır, max 1502, tekil).
**Sıra-güvenliği:** max-id + VA-196-yeni-dosya-yokluğu (va196-cozum3-*) yazım-ÖNCESİ diskten doğrulandı (T340–T380 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T381-satırı eklenecek, tavan-aşılırsa T367-T368-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-sonlandırma-3
- **Operasyonel tanım:** STEP-4/R1-ikiliğini-çözen-yeni-bağımsız-kanıt (R1-dirençli-sinyal veya validasyonlu-ek-dağılım-null-tekrarı; T359/T360-kesitleri-dışı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + R1/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** T359/T360-kesit-tekrarı çözüm-kanıtı DEĞİL (kesit-ayrımı ayrı-satırda).

### Kesit-ayrımı-kuralı-3
- **Operasyonel tanım:** T359-SURMOUNT-4-kesiti + T360-ikiz-kesitinin bu-turda-yeniden-sayılmaması (bağımsız-kesitle-sınırlılık); ihlali çift-sayım-hükmündedir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — R1-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — STEP-4-bağımsız-tekrar BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-ek-dağılım-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: R1-tekrarı + ölçülmüyor-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — TTWP-eşik + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — R1-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-beşinci); Ö4-kalibrasyonu %60 (T380'de AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-R1-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (TTWP-korunur; supplement-ölür); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (R1-dirençli-avı + STEP-4-tekrarı) + K5b R1-tekrarı + K5c ölçülmüyor-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım + kesit-ayrımı-kuralı (AJAR-çözüm-kanıtı, R1-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-196; çapraz-chunk iddia-no takibi (1471-1474 + omurga; T359/T360-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va196-cozum3-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + timing + eşik) + Z5 (R1-duyarlılık + ölçülmüyor-duyarlılık) ayrı ayaklarda; withdrawal-regain doğal-plato sayılmayacak.
- **Yanlış varsayımlar:** (a) ek-yok=nötr (ölçülmüyor-tavanı çürütür); (b) withdrawal=doğal (withdrawal-tavanı); (c) T359/T360-tekrar=bağımsız (kesit-tavanı); (d) R1-ayarsız=neden (R1-tavanı). Ucuz alternatif: R1-duyarlılık + ek-taraması önce okunur (tek Fig).
- **Revizyon:** K5c'ye T374-kesit-ayrımı-denetimi eklendi (T360-ikizi-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("STEP 4" OR "STEP-1" OR NWCR) AND TITLE_ABS:(regain OR plateau) AND TITLE_ABS:(obesity))` | STEP/NWCR-serisi (T359/T360-dışı) |
| L2 | `TITLE_ABS(((withdrawal OR "treatment withdrawal") AND TITLE_ABS:(regain OR weight) AND TITLE_ABS:(semaglutide OR "Look AHEAD")))` | withdrawal-kontrast (bağımsız-kesit) |
| L3 | 2024–2026: STEP-ek-dağılım-güncellemesi (STEP-ekleri) | yeni-pencere |
| K5a | En-güçlü-pro (R1-dirençli + STEP-4-tekrarı) | aleyhte-çekirdek |
| K5b | R1-uneliminated + ölçülmüyor-devam | ayrım/tavan |
| K5c | TTWP-eşik + ülke/SES + registry | konfounder/tarih |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va196-cozum3-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga + T374 yeniden okunmaz; T359/T360-kesitleri-TEKRAR-YOK). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 7-hit ilk-25/7 → 0 dörtlü-eklemli; kayıt: va196-cozum3-trend-step.md (TASLAK) → 1499.
- L2: withdrawal-kontrast → withdrawal-YOK (Europe-PMC-503; kontrol-sorgu-200); kayıt: va196-cozum3-withdrawal.md (TASLAK) → 1499-bağlamı.
- L3: supplement-dağılım-YOK (Fig-doğrulanamadı); kayıt: va196-cozum3-supplement-dagilim.md (TASLAK) → 1499-bağlamı.
- K5a: Hollis-Hansen-2026-Fig (n=39-pilot; kontrol-+%10,75 + Noom/MTM-+%3,60; fark-−7,16-pp-p<0,01; DOI-10.1002/osp4.70194) → 1500-YENİ-PRO.
- K5b: Wilding-2022-STEP-1-ext-Fig (N=1961→327; 0→68-−%17,3 → 68→120-+%11,6 → net-−%5,6; ≥%5-koruma-%48,2; PMID-35441470) → 1501-öldürücü-tavan.
- K5c: uniform-TTWP-eşiği-YOK (Horn-working + T2-uzlaşı-YOK) + SES-taşınamaz → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Hollis-Hansen gerçek sinyal taşır (cessation-anında randomizasyon + dış-kesit-en-hızlı-regain + 2-farklı-MTM-bağımsız-tekrar) ama n-küçük + sekonder + R1-elenemedi → bağımsız-termination kuramaz.
- En-güçlü-tavan Wilding: birlikte-kesinti + en-derin-R1-uneliminated + supplement-%E-total-YOK + Fig1B-heterojenite → termination-tamamlanamaz.
- Falsifikatör: ATEŞLENMEDİ (ara-kol). Eklemli-sıfır (1499) + yeni-pro-tavanlı (1500) + uneliminated-tavan (1501) → **VA-196 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1502). Revival: eklemli-seri + R1-çözen + ek-dağılım.

## 6. K13 SONCU

| Ö1 (R1-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | Hollis-RCT Fig-düzeyinde-geldi |
| Ö2 (dışı-tekrar-yok) | ❌ **YANLIŞ (sinyal-var)** | SURMOUNT-dışı-STEP-1-ext Fig-düzeyinde-geldi (Wilding) |
| Ö3 (ek-dağılım-sinyalsiz) | ✅ **TUTTU** | Ölçülmüyor-sürer |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | R1-uneliminated + ölçülmüyor (öldürücü) |
| Ö5 (eşik/SES-tavanı) | ✅ **TUTTU** | Eşik-YOK + SES-taşınamaz |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — iki-yönlü-sinyal Fig-düzeyinde-geldi |
| Kendi hatam | Ö1/Ö2-yönü | Kesit-ayrımı T359-dışını-korudu-ama-T360-kesitiyle-kesişti (VA-197-1418-notu-güncellendi) |

## 7. YENİ İDDİALAR (1499+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1499 | Eklemli-sıfır + withdrawal-YOK + ek-YOK (bağımsız-kesit) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1500 | Hollis-Hansen-pro: kesinti→regain (R1-açık) | D2/E2 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1501 | Wilding-null + uneliminated + %E-YOK (öldürücü) | D2/E1 | korele (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1502 | T381 ara-hüküm: VA-196 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-196'ya betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + T374 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-381-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va196-cozum3-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1499+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va196 + T374-kayıtları (yeniden-okuma-yok; T359/T360-kesitleri-TEKRAR-YOK).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** R1-konfounder; ek-dağılım-YOK; kesit-çift-sayımı (T359/T360-ayrımı-şart); eşik-genelleme.
