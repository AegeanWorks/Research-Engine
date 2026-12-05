# TUR 385: VA-193 — GÖÇMEN AJAR-ÇÖZÜM-4 TURU (KİNRA-SİBLİNG + DİAZ-NULL İKİLİĞİ; T371-KESİTİ)

`#VA-193` `#gocmen` `#AJAR-cozum4` `#Kinra` `#Diaz`

**Tarih:** 2026-11-05
**Hedef:** VA-193 AJAR-çözüm-4 (T371/1459-1462-bağlam): Kinra-bağımsız-tekrar-avı + Diaz-tekrar-avı + validasyonlu-maruziyet-arama + seçim-çözen-avı. Dördüncü-AJAR-çözüm-turu (T384-kalıbı). Omurga T371 + T299-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-seçim-dirençli-sinyal + validasyonlu-maruziyet → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (gradyan-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Seçim-tavanı:** seçim-ayarsız-gradyan nedensel-kanıt DEĞİL. **Maruziyet-tavanı:** maruziyet-karışık-G2-pik bağımsız-neden-kanıtı DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1515+ (disk-doğrulamalı: 1516 satır, max 1518, tekil).
**Sıra-güvenliği:** max-id + VA-193-yeni-dosya-yokluğu (va193-cozum4-*) yazım-ÖNCESİ diskten doğrulandı (T340–T384 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T385-satırı eklenecek, tavan-aşılırsa T379-T380-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-göçmen-4
- **Operasyonel tanım:** Kinra/Diaz-ikiliğini-çözen-yeni-bağımsız-kanıt (seçim-dirençli-sinyal veya validasyonlu-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + seçim/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Seçim-ayarsız-gradyan çözüm-kanıtı DEĞİL (seçim-tavanı ayrı-satırda).

### Maruziyet-tavanı-4
- **Operasyonel tanım:** Maruziyet-karışık-G2-pikinin bağımsız-neden-kanıtı-olarak taşınamazlığı; maruziyet-ayarlı-analiz tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Seçim-dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Kinra-bağımsız-tekrar BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-maruziyet-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Diaz-tekrarı + seçim-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Ülke/SES + ölçüm-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — seçim-dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-sekizinci); Ö4-kalibrasyonu %60 (T384'te AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-seçim-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (gradyan-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (seçim-dirençli-avı + Kinra-tekrarı) + K5b Diaz-tekrarı + K5c maruziyet-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, maruziyet-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-193; çapraz-chunk iddia-no takibi (1459-1462 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va193-cozum4-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + seçim + doz) + Z5 (maruziyet-duyarlılık + validasyon) ayrı ayaklarda; seçim-ayarsız-gradyan çözüm-kanıtı sayılmayacak (seçim-tavanı).
- **Yanlış varsayımlar:** (a) kuşak-gradyan = neden (seçim-tavanı çürütür); (b) maruziyet-karışık = ayarlı (maruziyet-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) null = etkisizlik-değil-tavan. Ucuz alternatif: seçim-tekrarı + maruziyet önce okunur (tek Fig).
- **Revizyon:** K5c'ye maruziyet-ayar-denetimi eklendi (T371-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("migrant" OR migration) AND TITLE_ABS:(trend OR generation) AND TITLE_ABS:(obesity OR BMI))` | göçmen-serisi-güncellemesi |
| L2 | `TITLE_ABS((migration AND TITLE_ABS:(selection) AND TITLE_ABS:(obesity OR BMI)))` | seçim-dirençli-tekrar-avı |
| L3 | 2024–2026: göçmen-maruziyet-validasyonu-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (seçim-dirençli + Kinra-tekrarı) | aleyhte-çekirdek |
| K5b | Diaz-tekrarı + seçim-tavanı | ayrım/tavan |
| K5c | Maruziyet-ayarı + ülke/SES/ölçüm | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va193-cozum4-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 30-hit ilk-25 → 0 dörtlü-eklemli (Fig-açılmadı); kayıt: va193-cozum4-trend-gocmen.md (TASLAK) → 1515.
- L2: seçim-tekrar-avı → repeat-YOK (Miwa/Zhou-ayrı; Fu-aynı-Fig-sayılmadı); kayıt: va193-cozum4-secim-tekrar.md (TASLAK) → 1515-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (umbrella/scoping/NYC-snippet-sadece); kayıt: va193-cozum4-guncelleme.md (TASLAK) → 1515-bağlamı.
- K5a: Mumu-2022-IMS-Fig (n=164-erkek-çifti; BMI-+%1,1 + skinfold-+17,22mm + inaktivite-OR-3,3; PMID-36166448) → 1516-YENİ-PRO.
- K5b: Bostean-2013-Fig (N=160.265; kronik-recent-1,072-ns + return-0,825-ns + SRH-ters-seçim; PMID-22618355) → 1517-öldürücü-tavan.
- K5c: uniform-distrib-validasyon-YOK (V1-V5-hepsi-tavan; kayıtlar-dışı) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Mumu sibling-Fig taşır (dijital-tartı + Harpenden-skinfold + Mikhail-üçgeni + Kinra-bağımsız-kohort) ama n-küçük + kesitsel + premigration-yağ/Heckman-açık → bağımsız-sürücü kuramaz.
- En-güçlü-tavan Bostean: ulusal-binational + kronik-null + SRH-ters-seçim + fonksiyonel-seçer/metabolik-seçmez → salmon-obezitede-çalışmaz.
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1515) + yeni-seçim-dirençli-pro-tavanlı (1516) + seçim-ters-null-tavanlı (1517) → **VA-193 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1518). Revival: ön-kayıtlı-seçim-çözen.

## 6. K13 SONCU

| Ö1 (seçim-dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | Mumu-sibling Fig-düzeyinde-geldi |
| Ö2 (Kinra-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Kinra-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Bostean-null (öldürücü) |
| Ö5 (ülke/SES-tavanı) | ✅ **TUTTU** | Validasyon-YOK + registry-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — sibling-pro Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Seçim-tavanı sinyali-öldürmedi, AJAR-güçlendirdi; T371-kesiti-korundu |

## 7. YENİ İDDİALAR (1515+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1515 | Eklemli-sıfır + sibling-aday-YOK + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1516 | Mumu-sibling-pro + Mikhail-üçgeni (seçim-dirençli) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1517 | Bostean-null + SRH-ters-seçim (öldürücü) | D2/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1518 | T385 ara-hüküm: VA-193 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-193'e betik YOK (tavan-kolu; stale borcu yok); omurga + T371 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-385-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va193-cozum4-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1515+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va193 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** seçim-tavanı; maruziyet-karışması; binational-karışık.
