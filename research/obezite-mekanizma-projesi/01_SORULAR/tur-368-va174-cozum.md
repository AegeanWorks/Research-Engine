# TUR 368: VA-174 — ORGANOTİN AJAR-ÇÖZÜM TURU (RANTAKOKKO-TEK-KOHORT + SERİ-SIFIR)

`#VA-174` `#organotin` `#AJAR-cozum` `#Rantakokko`

**Tarih:** 2026-11-04
**Hedef:** VA-174 AJAR-çözüm (T335/1314-1317-bağlam): Rantakokko-tek-kohort-tekrar-avı + seri-sıfır-güncellemesi + yeni-pencere + TBT-maruziyet-tavanı. En-eski-çözülmemiş-AJAR (T335; T336-VA-170-sonraya). Omurga T335-kayıtları yeniden okunmaz; bu tur çözüm-kanıtı-avı, tekrar-okuma-değil.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: yeni-bağımsız-organotin-sinyal → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-hükmü-korunur); yeni-veri-YOK → AJAR-SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Tek-kohort-tavanı:** Rantakokko-tek-kohort genelleme-kanıtı DEĞİL. **Maruziyet-tavanı:** TBT-ölçümü doz-neden-kanıtı DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1447+ (disk-doğrulamalı: 1444 satır, max 1446, tekil).
**Sıra-güvenliği:** max-id + VA-174-yeni-dosya-yokluğu (va174-cozum-*) yazım-ÖNCESİ diskten doğrulandı (T340–T367 dersi).
**K0-güvenliği:** INDEX 36.0 KB sınırda; T368-satırı eklenecek, tavan-aşılırsa T341-T344-satır-kısaltma-kuralı işletilir (T361-kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AJAR-çözüm-kanıtı-organotin
- **Operasyonel tanım:** Rantakokko-tek-kohort-hükmünü-çözen-yeni-bağımsız-kanıt (kohort-tekrar-sinyali veya null-tekrarı).
- **Ölçüm:** kohort-bağımsızlığı + Fig-düzeyi + doz-kolu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Aynı-kohort-uzantısı çözüm-kanıtı DEĞİL (tek-kohort-tavanı ayrı-satırda).

### Tek-kohort-tavanı
- **Operasyonel tanım:** Tek-kohort-pozitifin-bağımsız-tekrar-olmadan-genelleme-kanıtına taşınamazlığı; uzantı-analizi tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Bağımsız-organotin-tekrarı BULUNMAZ · güven: orta (%55) · doğrulama ölçütü: tekrar-taraması kayıtlı sonucu
### Ö2 — Seri-sıfır-sürer · güven: orta-yüksek (%60) · doğrulama ölçütü: seri-taraması
### Ö3 — Yeni-pencere-sinyali-üretmez · güven: orta (%55) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö4 — Aleyhte BULUNACAK: null/karışık + maruziyet-tavanı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — TBT-maruziyet + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — bağımsız-tekrar-çıkabilir (AJAR-güçlenir).
### Taban-oran tahmini: AJAR-çözüm sınıfı (beşinci); Ö4-kalibrasyonu %60 (T367'de sürücü-öldü).
### FALSİFİKATÖR (çift-yönlü): Yeni-bağımsız-sinyal → AJAR-GÜÇLENİR; yeni-null/karışık → SÜRÜCÜ-ÖLÜR (iz-korunur); yeni-veri-YOK → AJAR-SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Rantakokko-tekrar-avı + doz-penceresi) + K5b null/karışık + K5c maruziyet-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım (AJAR-çözüm-kanıtı, tek-kohort-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-174; çapraz-chunk iddia-no takibi (1314-1317 + omurga; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya-çözüm-avı (va174-cozum-*; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (trend-güncellemesi) + Z2/Z4 (tekrar + doz + cinsiyet) + Z5 (maruziyet-duyarlılık + kohort-bağımsızlık) ayrı ayaklarda; uzantı tekrar sayılmayacak (tek-kohort-tavanı).
- **Yanlış varsayımlar:** (a) tek-kohort = genelleme (tavanı çürütür); (b) maruziyet = doz (maruziyet-tavanı); (c) uzantı = tekrar (tek-kohort-tavanı); (d) null = etkisizlik-değil-tavan. Ucuz alternatif: null/karışık + maruziyet önce okunur (tek Fig).
- **Revizyon:** K5c'ye TBT-maruziyet-denetimi eklendi (T335-dersi). Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web; 2026-11-04 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(organotin AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))` | organotin-trend-güncellemesi |
| L2 | `TITLE_ABS((Rantakokko OR organotin OR tributyltin) AND TITLE_ABS:(adiposity OR obesity OR BMI) AND TITLE_ABS:(prospective OR cohort))` | kohort-tekrar-avı |
| L3 | 2024–2026: organotin-adipozite-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (Rantakokko-tekrar + doz-penceresi) | aleyhte-çekirdek |
| K5b | Null/karışık + cinsiyet-kolu | ayrım/tavan |
| K5c | Maruziyet-tavanı (TBT) + kohort-bağımsızlık | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va174-cozum-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; omurga yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 0-hit-eklemli (Europe-PMC-boş); kayıt: va174-cozum-trend-organotin.md (TASLAK) → 1447.
- L2: kohort-tekrar-avı → repeat-YOK (Fig-level-bağımsız-yok); kayıt: va174-cozum-kohort-tekrar.md (TASLAK) → 1447-bağlamı.
- L3: 6-aday-snippet-sadece (Fig-doğrulanmış-0); kayıt: va174-cozum-guncelleme.md (TASLAK) → 1447-bağlamı.
- K5a: Chamorro-Garcia-2013-Fig (transgenerasyonel-F1/F2/F3; F2-erkek-visseral-3/3-doz; NOAEL-altı-etkili; PMC3621201) → 1448-YENİ-MEKANİK-PRO.
- K5b: Gadogbe-Lehmler-2018-Fig (N=5163; total-Sn-BMI-null; ham-ANOVA-NS; cinsiyet-null) → 1449-öldürücü-tavan.
- K5c: maruziyet-joint-YOK (TBT/DBT/MBT/DOT/TPT × adipozite-0; matriks/yol-ayrışmamış) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Chamorro transgenerasyonel-mekanizma taşır (3-doz + ROSI-kontrol + F2/F3-kalıcılık + NOAEL-altı) ama hayvan + kohort-kanıtı-değil → bağımsız-insan-sürücü kuramaz.
- En-güçlü-tavan Gadogbe: N-en-büyük + ayarlı-null + cinsiyet-null → tek-kohort-genellemesi kurulamaz.
- Falsifikatör: ATEŞLENMEDİ (çift-yön). Eklemli-sıfır (1447) + yeni-mekanik-pro-tavanlı (1448) + popülasyon-null-tavanlı (1449) → **VA-174 AJAR-GÜÇLENDİ (SÜRER; ÇÖZÜLMEDİ)** (1450). Revival: insan-prospektif-organotin-tekrarı.

## 6. K13 SONCU

| Ö1 (tekrar-bulunmaz) | ⚠️ **KISMEN-YANLIŞ (kohort-yok; mekanik-var)** | Uniform-tekrar-YOK-ama-Chamorro-çıktı |
| Ö2 (seri-sıfır-sürer) | ✅ **TUTTU** | Eklemli-0 |
| Ö3 (yeni-pencere-sinyalsiz) | ✅ **TUTTU** | Fig-doğrulanmış-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Gadogbe-null (öldürücü) |
| Ö5 (TBT-tavanı) | ✅ **TUTTU** | Maruziyet-joint-YOK |
| En çok yanlış çıkmasını beklediğim | Ö1 | Kısmi-gerçekleşti — kohort-yok-ama-mekanik-var |
| Kendi hatam | Ö1-yönü | Mekanik-pro AJAR-öldürmedi, güçlendirdi |

## 7. YENİ İDDİALAR (1447+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1447 | Eklemli-sıfır + tekrar-YOK + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1448 | Chamorro-mekanik-pro (transgenerasyonel) | D2/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1449 | Gadogbe-null + total-Sn-tavanı (öldürücü) | D9/E4 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1450 | T368 ara-hüküm: VA-174 AJAR-güçlendi | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-174'e betik YOK (tavan-kolu; stale borcu yok); omurga-va174 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-368-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va174-cozum-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1447+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-sınırda-satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-va174 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** tek-kohort=genelleme-sanılması; maruziyet-tavanı; uzantı=tekrar-sanılması.
