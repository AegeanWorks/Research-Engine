# TUR 383: VA-170 — PFAS AJAR-ÇÖZÜM-3 TURU (DİNG-PRO + FRANGİONE-NULL İKİLİĞİ; T376-KESİTİ)

`#VA-170` `#PFAS` `#AJAR-cozum3` `#Ding` `#Frangione`

**Tarih:** 2026-11-05
**Hedef:** VA-170 AJAR-çözüm-3 (T376/1479-1482-bağlam): dirençli-sinyal-avı + Ding-bağımsız-tekrar-avı + validasyonlu-maruziyet-arama + Frangione-tekrarı. Üçüncü-AJAR-çözüm-turu (T382-kalıbı). Omurga T376 + T336-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-dirençli-sinyal + validasyonlu-maruziyet → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Plasebo-tavanı:** plasebo-etkileşimi nedensel-kanıt DEĞİL. **İkame-tavanı:** GenX/ADONA-yükseliş PFOA-düşüş-kanıtı DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1507+ (disk-doğrulamalı: 1504 satır, max 1506, tekil).
**Sıra-güvenliği:** max-id + VA-170-yeni-dosya-yokluğu (va170-cozum3-*) yazım-ÖNCESİ diskten doğrulandı (T340–T382 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T383-satırı eklenecek, tavan-aşılırsa T377-T378-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-PFAS-3
- **Operasyonel tanım:** Ding/Frangione-ikiliğini-çözen-yeni-bağımsız-kanıt (dirençli-sinyal veya validasyonlu-null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + maruziyet/validasyon-durumu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Aynı-kohort-uzantısı çözüm-kanıtı DEĞİL (tekrar-tavanı ayrı-satırda).

### Plasebo-tavanı-3
- **Operasyonel tanım:** Plasebo-kolu-etkileşiminin (Ding-paterni) nedensel-kanıt-olarak taşınamazlığı; etkileşim-analizi tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Dirençli-sinyal BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Ding-bağımsız-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: kohort-taraması
### Ö3 — Validasyonlu-maruziyet-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: metodoloji-taraması
### Ö4 — Aleyhte BULUNACAK: Frangione-tekrarı + ikame-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — GenX/ADONA-ikame-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — dirençli-sinyal-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (on-altıncı); Ö4-kalibrasyonu %60 (T382'de AJAR-güçlendi).
### FALSİFİKATÖR (çift-yönlü): Yeni-dirençli + validasyonlu → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (dirençli-avı + Ding-tekrarı) + K5b Frangione-tekrarı + K5c ikame-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, plasebo-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-170; çapraz-chunk iddia-no takibi (1479-1482 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va170-cozum3-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + cinsiyet + doz) + Z5 (ikame-duyarlılık + kohort-bağımsızlık) ayrı ayaklarda; uzantı tekrar sayılmayacak (tekrar-tavanı).
- **Yanlış varsayımlar:** (a) kohort-demeti = bağımsızlık (tavanı çürütür); (b) PFOA-düşüş = azalış (ikame-tavanı); (c) uzantı = tekrar (tekrar-tavanı); (d) plasebo-etkileşim = neden (plasebo-tavanı). Ucuz alternatif: null/karışık + ikame önce okunur (tek Fig).
- **Revizyon:** K5c'ye GenX/ADONA-yer-değişimi-denetimi eklendi (T376-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-05 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(PFAS AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))` | PFAS-trend-güncellemesi |
| L2 | `TITLE_ABS((Cardenas AND TITLE_ABS:(adiposity OR obesity)) OR TITLE_ABS:(PFAS AND placental AND prospective))` | dirençli-tekrar-avı |
| L3 | 2024–2026: PFAS-maruziyet-validasyonu-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (dirençli + Ding-tekrarı) | aleyhte-çekirdek |
| K5b | Frangione-tekrarı + kız-null-tavanı | ayrım/tavan |
| K5c | İkame-tavanı (PFOA/GenX/ADONA) + kohort-bağımsızlık | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va170-cozum3-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 19-hit ilk-25 → 0 dörtlü-eklemli (1-Fig-adayı-sayılmadı); kayıt: va170-cozum3-trend-pfas.md (TASLAK) → 1507.
- L2: dirençli-tekrar-avı → repeat-YOK (469-hit-0-Fig-bağımsız); kayıt: va170-cozum3-direnc-tekrar.md (TASLAK) → 1507-bağlamı.
- L3: 2024-26-Fig-doğrulanmış-YOK (genç-nesil-snippet-sadece); kayıt: va170-cozum3-guncelleme.md (TASLAK) → 1507-bağlamı.
- K5a: Li-2025-BBC-Fig (n=1189-delivery; PFHxS-+0,07z + PFDeA-OWO + karışım-+0,21 + joint-RR-1,99; PMID-39705976) → 1508-YENİ-PRO.
- K5b: Stratakis-2022-meta-Fig (21-çalışma; PFOS-+0,00 + WC-null + RR-0,99; PMID-34766696) → 1509-öldürücü-tavan.
- K5c: ikame-joint-YOK (GenX/ADONA-pediatrik-sıfır; panel-VAR-joint-YOK) → tavan kayıtta.

## 6. K13 SONCU

| Ö1 (dirençli-yok) | ❌ **YANLIŞ (sinyal-var)** | Li-BBC Fig-düzeyinde-geldi (T376-kesiti-dışı) |
| Ö2 (Ding-tekrarı-yok) | ✅ **TUTTU** | Bağımsız-Ding-tekrar-YOK |
| Ö3 (validasyonlu-sinyalsiz) | ✅ **TUTTU** | Validasyon-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Stratakis-meta-null (öldürücü) |
| Ö5 (ikame-tavanı) | ✅ **TUTTU** | Joint-YOK + tekrar-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku gerçekleşti — sinyal Fig-düzeyinde-geldi |
| Kendi hatam | Ö1-yönü | Direnç-tavanı sinyali-öldürmedi, AJAR-güçlendirdi; T376-kesiti-korundu |

## 7. YENİ İDDİALAR (1507+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1507 | Eklemli-sıfır + dirençli-tekrar-YOK + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1508 | Li-pro: delivery-PFAS → 2-18y-adipozite | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1509 | Stratakis-meta-null + WC/RR-null (öldürücü) | D3/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1510 | T383 ara-hüküm: VA-170 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-170'e betik YOK (tavan-kolu; stale borcu yok); omurga + T376 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-383-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va170-cozum3-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1507+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va170 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** plasebo-etkileşim-sanılması; ikame-tavanı; kohort-tekrarı.
