# TUR 379: VA-194 — PLATO AJAR-ÇÖZÜM-3 TURU (BUTRYN-PRO + SALMELA-NULL İKİLİĞİ; T372-KESİTİ)

`#VA-194` `#plato` `#AJAR-cozum3` `#Butryn` `#Salmela`

**Tarih:** 2026-11-05
**Hedef:** VA-194 AJAR-çözüm-3 (T372/1463-1466-bağlam): quasi-dirençli-sinyal-avı + Butryn-bağımsız-tekrar-avı + validasyonlu-ölçüm-arama + Salmela-tekrarı. Üçüncü-AJAR-çözüm-turu (T378-kalıbı). Omurga T372 + T357-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-quasi-dirençli-sinyal + validasyonlu-set → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (plato-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Quasi-tavanı:** quasi-ayarsız-eğim nedensel-kanıt DEĞİL. **Ölçüm-tavanı:** valide-edilmemiş-set AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1491+ (disk-doğrulamalı: 1488 satır, max 1490, tekil).
**Sıra-güvenliği:** max-id + VA-194-yeni-dosya-yokluğu (va194-cozum3-*) yazım-ÖNCESİ diskten doğrulandı (T340–T378 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T379-satırı eklenecek, tavan-aşılırsa T364-T366-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-plato-3
- **Operasyonel tanım:** Butryn/Salmela-ikiliğini-çözen-yeni-bağımsız-kanıt (quasi-dirençli-sinyal veya validasyonlu-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + quasi/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Quasi-ayarsız-eğim çözüm-kanıtı DEĞİL (quasi-tavanı ayrı-satırda).

### Validasyon-tavanı
- **Operasyonel tanım:** Regain-prediktif-validasyonu-olmayan-trait-setinin çözüm-kanıtına taşınamazlığı; set-kullanımı tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Quasi-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Butryn-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-set-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Salmela-tekrarı + ölçüm-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Plato-ölçek + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — quasi-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-dördüncü); Ö4-kalibrasyonu %60 (T378'de AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-quasi-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (plato-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (quasi-dirençli-avı + Butryn-tekrarı) + K5b Salmela-tekrarı + K5c ölçüm-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, validasyon-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-194; çapraz-chunk iddia-no takibi (1463-1466 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va194-cozum3-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + quasi + doz) + Z5 (ölçüm-duyarlılık + validasyon) ayrı ayaklarda; quasi-ayarsız-eğim çözüm-kanıtı sayılmayacak (quasi-tavanı).
- **Yanlış varsayımlar:** (a) ID-egim = neden (quasi-tavanı çürütür); (b) ölçüm-var = validasyon (ölçüm-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) null = etkisizlik-değil-tavan. Ucuz alternatif: Salmela-tekrarı + ölçüm-tavanı önce okunur (tek Fig).
- **Revizyon:** K5c'ye validasyon-arama-denetimi eklendi (T372-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("weight regain" OR plateau) AND TITLE_ABS:(trend) AND TITLE_ABS:(obesity))` | plato-serisi-güncellemesi |
| L2 | `TITLE_ABS((disinhibition AND TITLE_ABS:(weight OR regain) AND TITLE_ABS:(prospective OR cohort)))` | quasi-tekrar-avı |
| L3 | 2024–2026: plato-ölçüm-validasyonu-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (quasi-dirençli + Butryn-tekrarı) | aleyhte-çekirdek |
| K5b | Salmela-tekrarı + ölçüm-tavanı | ayrım/tavan |
| K5c | Plato-ölçekleri + ülke/SES | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va194-cozum3-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 73-hit ilk-25 → 0 dörtlü-eklemli (Fig-açılmadı); kayıt: va194-cozum3-trend-plato.md (TASLAK) → 1491.
- L2: quasi-tekrar-avı → repeat-YOK (190-hit; Lillis/German-WCR/SOS/Brunner-omurga-içi-sayılmadı; Quebec/Pekkarinen-kriter-dışı); kayıt: L2-raporu → 1491-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (159-hit-snippet-sadece); kayıt: va194-cozum3-guncelleme.md (TASLAK) → 1491-bağlamı.
- K5a: Sawamoto-2017-Fig (n=86-Japon-kadın-BDT; post-disinhibisyon-12ay-OR-0,66 + 24ay-OR-0,68; pre-trait-null; PMC5460352) → 1492-YENİ-PRO.
- K5b: Hays-Roberts-2008-Fig (n=535; fleksibl-null + internal/external-yön-karışık + Fig1-sönüm; PMC2713727) → 1493-öldürücü-tavan.
- K5c: uniform-plato-validasyon-YOK (VAS/SQ/TFEQ/PFS-isim-düzeyi; R1-R4-trait-dışı) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Sawamoto Butryn-bağımsız-tekrar taşır (Kyushu-vs-Drexel; post-dinamiği-aynı-ders; FDR + 12/24-ay-tekrar) ama n-küçük + sekonder + kohort-tek → bağımsız-sürücü kuramaz.
- En-güçlü-tavan Hays: n=535 + 20-yıl + adj-R2-0,257/0,354 + tek-ölçek-genelleme-çöker + DLC-tartısız → plato-neden-kanıtı kurulamaz.
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1491) + yeni-quasi-dirençli-pro-tavanlı (1492) + measurement-tavanlı-null (1493) → **VA-194 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1494). Revival: ön-kayıtlı-quasi-çözen.

## 6. K13 SONCU

| Ö1 (quasi-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | Sawamoto-post-eğim Fig-düzeyinde-geldi |
| Ö2 (Butryn-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Butryn-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Hays-null (öldürücü) |
| Ö5 (plato/SES-tavanı) | ✅ **TUTTU** | VAS-karışık + registry-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — quasi-pro Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Quasi-tavanı sinyali-öldürmedi, AJAR-güçlendirdi; T372-kesiti-korundu |

## 7. YENİ İDDİALAR (1491+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1491 | Eklemli-sıfır + quasi-aday-YOK + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1492 | Sawamoto-pro: post-disinhibisyon-korur (12/24-ay) | D4/E4 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1493 | Hays-null + tek-ölçek-çöküşü (öldürücü) | D2/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1494 | T379 ara-hüküm: VA-194 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-194'e betik YOK (ölçüm-kolu; stale borcu yok); omurga + T372 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-379-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va194-cozum3-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1491+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va194 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** quasi-tavanı; ölçüm-tavanı; plato-karışması.
