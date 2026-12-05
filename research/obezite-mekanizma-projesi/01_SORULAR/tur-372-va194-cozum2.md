# TUR 372: VA-194 — PLATO AJAR-ÇÖZÜM-2 TURU (OSTENDORF-PRO + BRUNNER-NULL İKİLİĞİ)

`#VA-194` `#plato` `#AJAR-cozum2` `#Ostendorf` `#Brunner`

**Tarih:** 2026-11-05
**Hedef:** VA-194 AJAR-çözüm-2 (T357/1405-1408-bağlam): quasi-dirençli-sinyal-avı + Ostendorf-bağımsız-tekrar-avı + validasyon-arama + Brunner-tekrarı. İkinci-AJAR-çözüm-turu (T371-kalıbı). Omurga T357 + T302-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-quasi-dirençli-sinyal + validasyonlu-set → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (plato-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Quasi-tavanı:** quasi-ayarsız-eğim nedensel-kanıt DEĞİL. **Ölçüm-tavanı:** validate-edilmemiş-set AJAR-çözümü DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1463+ (disk-doğrulamalı: 1464 satır, max 1466, tekil).
**Sıra-güvenliği:** max-id + VA-194-yeni-dosya-yokluğu (va194-cozum2-*) yazım-ÖNCESİ diskten doğrulandı (T340–T371 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T372-satırı eklenecek, tavan-aşılırsa T355-T356-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-plato
- **Operasyonel tanım:** Ostendorf/Brunner-ikiliğini-çözen-yeni-bağımsız-kanıt (quasi-dirençli-sinyal veya validasyonlu-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + quasi/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Quasi-ayarsız-eğim çözüm-kanıtı DEĞİL (quasi-tavanı ayrı-satırda).

### Quasi-tavanı
- **Operasyonel tanım:** Quasi-ayar-duyarlılığı-yapılmamış-ID-egiminin nedensel-kanıt-olarak taşınamazlığı; duyarlılık-analizi tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Quasi-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Ostendorf-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-set-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Brunner-tekrarı + ölçüm-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Plato-ölçek + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — quasi-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (dokuzuncu); Ö4-kalibrasyonu %60 (T371'de AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-quasi-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (plato-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (quasi-dirençli-avı + Ostendorf-tekrarı) + K5b Brunner-tekrarı + K5c ölçüm-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, quasi-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-194; çapraz-chunk iddia-no takibi (1405-1408 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va194-cozum2-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + quasi + doz) + Z5 (ölçüm-duyarlılık + validasyon) ayrı ayaklarda; quasi-ayarsız-eğim çözüm-kanıtı sayılmayacak (quasi-tavanı).
- **Yanlış varsayımlar:** (a) ID-egim = neden (quasi-tavanı çürütür); (b) ölçüm-var = validasyon (ölçüm-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) null = etkisizlik-değil-tavan. Ucuz alternatif: Brunner-tekrarı + ölçüm-tavanı önce okunur (tek Fig).
- **Revizyon:** K5c'ye validasyon-arama-denetimi eklendi (T357-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("weight regain" OR plateau) AND TITLE_ABS:(trend) AND TITLE_ABS:(obesity))` | plato-serisi-güncellemesi |
| L2 | `TITLE_ABS((disinhibition AND TITLE_ABS:(weight OR regain) AND TITLE_ABS:(prospective OR cohort)))` | quasi-tekrar-avı |
| L3 | 2024–2026: plato-ölçüm-validasyonu-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (quasi-dirençli + Ostendorf-tekrarı) | aleyhte-çekirdek |
| K5b | Brunner-tekrarı + ölçüm-tavanı | ayrım/tavan |
| K5c | Plato-ölçekleri + ülke/SES | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va194-cozum2-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 73-hit ilk-25 → 0 dörtlü-eklemli; kayıt: va194-cozum2-trend-plato.md (TASLAK) → 1463.
- L2: quasi-tekrar-avı → aday-VAR (omurga-identity-2 + Drapeau/Falck-OA + German-WCR/SOS-paywall; Fig-açılmadı); kayıt: va194-cozum2 worker-raporu → 1463-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (159-hit-snippet-sadece); kayıt: va194-cozum2-guncelleme.md (TASLAK) → 1463-bağlamı.
- K5a: Butryn-2009-Fig (n=81-completer; ID-değişimi→kilo-değişimi-r=0,36; ED-null; PMC5524144) → 1464-YENİ-PRO.
- K5b: Salmela-2023-Fig (n=98-DPS; 9y-disinhibisyon-null + restraint-aracılı; PMC10299913) → 1465-öldürücü-tavan.
- K5c: uniform-distrib-validasyon-YOK (S1-S4 + C1-C3 + E1-E3 hepsi-tavanlı) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Butryn quasi-direnç taşır (klinik-tartı + örtüşmesiz-pencere + 5-kovaryat + ED-null-özgüllüğü + Ostendorf-bağımsız) ama %66-atrisyon + sekonder-şişkinlik → bağımsız-sürücü kuramaz.
- En-güçlü-tavan Salmela: RCT-zemini + 9y-ölçümlü-kilo + mediation-kapısı-disinhibisyona-kapalı → plato-neden-kanıtı kurulamaz.
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1463) + yeni-quasi-dirençli-pro-tavanlı (1464) + mediation-null-tavanlı (1465) → **VA-194 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1466). Revival: ön-kayıtlı-quasi-çözen.

## 6. K13 SONCU

| Ö1 (quasi-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | Butryn-r=0,36 Fig-düzeyinde-geldi |
| Ö2 (Ostendorf-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Ostendorf-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Salmela-mediation-null (öldürücü) |
| Ö5 (plato/SES-tavanı) | ✅ **TUTTU** | Validasyon-YOK + registry-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — quasi-pro Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Quasi-tavanı sinyali-öldürmedi, AJAR-güçlendirdi; SIRA-HATASI: T371-Stage3-atlandı (VA-193-cozum2-swarmı-yapılmadı) — T371 sonraki-turda-tamamlanacak |

## 7. YENİ İDDİALAR (1463+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1463 | Eklemli-sıfır + quasi-aday + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1464 | Butryn-pro: ID-değişimi→kilo (quasi-dirençli) | D4/E4 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1465 | Salmela-null + restraint-aracılı (öldürücü) | D4/E4 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1466 | T372 ara-hüküm: VA-194 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-194'e betik YOK (ölçüm-kolu; stale borcu yok); omurga + T357 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-372-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va194-cozum2-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1463+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va194 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** quasi-tavanı; ölçüm-tavanı; plato-karışması.
