# TUR 386: VA-194 — PLATO AJAR-ÇÖZÜM-4 TURU (BUTRYN-PRO + SALMELA-NULL İKİLİĞİ; T372-KESİTİ)

`#VA-194` `#plato` `#AJAR-cozum4` `#Butryn` `#Salmela`

**Tarih:** 2026-11-05
**Hedef:** VA-194 AJAR-çözüm-4 (T372/1463-1466-bağlam): quasi-dirençli-sinyal-avı + Butryn-bağımsız-tekrar-avı + validasyonlu-ölçüm-arama + Salmela-tekrarı. Dördüncü-AJAR-çözüm-turu (T385-kalıbı). Omurga T372 + T357-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-quasi-dirençli-sinyal + validasyonlu-set → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (plato-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Quasi-tavanı:** quasi-ayarsız-eğim nedensel-kanıt DEĞİL. **Ölçüm-tavanı:** valide-edilmemiş-set AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1519+ (disk-doğrulamalı: 1520 satır, max 1522, tekil).
**Sıra-güvenliği:** max-id + VA-194-yeni-dosya-yokluğu (va194-cozum4-*) yazım-ÖNCESİ diskten doğrulandı (T340–T385 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T386-satırı eklenecek, tavan-aşılırsa T379-T380-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-plato-4
- **Operasyonel tanım:** Butryn/Salmela-ikiliğini-çözen-yeni-bağımsız-kanıt (quasi-dirençli-sinyal veya validasyonlu-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + quasi/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Quasi-ayarsız-eğim çözüm-kanıtı DEĞİL (quasi-tavanı ayrı-satırda).

### Validasyon-tavanı-4
- **Operasyonel tanım:** Regain-prediktif-validasyonu-olmayan-trait-setinin AJAR-çözüm-kanıtına taşınamazlığı; set-kullanımı tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Quasi-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Butryn-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-set-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Salmela-tekrarı + ölçüm-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Plato-ölçek + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-tavanı
### En çok yanlış çıkmasını beklediğim: Ö1 — quasi-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-sekizinci); Ö4-kalibrasyonu %60 (T385'te AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-quasi-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (plato-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (quasi-dirençli-avı + Butryn-tekrarı) + K5b Salmela-tekrarı + K5c ölçüm-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, validasyon-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-194; çapraz-chunk iddia-no takibi (1463-1466 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va194-cozum4-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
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

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va194-cozum4-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 73-hit ilk-25 → 0 dörtlü-eklemli; kayıt: va194-cozum4-trend-plato.md (TASLAK) → 1519.
- L2: quasi-tekrar-avı → repeat-YOK (190-hit-tam-taramalı; omurga-identity/Drapeau-Quebec/T357-null/T372-aday-hepsi-kriter-dışı); kayıt: L2-raporu → 1519-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (159-hit-snippet-sadece); kayıt: va194-cozum4-guncelleme.md (TASLAK) → 1519-bağlamı.
- K5a: Sawamoto-2017-Fig (n=86-Japon-kadın-BDT; post-disinhibisyon-OR-0,66/0,68; pre-null; FDR-ayık; PMID-28592990) → 1520-YENİ-PRO.
- K5b: Papini-2022-Fig (n=287-RCT; 6ay-bazal-disinhibisyon-1,04-NS + 18ay-hepsi-NS + R2-%7/11; PMID-35428328) → 1521-öldürücü-tavan.
- K5c: uniform-plato-validasyon-YOK (VAS/SQ/EMA-isim + R1-R4-tavanlı) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Sawamoto Butryn-bağımsız-tekrar taşır (Kyushu/Japon-kadın/grup-BDT/post-dinamiği; FDR; 12/24-ay-tekrar; hunger/BES/CES-D-null-özgüllüğü) ama n-küçük + sekonder + kohort-tek → bağımsız-sürücü kuramaz.
- En-güçlü-tavan Papini: büyük-RKÇ + prospektif-sıra-doğru + ölçümlü-tartı + plato-penceresi-null → quasi-neden-kanıtı kurulamaz.
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1519) + yeni-quasi-dirençli-pro-tavanlı (1520) + measurement-tavanlı-null (1521) → **VA-194 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1522). Revival: ön-kayıtlı-quasi-çözen.

## 6. K13 SONCU

| Ö1 (quasi-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | Sawamoto-post-dinamik Fig-düzeyinde-geldi (T372-bağımsız) |
| Ö2 (Butryn-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Butryn-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Papini-ölçümlü-null (öldürücü) |
| Ö5 (plato/SES-tavanı) | ✅ **TUTTU** | VAS-karışık + registry-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — quasi-pro Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Quasi-tavanı sinyali-öldürmedi, AJAR-güçlendirdi; T374-kesiti-korundu |

## 7. YENİ İDDİALAR (1519+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1519 | Eklemli-sıfır + quasi-aday-YOK + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1520 | Sawamoto-pro: post-disinhibisyon-korur (Butryn-bağımsız) | D4/E4 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1521 | Papini-null + ölçüm-tavanı (öldürücü) | D2/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1522 | T386 ara-hüküm: VA-194 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-194'e betik YOK (ölçüm-kolu; stale borcu yok); omurga + T372 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-386-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va194-cozum4-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1519+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va194 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** quasi-tavanı; ölçüm-tavanı; plato-karışması.
