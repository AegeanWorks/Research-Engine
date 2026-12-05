# TUR 411: VA-166 — MİKROBİYOTA-ZAMAN-SERİSİ TURU (SERİ-0 + RINOTT-TRANSFER + YU-NULL + 3-TAVAN; TIME-SERIES-KOLU-YEDİNCİ)

`#VA-166` `#mikrobiyota` `#time-series` `#FMT` `#transfer`

**Tarih:** 2026-11-06
**Hedef:** VA-166 (mikrobiyota zaman serisi; time-series kolu yedinci turu): kesintisiz-seri-avı + Rinott-otolog-FMT + Yu-FMT-TRIM-null + 3-tavan. Birinci VA-166 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + transfer-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + transfer-pozitif → GÜÇLENİR; transfer-null-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1628+ (disk-doğrulamalı: 1627 tekil, max 1627).
**Sıra-güvenliği:** max-id + VA-166-yeni-dosya-yokluğu (va166-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T411-satırı K0-T412-birleştirme-kuralıyla (T392-T410 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Mikrobiyota-seri-kriteri-1
- **Operasyonel tanım:** Dışkı-kompozisyon + BMI/obezite-eş-serisi (≥2 zaman-noktası Fig/Tab; popülasyon-paydalı; tek-zamanlı + müdahale-kohortu-ayrı).
- **Ölçüm:** hitCount-659-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Transfer-kuralı-1
- **Operasyonel tanım:** Engraftman-VAR + klinik-null ayrışması (Yu-TRIM: donör-suşu-kalıcı + kilo/HOMA-null); Rinott-koşullu-pozitif (yeşil-koşullu).
- **Ölçüm:** Tab-2-null + S1-Shannon + Mantel-NS vs engraftman-oranı.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-mikrobiyota-eş-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-659-taraması
### Ö2 — Kompozisyon-transfer-paneli çıkar (Rinott + Yu) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: Shannon-null + transfer-başarısızlığı + Sze-cüce · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — Rinott-koşulsuz-pozitif-çıkar (yeşil-koşullu-çıktı).
### Taban-oran tahmini: time-series-sınıfı (yedinci); Ö4-kalibrasyonu %60 (T410'da açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + transfer-pozitif → GÜÇLENİR; transfer-null-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Rinott-yeşil-koşullu + Zhang-trajek) + K5b null (Yu-TRIM + Sze + Zhang-sham) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-166; çapraz-chunk iddia-no takibi (1628+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va166-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (kompozisyon-serisi) + Z2/Z4 (transfer + doz) + Z5 (FMT-doğal-deney + sham) ayrı ayaklarda; engraftman klinik-kanıt sayılmayacak.
- **Yanlış varsayımlar:** (a) engraftman=klinik-etki (ayrışma-tavanı); (b) yeşil-koşullu=koşulsuz (koşul-tavanı); (c) kesit=dizi (zaman-tavanı); (d) Sze-sinyal=sürücü (cüzam-tavanı). Ucuz alternatif: Rinott-Fig1 + Yu-Tab2 + Sze-Fig önce okunur.
- **Revizyon:** K5c'ye 2-ay/6-ay-dışlama-kondisyonlama eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Mikrobiyota × trend/longitudinal × obesity (hitCount-659) | seri-avı (0) |
| L2 | Rinott-aFMT + Zhang-trajek + SHIP-kesit | kompozisyon-transfer (Fig) |
| L3 | Yu-TRIM + Sze + Zhang-sham + FMT-meta | K5-null |
| K5a | En-güçlü-pro (yeşil-koşullu + trajek) | aleyhte-çekirdek |
| K5b | Null (TRIM-null + Sze-cüce + sham-null) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + kompozisyon + köprü) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va166-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-659; üç-kavramlı-seri-YOK; Zhang-tek-zamanlı + müdahale-kohortları-kriter-dışı); kayıt TASLAK → 1628-bağlamı.
- L2: Rinott-transfer (n90; yeşil-koşullu-pozitif; koşulsuz-null; polifenol-gradıyanlı); kayıt: va166-kompozisyon-transfer.md → 1629.
- L3: K5-null (Yu-HOMA-−0.02-ns + kilo-+0.2-ns + klemp-%9-ns + Shannon-YOK + Mantel-NS; engraftman-VAR); kayıt: va166-k5-null.md → 1630.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va166-k5c-tavan.md → 1630-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro koşullu-kutup (yeşil-Akdeniz-koşullu + fare-validasyonu) AMA koşulsuz-null + diyet-konfounderi.
- En-güçlü-null engraftman-klinik-ayrışması (donör-suşu-kalıcı + fenotip-null) + Sze-cüce-sinyal + sham-null.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + transfer-pozitif-YOK). → **VA-166 AÇIK-SÜRER (transfer-koşullu + engraftman-ayrışmalı; KAPANMADI)** (1631). Revival: koşulsuz-transfer + kompozisyon-serisi.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-659 + eş-seri-0 |
| Ö2 (transfer-paneli) | ✅ **TUTTU** | Rinott + Yu-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Shannon-null + engraftman-ayrışması |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — yeşil-koşullu-çıktı |
| Kendi hatam | Ö2-iyimserdim | Koşulsuz-transfer-bekledim; koşul-ayrımı-korundu |

## 7. YENİ İDDİALAR (1628+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1628 | Seri-0 (hitCount-659; üç-kavramlı-seri-YOK; Zhang-kriter-dışı) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1629 | Rinott-transfer (n90; yeşil-koşullu-pozitif; koşulsuz-null) | D2/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1630 | Yu-null (HOMA-−0.02-ns; kilo-+0.2-ns; engraftman-VAR-klinik-YOK) | D2/E1 | korele (null/ayrışma) | kanıtlı |
| 1631 | T411 ara-hüküm: VA-166 AÇIK-SÜRER (transfer-koşullu + ayrışma) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-166'ya betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-411-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va166-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1628+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** engraftman/klinik-ayrışması; yeşil-koşul-tavanı; diyet-konfounderi; kesit-tavanı.
