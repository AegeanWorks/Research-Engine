# TUR 405: VA-157 — MCAS-ZAMAN-SERİSİ TURU (SERİ-0 + TANI-KRİTERİ + K5-TANI-ARTIŞI + 3-TAVAN; TIME-SERIES-KOLU-İLK)

`#VA-157` `#MCAS` `#time-series` `#tanı-kayması` `#K5`

**Tarih:** 2026-11-06
**Hedef:** VA-157 (MCAS zaman serisi; time-series kolu ilk turu): kesintisiz-MCAS-obezite-seri-avı + tanı-kriteri-tarihçesi + K5-tanı-artışı + 3-tavan. Birinci VA-157 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + tanı-kayması-tanımı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + tanı-sabit → GÜÇLENİR; farkındalık-açıklar → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. T241-omurgası yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı (yokluk-çıkarımı-tavanlı). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1604+ (disk-doğrulamalı: 1603 tekil, max 1603).
**Sıra-güvenliği:** max-id + VA-157-yeni-dosya-yokluğu (va157-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T405-satırı K0-T406-birleştirme-kuralıyla (T392-T404 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Seri-kriteri-1
- **Operasyonel tanım:** MCAS-etiketi + prevalans/insidans-serisi + obezite/BMI-eş-ölçümü (≥2 zaman-noktası Fig/Tab; klonal-mastositoz SAYILMAZ).
- **Ölçüm:** hitCount-23-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Tanı-kayması-1
- **Operasyonel tanım:** 2010-öneri → 2012-consensus-1 → 2019-20%+2 → 2020-consensus-2 → 2022-ECNM-AIM + kod-benimsenmesi (D89.40-2016) + doğrulama-oranı (%2/%4.4).

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-MCAS-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-23-taraması
### Ö2 — Tanı-kriteri-tarihçesi çıkar (2010→2022) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: tanı-artışı (D89.40-8-kat) + doğrulama-%2 · güven: yüksek (%75) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö4-yönü — Fenger-kesiti-pro-sanıyordum (tek-nokta-çıktı).
### Taban-oran tahmini: time-series-sınıfı (birinci); Ö4-kalibrasyonu %60 (T404'te infra-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + tanı-sabit → GÜÇLENİR; farkındalık-açıklar → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Aleman-serisi + Fenger-kesiti) + K5b tanı-artışı (D89.40-8-kat + %2 + kod-tarihçesi) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-157; çapraz-chunk iddia-no takibi (1604+; T241-ikinci-sayı-YOK; 942-943-taşınmadı).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va157-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (seri-varlığı) + Z2/Z4 (tanı + eşik) + Z5 (kod-doğal-deney + farkındalık) ayrı ayaklarda; kod-artışı insidans sayılmayacak.
- **Yanlış varsayımlar:** (a) kod-artışı=hastalık-artışı (benimsenme-tavanı); (b) kesit=seri (zaman-tavanı); (c) triptaz-tek-başına=tanı (kriter-tavanı); (d) klonal=MCAS (sınıf-tavanı). Ucuz alternatif: Aleman-Fig1 + Valent-Tab1 + Zaghmout-Tab1 önce okunur.
- **Revizyon:** K5c'ye MIMA/BMI-karıştırıcı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | MCAS × trend/prevalence/time-series × obesity/BMI (hitCount-23) | seri-avı (0) |
| L2 | Tanı-kriteri-tarihçesi (2010→2022; 5-PMC-tam-metin) | kriter (Fig) |
| L3 | Aleman-claims + Zaghmout + Buttgereit + ICD/Valent | K5-tanı-artışı |
| K5a | En-güçlü-pro (Aleman-serisi + Fenger-kesiti) | aleyhte-çekirdek |
| K5b | Tanı-artışı (D89.40-8-kat + %2/%4.4) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + kayma + komorbid) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va157-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-23; üç-kavramlı-seri-YOK; Aleman-obezite-tabakasız); kayıt TASLAK → 1604-bağlamı.
- L2: kriter-tarihçesi (2010→2012→2019→2020→2022 + D89.40-2016; 5-PMC-Fig); kayıt: va157-tani-kriter.md → 1605.
- L3: K5-tanı-artışı (D89.40-8-kat + doğrulama-%2/%4.4 + ICD-tarihçe); kayıt: va157-k5-tani-artisi.md → 1606.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va157-k5c-tavan.md → 1606-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro claims-serisi (3.5-kat) obezite-tabakasız + kod-benimsenmeli; Fenger-kesiti tek-nokta + MCAS-kohortu-değil.
- Tanı-artışı farkındalık-artefaktı (D89.40-NOS + %95.6-98-doğrulanmıyor + kod-2016-sonrası).
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK). → **VA-157 AÇIK-SÜRER (seri-YOK + tanı-kaymalı; KAPANMADI)** (1607). Revival: MCAS-BMI-kohortu + tanı-sabit-seri.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-23 + obezite-tabaka-0 |
| Ö2 (kriter-tarihçesi) | ✅ **TUTTU** | 5-PMC-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | kod≠insidans |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | D89.40-8-kat + %2 |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö4-yönü | Korku-gerçekleşmedi — Fenger-tek-nokta-kaldı |
| Kendi hatam | Yok-yönde | Seri-taraması-temiz; klonal-ayrımı-korundu |

## 7. YENİ İDDİALAR (1604+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1604 | Seri-0 (hitCount-23; üç-kavramlı-seri-YOK; Aleman-obezite-tabakasız) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1605 | Tanı-kriteri (2010→2022; D89.40-2016; doğrulama-%2/%4.4) | D9 | korele (tarihçe) | kanıtlı |
| 1606 | K5-tanı-artışı (D89.40-8-kat; NOS-benimsenme; komorbid-karışma) | D9/E4 | korele (artefakt) | kanıtlı |
| 1607 | T405 ara-hüküm: VA-157 AÇIK-SÜRER (seri-YOK + kaymalı) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-157'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); T241 yeniden-okunmadı; 942-943-taşınmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-405-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va157-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1604+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · T241 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** kod-benimsenmesi; tanı-kayması; klonal-ayrımı; ekolojik-tavan.
