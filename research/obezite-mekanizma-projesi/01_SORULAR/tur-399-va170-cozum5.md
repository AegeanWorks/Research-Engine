# TUR 399: VA-170 — PFAS AJAR-ÇÖZÜM-5 TURU (YENİ-NESİL-PANEL + K5-NULL + PAF-TASARIM + 5-TAVAN; T390-KESİTİ-DIŞI)

`#VA-170` `#PFAS` `#AJAR-cozum5` `#karışım` `#ikame`

**Tarih:** 2026-11-06
**Hedef:** VA-170 AJAR-çözüm-5 (T390/1533-1535-bağlam + T376-omurga): yeni-nesil-panel + prereg-tekrar-avı + eklemli-trend-avı + K5-null + PAF-tasarım + 5-tavan. Beşinci-AJAR-çözüm-turu (T390-kalıbı; T390 Burdeau/Ouidir/Choi/Wu-kesitleri yeniden okunmaz).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi eklemli-tanımı + ikame-makası).
**Kapsam kilidi:** Yeni VA açılmayacak. AJAR-çözüm-kuralı: ön-kayıtlı-tekrar + R1-çözen + eklemli-seri → AJAR-GÜÇLENİR; yeni-null/karışık → ÖLÜR-yönü (mekanik-korunur); yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + T390-kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** eklemli-trend + prereg-kayıtları TASLAK (D4/E3; yokluk-çıkarımı-tavanlı). **Protokol-kuralı:** PAF-kaydı tasarım-girdisidir (hesap-YOK; etki-iddiası-üretmez). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1576+ (disk-doğrulamalı: 1575 tekil, max 1575).
**Sıra-güvenliği:** max-id + VA-170-yeni-dosya-yokluğu (va170-cozum5-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 35.9 KB sınırda; T399-satırı K0-T400-birleştirme-kuralıyla (T392-T398 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Eklemli-seri-5
- **Operasyonel tanım:** Aynı-popülasyonda PFAS-serum-trendi × adipozite-joint-modeli (Botelho/Pan-düşüş-bandı + Sun-köprüsü; joint-count>0-şart).
- **Ölçüm:** hitCount + joint-sayımı (eklemli≠ayrı); joint-0 = yokluk-hükmü.

### İkame-makası-5
- **Operasyonel tanım:** Legacy-PFAS-düşüşü (-%88) vs yeni-nesil-artışı (+%104) makası; GenX-sütunu-boş-iken ikame-güvenliği-hükmü-YOK.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Eklemli-PFAS-seri BULUNMAZ (joint-0-sürer) · güven: yüksek (%80) · doğrulama ölçütü: hitCount-297-taraması
### Ö2 — Preregistered-PFAS-tekrar BULUNMAZ · güven: yüksek (%80) · doğrulama ölçütü: CRD-taraması
### Ö3 — R1-çözen-tekrar BULUNMAZ · güven: orta (%60) · doğrulama ölçütü: kohort-taraması
### Ö4 — Aleyhte BULUNACAK: Stratakis-sıkı-sıfır + karışım-ters + ikame-makası · güven: yüksek (%75) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Tek-spot/karışım/R1-tavanı karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö3 — R1-çözen-ikinci-derece-çıkar (Bennett/Brataatmaja-karışır).
### Taban-oran tahmini: AJAR-çözüm sınıfı (yirmi-altıncı); Ö4-kalibrasyonu %70 (T398'de AJAR-sürdü).
### FALSİFİKATÖR (çift-yönlü): Ön-kayıtlı + R1-çözen + eklemli → GÜÇLENİR; yeni-null/karışık → ÖLÜR-yönü; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (yeni-nesil-panel + PAF-tasarım) + K5b null (Stratakis + WCZ + postnatal-ters) + K5c 5-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-170; çapraz-chunk iddia-no takibi (1576+; T390-kesitleri-ikinci-sayı-yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt-dosya (va170-cozum5-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (eklemli-trend) + Z2/Z4 (tekrar + karışım + doz) + Z5 (ikame-doğal-deney + PAF) ayrı ayaklarda; tek-spot-karışım nedensel-kanıt sayılmayacak.
- **Yanlış varsayımlar:** (a) ayrı-trend=eklemli-kanıt (joint-tavanı); (b) preprint=tekrar (preprint-tavanı); (c) kesitsel-OR=prospektif-risk (tasarım-tavanı); (d) tek-PFAS=karışım (karışım-tavanı). Ucuz alternatif: Stratakis-Fig3 + Choi-Fig1 + Wu-Tab5 önce okunur.
- **Revizyon:** K5c'ye ikame-makası + vücut-dilüsyonu-K7 eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | PFAS-trend-NHANES (hitCount-297; Botelho/Pan/Taucare) | eklemli (joint-0) |
| L2 | Yeni-nesil + 21-panel + BKMR + yaş (Burdeau/Ouidir/Choi/Wu/Lentz) | panel |
| L3 | CRD-prereg + Registered-Report + R1-tekrar (Brataatmaja/Bennett) | tekrar (0) |
| K5a | En-güçlü-pro (panel + PAF-tasarım) | aleyhte-çekirdek |
| K5b | Null (Stratakis-+0.00 + WCZ + postnatal-ters) | ayrım/tavan |
| K5c | 5-tavan (tek-spot + Fig-YOK + karışım + R1 + ters) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va170-cozum5-*.md` (6 dosya; 2 TASLAK + 1 tasarım). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: eklemli-YOK (hitCount-297; Botelho-%16-87 + Pan-4.5→1.4 + Taucare-yön; joint-0; Lin-TASLAK-sayılmadı); kayıt TASLAK → 1576-bağlamı.
- L2: yeni-nesil-panel (4+1-Fig; joint-0/4; GenX-boş; ikame-makası; agonist-paradoks + WQS-çelişki); kayıt: va170-cozum5-yeni-nesil.md → 1576.
- L3: prereg-tekrar-0 + R1-çözen-0 (Brataatmaja-preprint + Bennett-ayrı-sonlanım; Registered-Report-0/5); kayıt TASLAK → 1576-bağlamı.
- PAF-tasarım: üç-ayaklı-kapı (ekolojik-panel + NHANES-köprü + karışım-üçgeni; K9-borçlu); kayıt: va170-cozum5-atfedilebilir-risk.md → 1578.
- K5b: Stratakis-sıkı-sıfır (+0.00-[−0.01,+0.01]) + WCZ-null + postnatal-ters; kayıt: va170-cozum5-k5-null.md → 1577.
- K5c: 5-tavan → aleyhte-sütunlarda (kayıt: va170-cozum5-k5c-tavan.md → 1579).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro panel-kutbu joint-üretemiyor (4-Fig-ayrı + panel-karışık + GenX-boş); PAF-tasarımı-hesapsız (K9-borçlu).
- En-güçlü-tavan öldürücü-sınıf (sıkı-sıfır + WCZ + postnatal-ters + ikame-makası).
- Falsifikatör: ATEŞLENMEDİ (ara-kol). Killer-yok (prereg-0 + eklemli-0). → **VA-170 AJAR-SÜRER (panel-ayrı + null-öldürücü-sınıf; ÇÖZÜLMEDİ)** (1580). Revival: ön-kayıtlı-R1-çözen + eklemli-seri + GenX-paneli.

## 6. K13 SONCU

| Ö1 (eklemli-yok) | ✅ **TUTTU** | hitCount-297 + joint-0 |
| Ö2 (prereg-yok) | ✅ **TUTTU** | CRD-2-TASLAK + RR-0/5 |
| Ö3 (R1-çözen-yok) | ✅ **TUTTU-kısmi** | ikinci-derece-karıştı-ama-birincil-yok |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | sıkı-sıfır + makas |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 5-tavan |
| En çok yanlış çıkmasını beklediğim | Ö3 | Korku-gerçekleşmedi — ikinci-derece-birincil-sayılmadı |
| Kendi hatam | Yok-yönde | Prereg-taraması-temiz; TASLAK-oranı-korundu |

## 7. YENİ İDDİALAR (1576+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1576 | Yeni-nesil-panel-ayrı (4+1-Fig; joint-0/4; GenX-boş; ikame-makası) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1577 | Stratakis-sıkı-sıfır + WCZ-null + postnatal-ters (öldürücü-tavan) | D3/E1 | korele (null) | kanıtlı |
| 1578 | PAF-üç-ayaklı-tasarım-girdisi (panel + köprü + üçgen; K9-borçlu) | D0 | korele (tasarım) | belirsiz (tasarım) |
| 1579 | 5-tavan (tek-spot + Fig-YOK + karışım + R1 + ters) | D9 | korele (tavan) | kanıtlı (tavan) |
| 1580 | T399 ara-hüküm: VA-170 AJAR-SÜRER (panel-ayrı + null-sınıf) | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-170'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + T390 yeniden-okunmadı; T390-kesitleri-TEKRAR-YOK. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-399-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va170-cozum5-*.md` (6 yeni; 2 TASLAK + 1 tasarım) · `02_LITERATUR/iddia-defteri.md` (1576+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · omurga + T390 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** joint-0; preprint-tavanı; tek-spot; GenX-boşluğu; K9-borcu.
