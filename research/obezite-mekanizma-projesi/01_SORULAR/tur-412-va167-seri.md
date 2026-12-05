# TUR 412: VA-167 — ENERJİ-ARZI-ZAMAN-SERİSİ TURU (SERİ-0 + FAO/PORSİYON + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-SEKİZİNCİ)

`#VA-167` `#enerji-arzı` `#time-series` `#porsiyon` `#FAO`

**Tarih:** 2026-11-06
**Hedef:** VA-167 (enerji-arzı/porsiyon zaman serisi; time-series kolu sekizinci turu): kesintisiz-seri-avı + FAO-trendi + porsiyon-RCT + K5-null + 3-tavan. Birinci VA-167 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + kayıp-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + doz-yanıt → GÜÇLENİR; ters-yön-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. T288-omurgası yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1632+ (disk-doğrulamalı: 1631 tekil, max 1631).
**Sıra-güvenliği:** max-id + VA-167-yeni-dosya-yokluğu (va167-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T412-satırı K0-T413-birleştirme-kuralıyla (T392-T411 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Arz-seri-kriteri-1
- **Operasyonel tanım:** Enerji-arzı/porsiyon + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; FAO-tekil + porsiyon-RCT-ayrı).
- **Ölçüm:** hitCount-1485-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Kayıp-kuralı-1
- **Operasyonel tanım:** Brüt-vs-net-kayıp-düzeltmesi (1249-kcal-kayıp; tabak-israfı-düşülmemiş) + ev-dışı-pay-kanalı.
- **Ölçüm:** EIB/LAFA-hücreleri + Budhathoki-kantil-null.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-arz-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-1485-taraması
### Ö2 — Arz-trendi + porsiyon-RCT çıkar (Vandevijvere + Rolls) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: Avustralya-ters-yön + ev-dışı-null + 8/69-uyumsuzluk · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — arz-serisi-obezite-eş-ölçer (ayrı-çıkar).
### Taban-oran tahmini: time-series-sınıfı (sekizinci); Ö4-kalibrasyonu %60 (T411'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + doz-yanıt → GÜÇLENİR; ters-yön-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Vandevijvere-56/69 + Rolls-RCT) + K5b null (Avustralya-ters + ev-dışı-null + 8/69) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-167; çapraz-chunk iddia-no takibi (1632+; T288-ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va167-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (arz-serisi) + Z2/Z4 (porsiyon + doz) + Z5 (kayıp-doğal-muhasebe + ev-dışı) ayrı ayaklarda; brüt-arz net-alım sayılmayacak.
- **Yanlış varsayımlar:** (a) FAO-arz=alım (kayıp-tavanı); (b) porsiyon-RCT=popülasyon-trendi (ölçek-tavanı); (c) Avustralya-şeker=tüm-arz (kalem-tavanı); (d) ev-dışı-pay=kanal (köprü-tavanı). Ucuz alternatif: Vandevijvere-Fig1 + Barclay-Fig2 + Rolls-Fig1 önce okunur.
- **Revizyon:** K5c'ye ithal-işlenmiş-kör-noktası eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Arz/porsiyon × trend/time-series × obesity (hitCount-1485) | seri-avı (0) |
| L2 | Vandevijvere-69-ülke + Rolls-porsiyon + kayıp-muhasebesi | arz-porsiyon (Fig) |
| L3 | Avustralya-ters + ev-dışı-null + 8/69-uyumsuz | K5-null |
| K5a | En-güçlü-pro (56/69 + porsiyon-RCT) | aleyhte-çekirdek |
| K5b | Null (ters-yön + üst-kuyruk-null) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + kayıp + kanal) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va167-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-1485; üç-kavramlı-seri-YOK; Young-Nestle-paralel + T288-kolları-ayrı); kayıt TASLAK → 1632-bağlamı.
- L2: arz-porsiyon (Vandevijvere-56/69-HIC + Rolls-+423/+161 + kayıp-1249-kcal); kayıt: va167-fao-porsiyon.md → 1633.
- L3: K5-null (Avustralya-−%23∥3x + ev-dışı-üst-kuyruk-ns + 8/69-uyumsuz); kayıt: va167-k5-null.md → 1634.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va167-k5c-tavan.md → 1634-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro arz-ilişkisi (56/69 + porsiyon-deneysel) AMA brüt-vs-net-kayıp-ayrışmaz + ekolojik-kanıt-değil.
- En-güçlü-null ters-yön (şeker-düşerken-obezite-3x) + kanal-null + azınlık-uyumsuzluğu.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + net-alım-serisi-YOK). → **VA-167 AÇIK-SÜRER (arz-VAR + eş-seri-YOK; KAPANMADI)** (1635). Revival: net-alım-serisi + kayıp-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-1485 + eş-seri-0 |
| Ö2 (arz-pro) | ✅ **TUTTU** | Vandevijvere + Rolls-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | ters-yön + kanal-null |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — arz-serisi-eş-ölçmedi |
| Kendi hatam | Ö2-iyimserdim | Arz-trendini-eş-seri-sandım; kayıp-ayrımı-korundu |

## 7. YENİ İDDİALAR (1632+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1632 | Seri-0 (hitCount-1485; üç-kavramlı-seri-YOK; Young-paralel) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1633 | Arz-porsiyon (Vandevijvere-56/69 + Rolls-+423/+161 + kayıp-1249) | D9/D1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1634 | K5-null (Avustralya-ters + ev-dışı-ns + 8/69-uyumsuz) | D9/E4 | korele (null/tavan) | kanıtlı |
| 1635 | T412 ara-hüküm: VA-167 AÇIK-SÜRER (arz + eş-seri-YOK) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-167'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); T288 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-412-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va167-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1632+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · T288 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** brüt/net-kayıp-ayrımı; ekolojik-kanıt-tavanı; tek-kalem-ters-yön; kanal-köprü-tavanı.
