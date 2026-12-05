# TUR 410: VA-165 — MATERNAL-OBEZİTE-ZAMAN-SERİSİ TURU (SERİ-0 + SİBLİNG-PATERNAL + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-ALTINCI)

`#VA-165` `#maternal` `#time-series` `#sibling` `#paternal`

**Tarih:** 2026-11-06
**Hedef:** VA-165 (maternal-obezite/GDM zaman serisi; time-series kolu altıncı turu): kesintisiz-seri-avı + sibling-paternal-paneli + K5-null + 3-tavan. Birinci VA-165 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + paternal-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + sibling-pozitif → GÜÇLENİR; paternal-simetri-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. T327-omurgası yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1624+ (disk-doğrulamalı: 1623 tekil, max 1623).
**Sıra-güvenliği:** max-id + VA-165-yeni-dosya-yokluğu (va165-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T410-satırı K0-T411-birleştirme-kuralıyla (T392-T409 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Maternal-seri-kriteri-1
- **Operasyonel tanım:** Maternal-obezite/GDM + yavru-obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; maternal-tekil + Toskana-tekil-ayrı).
- **Ölçüm:** hitCount-1408-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Paternal-kuralı-1
- **Operasyonel tanım:** Paternal-BMI-negatif-kontrol + sibling-içi + MR-triangülasyonu (Bond/Lawlor/Richmond/Nguyen; maternal-simetri-sönümü).
- **Ölçüm:** Fig2A/P_dif + MR-pooled-null + GRS-ayrışması.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-maternal-eş-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-1408-taraması
### Ö2 — Sibling-paternal-paneli çıkar (6-kaynak) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: paternal-simetri + MR-null + interpregnancy-null · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — Bond-maternal-baskın-çıkar (paternal-simetri-çıktı).
### Taban-oran tahmini: time-series-sınıfı (altıncı); Ö4-kalibrasyonu %60 (T409'da açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + sibling-pozitif → GÜÇLENİR; paternal-simetri-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Maslin-kardeş + Dieguez-GRS) + K5b null (paternal-simetri + MR-null + interpregnancy-null) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-165; çapraz-chunk iddia-no takibi (1624+; T327-ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va165-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (maternal-trendi) + Z2/Z4 (sibling + paternal + doz) + Z5 (MR-doğal-deney + GRS) ayrı ayaklarda; maternal-pozitif paternal-ile-birlikte-okunacak.
- **Yanlış varsayımlar:** (a) maternal-pozitif=intrauterin (paternal-tavanı); (b) GDM-artışı=insidans (tanı-tavanı); (c) kesit=dizi (zaman-tavanı); (d) preprint-trend=kayıt (erişim-tavanı). Ucuz alternatif: Maslin-Tab2 + Bond-Fig2 + Nguyen-Fig3 önce okunur.
- **Revizyon:** K5c'ye PPR-preprint-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Maternal-obezite/GDM × trend × offspring-obezite (hitCount-1408) | seri-avı (0) |
| L2 | Bond/Lawlor/Richmond/Nguyen/Maslin/Dieguez-paneli | sibling-paternal (Fig) |
| L3 | Maslin-interpregnancy + GDM-tanı + 3-tavan | K5-null |
| K5a | En-güçlü-pro (Maslin-kardeş + Dieguez-GRS) | aleyhte-çekirdek |
| K5b | Null (paternal-simetri + MR-null + interpregnancy-null) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + gebelik-kilo + GDM-kayması) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va165-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-1408; üç-kavramlı-seri-YOK; PRAMS/Toskana/Faroe-tekil); kayıt TASLAK → 1624-bağlamı.
- L2: sibling-paternal-panel-6 (Bond-paternal-simetri + Lawlor-IV + Richmond/Nguyen-MR-null + Maslin + Dieguez); kayıt: va165-sibling-paternal.md → 1625.
- L3: K5-null (Maslin-interpregnancy-aOR-1.01-ns + GWG-ayırt + kardeş-merdiven); kayıt: va165-k5-null.md → 1626.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va165-k5c-tavan.md → 1626-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro kardeş-merdiveni (aOR-7.20) AMA interpregnancy-null + paternal-simetri + MR-null → ailesel-konfounder.
- GDM-tanı-kayması (IADPSG-era + sens-0.46) geriye-seriyi-kapatır; Toskana-makrozomi-TERS.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + sibling-pozitif-YOK). → **VA-165 AÇIK-SÜRER (eş-seri-YOK + paternal-simetri; KAPANMADI)** (1627). Revival: tanı-sabit-seri + sibling-pozitif.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-1408 + eş-seri-0 |
| Ö2 (panel-6) | ✅ **TUTTU** | Fig-düzeyinde-6/6 |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | simetri + MR-null |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — paternal-simetri-çıktı |
| Kendi hatam | Ö2-iyimserdim | Maternal-baskını-abarttım; negatif-kontrol-korundu |

## 7. YENİ İDDİALAR (1624+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1624 | Seri-0 (hitCount-1408; üç-kavramlı-seri-YOK; PRAMS/Toskana-tekil) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1625 | Sibling-paternal-6 (paternal-simetri + MR-null + interpregnancy-null) | D4/D5 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1626 | K5-null (Maslin-aOR-1.01-ns; GWG-ayrımı; kardeş-merdiven) | D3/E1 | korele (null) | kanıtlı |
| 1627 | T410 ara-hüküm: VA-165 AÇIK-SÜRER (seri-YOK + simetri) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-165'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); T327 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-410-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va165-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1624+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · T327 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** paternal-simetri-karışması; GDM-tanı-kayması; preprint-trend-tavanı; kardeş-LGA-merdiveni.
