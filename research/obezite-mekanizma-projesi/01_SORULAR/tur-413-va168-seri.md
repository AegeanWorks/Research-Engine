# TUR 413: VA-168 — ÖĞÜN-SIKLIĞI-ZAMAN-SERİSİ TURU (SERİ-0 + DUNFORD-TREND + ZOE-NULL + 3-TAVAN; TIME-SERIES-KOLU-DOKUZUNCU)

`#VA-168` `#öğün-sıklığı` `#time-series` `#atıştırma` `#zamanlama`

**Tarih:** 2026-11-06
**Hedef:** VA-168 (öğün-sıklığı/atıştırma zaman serisi; time-series kolu dokuzuncu turu): kesintisiz-seri-avı + Dunford-trendi + ZOE-null + 3-tavan. Birinci VA-168 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + tanım-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + doz-yanıt → GÜÇLENİR; tanım-oynar-null-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1636+ (disk-doğrulamalı: 1627 tekil, max 1627).
**Sıra-güvenliği:** max-id + VA-168-yeni-dosya-yokluğu (va168-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T413-satırı K0-T414-birleştirme-kuralıyla (T392-T412 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Öğün-seri-kriteri-1
- **Operasyonel tanım:** Öğün-sıklığı/atıştırma + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; maruziyet-tekil + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-54-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Tanım-kuralı-1
- **Operasyonel tanım:** Öğün-tanım-bandının (±1.0–1.35/gün) sıklık-null'unu taşıması; yük KALİTE + ZAMANLAMA + ENERJİ'dedir.
- **Ölçüm:** 4-tanımlı-null (Cowan) + Suppl-null (ZOE) + öz-tanım-band.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-öğün-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-54-taraması
### Ö2 — Atıştırma-trendi çıkar (Dunford-35-yıl) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: sıklık-null + tanım-band + zamanlama-karışması · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — trend-serisi-eş-ölçer (ayrı-çıkar).
### Taban-oran tahmini: time-series-sınıfı (dokuzuncu); Ö4-kalibrasyonu %60 (T412'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + doz-yanıt → GÜÇLENİR; tanım-null-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Dunford-trendi + NH-Black-+384) + K5b null (ZOE + Cowan + O'Connor + El-Alam) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-168; çapraz-chunk iddia-no takibi (1636+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va168-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (atıştırma-trendi) + Z2/Z4 (sıklık + tanım + zaman) + Z5 (öz-tanım-doğal-karışma + FDR) ayrı ayaklarda; sıklık-tek-başına taşıyıcı sayılmayacak.
- **Yanlış varsayımlar:** (a) sıklık=alıcı (kalite-tavanı); (b) trend-seri=eş-seri (eş-ölçüm-tavanı); (c) öz-tanım=araştırmacı-kural (tanım-tavanı); (d) kesitsel-ters-yön=nedensel (tasarım-tavanı). Ucuz alternatif: Dunford-Fig1 + Berry-Suppl-Tab3 + Cowan-Tab4 önce okunur.
- **Revizyon:** K5c'ye Muntean-V5-borcu eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Öğün/atıştırma × trend/time-series × obesity (hitCount-54) | seri-avı (0) |
| L2 | Dunford-35-yıl + NH-Black-+384 + Ritchie/Kant | zamanlama-trend (Fig) |
| L3 | ZOE + Cowan + O'Connor + El-Alam-null | K5-null |
| K5a | En-güçlü-pro (trend + artan-enerji) | aleyhte-çekirdek |
| K5b | Null (4-tanımlı-null + Suppl-null) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + tanım + zamanlama) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va168-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-54; üç-kavramlı-seri-YOK; Kant-maruziyet-tekil); kayıt TASLAK → 1636-bağlamı.
- L2: Dunford-trendi (n74.291; 35-yıl; NH-Black-+384-kcal; Ritchie/Kant-karşılaştırma); kayıt: va168-zamanlama-kohort.md → 1637.
- L3: K5-null (ZOE-Suppl-null + Cowan-4-tanımlı-null + O'Connor-tam-null + El-Alam-η²-0.003); kayıt: va168-k5-null.md → 1638.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va168-k5c-tavan.md → 1638-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro atıştırma-enerji-artışı (NH-Black-+384) AMA obezite-eş-ölçümü-YOK; sıklık-küçük-artış + miktar-taşıyıcı.
- En-güçlü-null tanım-ötesi-null (4-tanım + Suppl + öz-tanım-band-2-kat); yük KALİTE/ZAMANLAMA/ENERJİ'de.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + sıklık-pozitif-YOK). → **VA-168 AÇIK-SÜRER (trend-VAR + sıklık-NULL; KAPANMADI)** (1639). Revival: eş-ölçümlü-seri + tanım-sabit-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-54 + eş-seri-0 |
| Ö2 (trend-çıktı) | ✅ **TUTTU** | Dunford-35-yıl-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | üçlü-null + tanım-band |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — eş-ölçüm-ayrıştı |
| Kendi hatam | Ö2-iyimserdim | Trend-seriyi-eş-seri-sandım; tanım-ayrımı-korundu |

## 7. YENİ İDDİALAR (1636+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1636 | Seri-0 (hitCount-54; üç-kavramlı-seri-YOK; Kant-tekil) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1637 | Dunford-trendi (n74.291; 35-yıl; NH-Black-+384) | D9/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1638 | K5-null (ZOE-Suppl-null + Cowan-4-null + O'Connor-tam-null) | D3/E1 | korele (null) | kanıtlı |
| 1639 | T413 ara-hüküm: VA-168 AÇIK-SÜRER (trend + sıklık-null) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-168'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-413-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va168-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1636+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** öz-tanım/araştırmacı-kural-ayrımı; kesitsel-ters-yön; FDR-kırılganlığı; tanım-band-oynaması.
