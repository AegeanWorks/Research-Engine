# TUR 424: VA-182 — FTALAT-ZAMAN-SERİSİ TURU (SERİ-0 + METABOLİT-8 + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-YİRMİNCİ)

`#VA-182` `#ftalat` `#time-series` `#metabolit` `#NHANES`

**Tarih:** 2026-11-06
**Hedef:** VA-182 (ftalat zaman serisi; time-series kolu yirminci turu): kesintisiz-seri-avı + metabolit-8-heterojenitesi + K5-null + 3-tavan. Birinci VA-182 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + metabolit-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + metabolit-tutarlı-pozitif → GÜÇLENİR; heterojenite-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1680+ (disk-doğrulamalı: 1679 tekil, max 1679).
**Sıra-güvenliği:** max-id + VA-182-yeni-dosya-yokluğu (va182-*) yazım-ÖNCESİ diskten doğrulandı (T340–T423 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T424-satırı K0-T425-birleştirme-kuralıyla (T392-T423 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Ftalat-seri-kriteri-1
- **Operasyonel tanım:** Ftalat-metabolit + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; metabolit-tekil + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-82-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Metabolit-kuralı-1
- **Operasyonel tanım:** 8-metabolit-heterojenitesi (MEP/MBP/MiBP/MBzP/ΣDEHP/MCPP/MCOP/MCNP); Harley-pro + Buckley-null-ikilisi.
- **Ölçüm:** log2-iki-kat + BKMR/hiyerarşik-Bayes + tek-spot-tavanı.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-ftalat-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-82-taraması
### Ö2 — Metabolit-8-paneli çıkar (Harley + Buckley) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: heterojenite + tek-spot + ters-nedensellik · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — metabolit-tutarlı-çıkar (heterojen-çıktı).
### Taban-oran tahmini: time-series-sınıfı (yirminci); Ö4-kalibrasyonu %60 (T423'te açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + metabolit-tutarlı → GÜÇLENİR; heterojenite-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Harley + MEP/MBP-sinyali) + K5b null (Buckley-havuz + Buser-ters + Farneti-TASLAK) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-182; çapraz-chunk iddia-no takibi (1680+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va182-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (biyomonitoring-serisi) + Z2/Z4 (metabolit + karışım + tek-spot) + Z5 (seçim-doğal-deney + PAF) ayrı ayaklarda; tek-spot tekrarlı-sanılmayacak.
- **Yanlış varsayımlar:** (a) tek-spot=kronik-maruziyet (pencere-tavanı); (b) metabolit-tekil=karışım (karışım-tavanı); (c) kesit=dizi (zaman-tavanı); (d) preprint-kanıt=hüküm (TASLAK-tavanı). Ucuz alternatif: Harley-Tab4/5 + Buckley-Tab3/4 + Buser-Tab2 önce okunur.
- **Revizyon:** K5c'ye Farneti-preprint-borcu eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Ftalat × trend/NHANES × obesity (hitCount-82) | seri-avı (0) |
| L2 | Harley-CHAMACOS + Buckley-MountSinai + metabolit-8 | kohort (Fig) |
| L3 | Buckley-havuz-null + Buser-ters + Farneti-TASLAK | K5-null |
| K5a | En-güçlü-pro (Harley + MEP/MBP) | aleyhte-çekirdek |
| K5b | Null (havuz-null + ters-köprü) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + metabolit + ters) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va182-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-82; üç-kavramlı-seri-YOK; Zota/Oskar-trend-kilosuz + Hatch-tek-dönem); kayıt TASLAK → 1680-bağlamı.
- L2: metabolit-8 (n345/n180 + log2 + BKMR/Bayes; Harley-pro + Buckley-null-karışık); kayıt: va182-metabolit-kohort.md → 1681.
- L3: K5-null (Buckley-MCPP-β-−0.02-ns + ΣDEHP-null + Buser-ters-köprü); kayıt: va182-k5-null.md → 1682.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va182-k5c-tavan.md → 1682-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro metabolit-spesifik (MEP/MBP + DEHP-düşerken-miBP-artıyor) AMA tek-spot + kohort-karışık.
- En-güçlü-null havuz-null (β-sıfır-merkezli + OR-0.87) + ters-köprü (seyreltme/diyet/PVC).
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + metabolit-tutarlı-YOK). → **VA-182 AÇIK-SÜRER (heterojenite + seri-YOK; KAPANMADI)** (1683). Revival: tekrarlı-idrar + karışım-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-82 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | Harley + Buckley-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | null-havuz + ters-köprü |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — heterojen-çıktı |
| Kendi hatam | Ö2-iyimserdim | Metabolit-tutarlılığı-bekledim; heterojenite-korundu |

## 7. YENİ İDDİALAR (1680+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1680 | Seri-0 (hitCount-82; üç-kavramlı-seri-YOK; Zota-trend-kilosuz) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1681 | Metabolit-8 (n345/n180; Harley-pro + Buckley-karışık) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1682 | K5-null (MCPP-β-−0.02-ns + ΣDEHP-null + Buser-ters) | D3/E1 | korele (null) | kanıtlı |
| 1683 | T424 ara-hüküm: VA-182 AÇIK-SÜRER (heterojen + seri-YOK) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-182'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-424-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va182-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1680+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** tek-spot-pencere-tavanı; metabolit-karışım-tavanı; preprint-borcu; ters-nedensellik-açığı.
