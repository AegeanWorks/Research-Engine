# TUR 382: VA-197 — SONLANDIRMA-İKİZ AJAR-ÇÖZÜM-3 TURU (PRATER-PRO + LOOKAHEAD-NULL İKİLİĞİ; T375-KESİTİ)

`#VA-197` `#sonlandirma-ikiz` `#AJAR-cozum3` `#Prater` `#LookAHEAD`

**Tarih:** 2026-11-05
**Hedef:** VA-197 AJAR-çözüm-3 (T375/1475-1478-bağlam): ikiz-dirençli-sinyal-avı + Prater-bağımsız-tekrar-avı + validasyonlu-ek-dağılım-arama + LookAHEAD-tekrarı. Üçüncü-AJAR-çözüm-turu (T381-kalıbı). Omurga T375 + T360-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-ikiz-dirençli-sinyal + validasyonlu-ek-dağılım → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (TTWP-korunur; supplement-ölür); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Kesit-ayrımı-ikiz-3-kuralı:** T375/T360/T359-kesitleri yeniden-sayılmaz. **R1-tavanı:** R1-ayarsız-withdrawal nedensel-kanıt DEĞİL. **Ölçüm-tavanı:** valide-edilmemiş-ek-dağılım AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1503+ (disk-doğrulamalı: 1500 satır, max 1502, tekil).
**Sıra-güvenliği:** max-id + VA-197-yeni-dosya-yokluğu (va197-cozum3-*) yazım-ÖNCESİ diskten doğrulandı (T340–T381 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T382-satırı eklenecek, tavan-aşılırsa T364-T366-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-ikiz-3
- **Operasyonel tanım:** Prater/LookAHEAD-ikiliğini-çözen-yeni-bağımsız-kanıt (ikiz-dirençli-sinyal veya validasyonlu-null-tekrarı; T375/T360/T359-kesitleri-dışı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + R1/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** T375/T360/T359-kesit-tekrarı çözüm-kanıtı DEĞİL (kesit-ayrımı-ikiz-3 ayrı-satırda).

### Kesit-ayrımı-ikiz-3-kuralı
- **Operasyonel tanım:** T375/T360/T359-kesitlerinin bu-turda-yeniden-sayılmaması (bağımsız-kesitle-sınırlılık); ihlali çift-sayım-hükmündedir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — İkiz-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Prater-bağımsız-tekrar BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-ek-dağılım-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: LookAHEAD-tekrarı + attenüasyon-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — TTWP-eşik + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — ikiz-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-beşinci); Ö4-kalibrasyonu %60 (T381'de AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-ikiz-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (TTWP-korunur; supplement-ölür); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (ikiz-dirençli-avı + Prater-tekrarı) + K5b LookAHEAD-tekrarı + K5c ölçülmüyor-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım + kesit-ayrımı-ikiz-3-kuralı (AJAR-çözüm-kanıtı, R1-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-197; çapraz-chunk iddia-no takibi (1475-1478 + omurga; T375/T360/T359-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va197-cozum3-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + timing + eşik) + Z5 (R1-duyarlılık + ölçülmüyor-duyarlılık) ayrı ayaklarda; withdrawal-regain doğal-plato sayılmayacak.
- **Yanlış varsayımlar:** (a) ek-yok=nötr (ölçülmüyor-tavanı çürütür); (b) withdrawal=doğal (withdrawal-tavanı); (c) T375-tekrar=bağımsız (kesit-tavanı); (d) R1-ayarsız=neden (R1-tavanı). Ucuz alternatif: attenüasyon + ek-taraması önce okunur (tek Fig).
- **Revizyon:** K5c'ye ikiz-kesit-ayrımı-denetimi eklendi (T375-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("STEP 4" OR "STEP-1" OR NWCR) AND TITLE_ABS:(regain OR plateau) AND TITLE_ABS:(obesity))` | ikiz-serisi (T375/T360/T359-dışı) |
| L2 | `TITLE_ABS(((withdrawal OR "treatment withdrawal") AND TITLE_ABS:(regain OR weight) AND TITLE_ABS:(semaglutide OR "Look AHEAD")))` | withdrawal-kontrast (bağımsız-kesit) |
| L3 | 2024–2026: ikiz-ek-dağılım-güncellemesi (STEP/NWCR-ekleri) | yeni-pencere |
| K5a | En-güçlü-pro (ikiz-dirençli + Prater-tekrarı) | aleyhte-çekirdek |
| K5b | LookAHEAD-attenüasyon-tekrarı + ölçülmüyor-tavanı | ayrım/tavan |
| K5c | TTWP-eşik + ülke/SES + registry | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va197-cozum3-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga + T375 yeniden okunmaz; T375/T360/T359-kesitleri-TEKRAR-YOK). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 7-hit ilk-25 → 0 dörtlü-eklemli (T360/T375/T359-kesitleri-dışı); kayıt: va197-cozum3-trend-ikiz.md (TASLAK) → 1503.
- L2: withdrawal-kontrast → withdrawal-YOK (Europe-PMC-503); kayıt: va197-cozum3-withdrawal.md (TASLAK) → 1503-bağlamı.
- L3: supplement-dağılım-YOK (Fig-doğrulanamadı); kayıt: va197-cozum3-supplement-dagilim.md (TASLAK) → 1503-bağlamı.
- K5a: Smith-BLOOM-lorkaserin-Fig (n=3182→1553; Y1-−%14,8 + Y2-koruma-%67,9-vs-%50,3 + regain-+%2,53-vs-+%4,76; PMID-20647200) → 1504-YENİ-PRO.
- K5b: STEP-4-Rubino-Fig (n=803; ETD-−14,8-pp; net-−%5,0 + merdiven + R1-elenmedi + supplement-%E-total-YOK; VA-197-içi-ilk) → 1505-öldürücü-tavan.
- K5c: uniform-TTWP-eşiği-YOK (Horn-working + T2-uzlaşı-YOK) + SES-taşınamaz → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro BLOOM gerçek sinyal taşır (Y1-kayıp → Y2-koruma-ayrımı + kesinti-sonrası-regain + 5-HT2C-farmakolojisi; ikiz-dirençli) ama R1-elenemedi + farklı-ilaç → bağımsız-sürücü kuramaz.
- En-güçlü-tavan STEP-4: en-büyük-randomize-withdrawal + net-koruma + merdiven + R1-YOK + supplement-YOK → termination-tamamlanamaz.
- Falsifikatör: ATEŞLENMEDİ (ara-kol). Eklemli-sıfır (1503) + yeni-ikiz-dışı-pro-tavanlı (1504) + uneliminated-tavan (1505) → **VA-197 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1506). Revival: eklemli-seri + R1-çözen + ek-dağılım. T375/T360/T359-birleştirilemez.

## 6. K13 SONCU

| Ö1 (ikiz-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | BLOOM Fig-düzeyinde-geldi |
| Ö2 (Prater-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Prater-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | STEP-4-R1-tavan (öldürücü) |
| Ö5 (eşik/SES-tavanı) | ✅ **TUTTU** | Eşik-YOK + SES-taşınamaz |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — sinyal Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Kesit-ayrımı sinyali-öldürmedi, AJAR-güçlendirdi |

## 7. YENİ İDDİALAR (1503+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1503 | Eklemli-sıfır + withdrawal-YOK + ek-YOK (ikiz-kesiti) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1504 | BLOOM-pro: kesinti→koruma-ayrışması (ikiz-dirençli) | D2/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1505 | STEP-4-null + uneliminated + %E-YOK (öldürücü) | D2/E1 | korele (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1506 | T382 ara-hüküm: VA-197 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-197'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + T375 yeniden-okunmadı; T375/T360/T359-kesitleri-TEKRAR-YOK-denetlendi. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-382-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va197-cozum3-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1503+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va197 + T375-kayıtları (yeniden-okuma-yok; T375/T360/T359-kesitleri-TEKRAR-YOK).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** ikiz-kesit-çift-sayımı (T375-ayrımı-şart); R1-konfounder; ek-dağılım-YOK; eşik-genelleme.
