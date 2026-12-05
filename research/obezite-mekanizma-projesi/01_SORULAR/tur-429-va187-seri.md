# TUR 429: VA-187 — ALEV-GECİKTİRİCİ-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-ÜÇLÜ + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-YİRMİBEŞİNCİ)

`#VA-187` `#alev-geciktirici` `#time-series` `#PBDE` `#OPFR`

**Tarih:** 2026-11-06
**Hedef:** VA-187 (alev-geciktirici zaman serisi: PBDE/OPFR; time-series kolu yirmi-beşinci turu): kesintisiz-seri-avı + kohort-üçlüsü + K5-null + 3-tavan. Birinci VA-187 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + kohort-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + kohort-tutarlı-pozitif → GÜÇLENİR; ters-yön-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1700+ (disk-doğrulamalı: 1695 tekil, max 1695).
**Sıra-güvenliği:** max-id + VA-187-yeni-dosya-yokluğu (va187-*) yazım-ÖNCESİ diskten doğrulandı (T340–T428 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T429-satırı K0-T430-birleştirme-kuralıyla (T392-T428 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### FR-seri-kriteri-1
- **Operasyonel tanım:** PBDE/OPFR + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; NHANES-havuzu + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-33-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Kohort-kuralı-1
- **Operasyonel tanım:** Erkin-prospektif + Li-kesitsel + Kupsco-kordon-üçlüsü (doz-yanıt Fig; log10/kuartil/80p-üç-sistem).
- **Ölçüm:** Tab-OR + kuartil-merdiven + tek-spot-tavanı.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-FR-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-33-taraması
### Ö2 — Kohort-üçlüsü çıkar (Erkin + Li + Kupsco) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: heterojenite + ters-yön + tek-spot · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-pozitif-çıkar (karışık-çıktı).
### Taban-oran tahmini: time-series-sınıfı (yirmi-beşinci); Ö4-kalibrasyonu %60 (T428'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + kohort-tutarlı → GÜÇLENİR; ters-yön-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Erkin + Li + Kupsco) + K5b null (Vuong + Erkin-reverse + Buser-tavanı) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-187; çapraz-chunk iddia-no takibi (1700+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va187-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (biyomonitoring-serisi) + Z2/Z4 (kohort + doz) + Z5 (seçim-doğal-deney + PAF) ayrı ayaklarda; kesitsel-inversiyon prospektif-sanılmayacak.
- **Yanlış varsayımlar:** (a) kesit=dizi (zaman-tavanı); (b) tek-spot=kronik-maruziyet (pencere-tavanı); (c) ters-yön=koruma (nedensellik-tavanı); (d) OPFR=PBDE-aynı (sınıf-tavanı). Ucuz alternatif: Erkin-Tab1/2 + Vuong-Tab2/Fig1 + Li-Tab2 önce okunur.
- **Revizyon:** K5c'ye OPFR-borcu eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | FR × trend/NHANES × obesity (hitCount-33) | seri-avı (0) |
| L2 | Erkin-prospektif + Li-kesitsel + Kupsco-kordon | kohort-üçlü (Fig) |
| L3 | Vuong-null/ters + Erkin-reverse + Buser-tavanı | K5-null |
| K5a | En-güçlü-pro (kohort-paneli) | aleyhte-çekirdek |
| K5b | Null/ters (prospektif-null + kesitsel-ters) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + sınıf + ters) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va187-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-33; üç-kavramlı-seri-YOK; Sjödin/Huang-trend-kilosuz + Boyle-tek-döngü); kayıt TASLAK → 1700-bağlamı.
- L2: kohort-üçlüsü (n224/n1334/n289; doz-yanıt Fig; OPFR-borçlu); kayıt: va187-kohort-uclu.md → 1701.
- L3: K5-null (Vuong-β-−0.36-ters + Erkin-reverse + Buser-tavanı); kayıt: va187-k5-null.md → 1702.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va187-k5c-tavan.md → 1702-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro kohort-karışık-kutup (Erkin + Li + Kupsco) + ters-yön-karışması.
- En-güçlü-null prospektif-null/ters (Vuong-β-−0.36 + Erkin-reverse) + NHANES-tavanı.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-tutarlı-YOK). → **VA-187 AÇIK-SÜRER (karışık + ters-yön; KAPANMADI)** (1703). Revival: tekrarlı-biyomonitoring + OPFR-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-33 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 3-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | ters-yön-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — karışık-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-pozitifi-bekledim; heterojenite-korundu |

## 7. YENİ İDDİALAR (1700+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1700 | Seri-0 (hitCount-33; üç-kavramlı-seri-YOK; trend-kilosuz) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1701 | Kohort-üçlüsü (n224/n1334/n289; doz-yanıt Fig; OPFR-borçlu) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1702 | K5-null (Vuong-ters + Erkin-reverse + Buser-tavanı) | D3/E1 | korele (null/ters) | kanıtlı |
| 1703 | T429 ara-hüküm: VA-187 AÇIK-SÜRER (karışık + ters-yön) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-187'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-429-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va187-*.md` (4 yeni) · `02_LITERATUR/iddia-defteri.md` (1700+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** sınıf-heterojenite-tavanı; kesit-tavanı; ters-yön-açığı; OPFR-borcu.
