# TUR 389: VA-197 — SONLANDIRMA-İKİZ AJAR-ÇÖZÜM-4 TURU (HORN-SURMOUNT4-POSTHOC + S-LITE-KORUMA + İKİZ-TAVANI; T382-KESİTİ-DIŞI)

`#VA-197` `#sonlandirma-ikiz` `#AJAR-cozum4` `#Horn` `#SLiTE`

**Tarih:** 2026-11-06
**Hedef:** VA-197 AJAR-çözüm-4 (T382/1503-1506-bağlam): eklemli-seri-yeniden-avı + R1-çözen-avı + validasyonlu-ek-dağılım + Horn-SURMOUNT4-posthoc-Fig + S-LiTE-koruma + ikiz-tavanı (Hainer/Pietiläinen). Dördüncü-AJAR-çözüm-turu (T388-kalıbı). Omurga T382 + T375-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-ikiz-dirençli-sinyal + validasyonlu-null-tekrarı → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (TTWP-korunur; supplement-ölür); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Kesit-ayrımı-ikiz-4-kuralı:** T382/T375/T360/T359-kesitleri yeniden-sayılmaz. **R1-tavanı:** R1-ayarsız-withdrawal nedensel-kanıt DEĞİL (posthoc-etki-tavanlı). **Ölçüm-tavanı:** valide-edilmemiş-ek-dağılım AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1530+ (disk-doğrulamalı: 1527 satır, max 1529, tekil).
**Sıra-güvenliği:** max-id + VA-197-yeni-dosya-yokluğu (va197-cozum4-*) yazım-ÖNCESİ diskten doğrulandı (T340–T388 dersi).
**K0-güvenliği:** INDEX 35.7 KB (tavan-altı); T389-satırı eklenecek, tavan-aşılırsa K0-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-ikiz-4
- **Operasyonel tanım:** Horn/S-LiTE-ikiliğini-çözen-yeni-bağımsız-kanıt (ikiz-dirençli-sinyal veya validasyonlu-null-tekrarı; T382/T375/T360/T359-kesitleri-dışı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + R1/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** T382/T375/T360/T359-kesit-tekrarı çözüm-kanıtı DEĞİL (kesit-ayrımı-ikiz-4 ayrı-satırda).

### Kesit-ayrımı-ikiz-4-kuralı
- **Operasyonel tanım:** T382/T375/T360/T359-kesitlerinin bu-turda-yeniden-sayılmaması (bağımsız-kesitle-sınırlılık); ihlali çift-sayım-hükmündedir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — İkiz-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Horn-bağımsız-tekrar BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-ek-dağılım-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: S-LiTE-koruma + Hainer-ikiz-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — R1-doz-yanıt + enrichment-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — ikiz-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-altıncı); Ö4-kalibrasyonu %60 (T388'de AJAR-sürdü).
### FALSİFİKATÖR (çift-yönlü): Yeni-ikiz-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (TTWP-korunur; supplement-ölür); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Horn-posthoc + S-LiTE-koruma) + K5b ikiz-tavanı (Hainer/Pietiläinen) + K5c R1/enrichment-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım + kesit-ayrımı-ikiz-4-kuralı; tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-197; çapraz-chunk iddia-no takibi (1503-1506 + omurga; T382/T375/T360/T359-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 7 kayıt-dosya-çözüm-avı (va197-cozum4-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + timing + eşik) + Z5 (R1-duyarlılık + ölçülmüyor-duyarlılık) ayrı ayaklarda; withdrawal-regain doğal-plato sayılmayacak.
- **Yanlış varsayımlar:** (a) ek-yok=nötr (ölçülmüyor-tavanı çürütür); (b) withdrawal=doğal (withdrawal-tavanı); (c) T382-tekrar=bağımsız (kesit-tavanı); (d) posthoc=neden (R1-tavanı). Ucuz alternatif: Horn + S-LiTE önce okunur (iki Fig).
- **Revizyon:** K5c'ye posthoc-enrichment-denetimi eklendi (T382-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI (Europe PMC + web + ClinicalTrials.gov; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("SURMOUNT-4" OR "STEP 4" OR twin) AND TITLE_ABS:(regain OR withdrawal) AND TITLE_ABS:(obesity))` | ikiz-termination-serisi (T382-dışı) |
| L2 | `TITLE_ABS(((withdrawal OR "treatment withdrawal") AND TITLE_ABS:(regain OR weight) AND TITLE_ABS:(tirzepatide OR semaglutide OR liraglutide)))` | withdrawal-kontrast (bağımsız-kesit) |
| L3 | 2024–2026: ikiz-ek-dağılım-güncellemesi (STEP/SURMOUNT-ekleri) | yeni-pencere |
| K5a | En-güçlü-pro (Horn-posthoc + S-LiTE-koruma) | aleyhte-çekirdek |
| K5b | İkiz-tavanı (Hainer-r0.85 + Pietiläinen-küçük-etki) | ayrım/tavan |
| K5c | R1-doz-yanıt + enrichment + registry | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va197-cozum4-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga + T382 yeniden okunmaz; T382/T375/T360/T359-kesitleri-TEKRAR-YOK). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: eklemli-ikiz-termination-serisi bulunamadı (ikiz-kesit + termination-kesiti ayrı; joint-model YOK); kayıt: va197-cozum4-trend-ikiz.md → 1530.
- L2: withdrawal-kontrast → Horn-posthoc-Fig (n=308; ≥%25-regain-%82 + doz-yanıtlı-reversal + <%25-koruyan; PMID-41284285) + S-LiTE-koruma (n=166; egzersiz-korur/liraglutid-regain; PMID-38544798); kayıt: va197-cozum4-withdrawal.md → 1530-bağlamı.
- L3: supplement-dağılım-YOK (validasyonlu-Fig-doğrulanamadı); kayıt: va197-cozum4-supplement-dagilim.md → 1530-bağlamı.
- K5a: Horn-posthoc (n=308; bel-çevresi/non-HDL/açlık-insülin doz-yanıtlı; <%25-koruyan-faydayı-korur; NCT04660643) → 1531-YENİ-PRO-tavanlı.
- K5b: Hainer-ikiz-r0.85 (14 MZ-çifti; VLCD-kayıp-intrapair-r0.85; PMID-10951545) + Pietiläinen-küçük-etki (MZ-diskordant +0.4-kg/m2; PMID-21829159) → 1531-tavan-ikilisi.
- K5c: R1-ayarsız-posthoc + enrichment (lead-in-%10-kesiti + 1:1-randomizasyon) + registry-TASLAK → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Horn gerçek sinyal taşır (kesinti→doz-yanıtlı-kardiyometabolik-reversal + <%25-koruyan-altgrup; tirzepatide-çekilmesi) ama posthoc + enrichment + R1-ayarsız → bağımsız-sürücü kuramaz.
- En-güçlü-koruma S-LiTE: egzersiz-korur/liraglutid-regain (1-yıl-post-terminasyon) → termination-tamamlanamaz ama egzersiz-attenüasyonu (TTWP-korunur).
- İkiz-tavanı Hainer/Pietiläinen: kayıp-yanıtı-genetik (r0.85) + diyet-küçük-etki (+0.4) → ikiz-direnci-gerçek-ama-tavanlı.
- Falsifikatör: ATEŞLENMEDİ (ara-kol). Eklemli-sıfır (1530) + Horn-tavanlı-pro (1531) + ikiz-tavanı → **VA-197 AJAR-SÜRER (ÇÖZÜLMEDİ)** (1532). Revival: ön-kayıtlı-R1-çözen + eklemli-seri.

## 6. K13 SONCU

| Ö1 (ikiz-dirençli-yok) | ✅ **TUTTU-kısmi** | Yeni-ikiz-Fig-YOK; Hainer-tavan-tekrarı |
| Ö2 (Horn-tekrarı-yok) | ❌ **YANLIŞ (sinyal-var)** | Horn-posthoc-Fig-düzeyinde-geldi |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | S-LiTE-koruma + ikiz-tavanı |
| Ö5 (R1-tavanı) | ✅ **TUTTU** | Posthoc + enrichment-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku-kısmi — sinyal-tavanlı-geldi-ama-ikiz-değil |
| Kendi hatam | Ö2-yönü | Horn-bağımsız-sinyali-kaçırmışım; posthoc-tavanı-kurtardı |

## 7. YENİ İDDİALAR (1530+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1530 | Eklemli-sıfır + withdrawal-YOK + ek-YOK (uniform-ikiz-araması) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1531 | Horn-posthoc + S-LiTE-koruma + ikiz-tavanı (tavanlı-pro) | D2/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1532 | T389 ara-hüküm: VA-197 AJAR-sürer | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-197'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + T382 yeniden-okunmadı; T382/T375/T360/T359-kesitleri-TEKRAR-YOK-denetlendi. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-389-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va197-cozum4-*.md` (7 yeni) · `02_LITERATUR/iddia-defteri.md` (1530+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınır-altı) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va197 + T382-kayıtları (yeniden-okuma-yok; T382/T375/T360/T359-kesitleri-TEKRAR-YOK).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** posthoc-R1-konfounder; enrichment-kesiti; ek-dağılım-YOK; ikiz-n-küçük (14-çift).
