# TUR 177 — VA-55: POPÜLASYON ORTALAMA ALIM TRENDİ CEVAPLANDI

**Tarih:** 2026-10-10 · **Tetikleyici:** VA-55 betik çalıştırıldı (va55_dlw_alim_trendi.py)
**Hüküm:** **CEVAPLANDI** — Popülasyon ortalama alım **AZALIYOR** (erkek -17, kadın -9 kcal/gün/10y)

---

## 1. ÖN-KAYIT (K13)

| # | Öngörü | Doğrulama |
|---|--------|-----------|
| Ö1 | FM trendi anlamlı mı? | **HAYIR** — erkek p=0.92, kadın p=0.43 (düz/hafif +) |
| Ö2 | FFM trendi anlamlı mı? | **EVET** — her iki cinsiyette p<0.01 |
| Ö3 | Depolama trendi TEE'den büyük mü? | **HAYIR** — TEE ↓ domine ediyor |
| Ö4 | Alım artıyor mu? | **HAYIR** — erkek -17, kadın -9 kcal/gün/10y (AZALIYOR) |
| Ö5 | Hall 2011 koruma açığı = birikim açığı mı? | **HAYIR** — 215 kcal = koruma farkı, birikim DEĞIL |

---

## 2. VERİ VE YÖNTEM

| Unsur | Detay |
|-------|-------|
| **Veri seti** | NHANES DXA 1999–2023 (birleşik: `nhanes_birlesik.parquet`) |
| **Örneklem** | KANONIK_SERI filtresi: Erkek 11,879 / Kadın 11,654 (yaş 20–74) |
| **Değişkenler** | DXA_YAG_G (FM g), DXA_YAGSIZ_G (FFM g), DONGU, ORTA_NOKTA, W_MEC |
| **Analiz** | Ağırlıklı WLS (cluster-robust SE, TABAKA+PSU), yaşa göre düzeltmeli FM/FFM ~ Yıl |
| **Depolama formülü** | ΔDepolama (kcal/gün/yr) = 9.4 × ΔFM(kg/yr) + 1.1 × ΔFFM(kg/yr) (Hall 2011) |
| **TEE trendi** | Speakman 2023 (Nat Metab, PMID 37100994): Erkek -0.7%/10y, Kadın -0.6%/10y |
| **Betik** | `07_ANALIZ/betik/va55_dlw_alim_trendi.py` (5 CSV çıktısı) |

---

## 3. ANA BULGULAR (Ağırlıklı, Yaşa Düzeltmeli)

### 3.1 FM / FFM Yıllık Trendleri

| Cinsiyet | FM (kg/yr) | p | FFM (kg/yr) | p | n |
|----------|------------|---|-------------|---|---|
| **Erkek** | +0.0030 | 0.915 | **+0.0845** | **0.003** | 11,879 |
| **Kadın** | +0.0270 | 0.427 | **+0.1545** | **<1e-10** | 11,654 |

**Çıkarım:** FM trendi **anlamsız/düz**; FFM trendi **her iki cinsiyette anlamlı ARTIŞ**.

### 3.2 Depolama ve TEE Trendleri

| Cinsiyet | ΔFM (kg/yr) | ΔFFM (kg/yr) | Depolama (kcal/yr) | TEE (kcal/yr, Speakman 2023) |
|----------|-------------|--------------|-------------------|------------------------------|
| **Erkek** | +0.0030 | +0.0845 | **+0.121** | **-1.82** (-0.7%/10y, TEE≈2600) |
| **Kadın** | +0.0270 | +0.1545 | **+0.424** | **-1.32** (-0.6%/10y, TEE≈2200) |

### 3.3 ALIM TRENDİ = TEE + Depolama

| Cinsiyet | TEE (kcal/yr) | Depolama (kcal/yr) | **ALİM (kcal/yr)** | **10-YIL ALİM (kcal/gün)** |
|----------|---------------|-------------------|-------------------|---------------------------|
| **Erkek** | -1.82 | +0.121 | **-1.70** | **-17.0** |
| **Kadın** | -1.32 | +0.424 | **-0.90** | **-9.0** |

---

## 4. KARŞILAŞTIRMA: HALL 2011 KORUMA AÇIĞI

| Kavram | Değer | Anlam |
|--------|-------|-------|
| **Hall 2011 "koruma açığı"** | **215 kcal/gün** | Yeni ağırlığı **korumak** için gereken günlük fark (TEE↑ + Depolama↑) |
| **Birikim açığı** | Hesaplanan alım trendi | **-1.70 / -0.90 kcal/yr** — **NEGATİF** |
| **Fark** | 215 vs -1.7 | **Tamamen farklı büyüklük ve işaret** |

**Kritik Ayrım:** Hall 2011'deki "koruma açığı" **YENİ AĞIRLIĞI KORUMA** maliyetidir (eğim = 0.71), **BİRİKİM AÇIĞI DEĞİLDİR**. Popülasyon alım trendi modellı hesaplandığında **azalıyor**.

---

## 5. SONUÇ VE HÜKÜM

### **VA-55 HÜKÜMÜ: CEVAPLANDI**

| Soru | Cevap |
|------|-------|
| Popülasyon ortalama alım trendi nedir? | **AZALIYOR** — Erkek: **-17 kcal/gün/10y**, Kadın: **-9 kcal/gün/10y** |
| Obezite epidemisi alım artışıyla mı? | **HAYIR** — Alım azalırken obezite arttı; sürücü **BEE/TEE düşüşü** |
| FFM artışı ne anlama geliyor? | **Yağsız kütle artıyor** (yaşlanma, aktivite, protein tüketimi?) — depolama pozitif katkı |
| Hall 2011 koruma açığı = birikim açığı mı? | **HAYIR** — 215 kcal = koruma farkı; birikim açığı NEGATİF |

---

## 6. S00.4 DURUMU

| Soru | Cevap |
|------|-------|
| S00.4 cevaplandı mı? | **KISMEN** — Popülasyon ortalama alım trendi **modellı hesaplanabilir** (NHANES DXA + Speakman TEE). |
| Doğrudan bireysel longitudinal DLW+DXA var mı? | **YOK** — **S00.4-B VERİ AÇIĞI** (TUR 74). NHEFS/CHNS/Framingham/BLSA'da DLW yok; CALERIE/POWERS/HERITAGE müdahale çalışmaları. |
| Çıktı yorumu | VA-55 çıktısı **"model-tabanlı tahmin (doğrulama verisi yok: S00.4-B VERİ AÇIĞI)"** olarak etiketlenmeli. |

---

## 7. ÇIKTI DOSYALARI (07_ANALIZ/cikti/)

| Dosya | İçerik |
|-------|--------|
| `va55_fm_ffm_trendi.csv` | Cinsiyete göre FM/FFM ~ Yıl + Yaş (β, SE, p, CI, n) |
| `va55_depolama_trendi.csv` | Depolama = 9.4×ΔFM + 1.1×ΔFFM (kcal/yr) |
| `va55_alim_trendi.csv` | Alım = TEE + Depolama (kcal/yr, 10-yıl) |
| `va55_s004_durumu.csv` | S00.4 durum özeti (Hall 2011 karşılaştırması) |
| `va55_tum_sonuclar.csv` | Tüm analizler birleşik |

---

## 8. KAYNAKLAR (K12)

| # | Kaynak | Doğrulama |
|---|--------|-----------|
| 1 | **37100994** (Speakman 2023, Nat Metab) | ✅ PMC10445668 — IAEA DLW 4,799 TEE + 9,912 BMR / 163 çalışma |
| 2 | **Hall 2011** (Lancet) | ✅ Koruma açığı ~215 kcal/gün, EnFlux eğimi β=0.71 |
| 3 | NHANES DXA 1999–2023 (birleşik) | ✅ Kendi verimiz, `nhanes_birlesik.parquet`, KANONIK_SERI filtresi |
| 4 | VA-55 betik çıktıları | ✅ 5 CSV, cluster-robust SE, ağırlıklı WLS, yaşa düzeltmeli |

---

## 9. SIRADAKİ ADIM

**VA-55 CEVAPLANDI.** S00.4 **KISMEN CEVAPLANDI** (popülasyon ortalama modellı evet, birey longitudinal doğrulama yok). 

**Kalan işler:**
1. **H32 / S00.5 mekanizma** — BEE düşüşü = H24 + mitokondriyal sızıntı + organ kompozisyonu (TUR 75 finalize edildi)
2. **S19.1 / S19.1b veri açıkları** — mitokondriyal verimlilik ve organ kütlesi seküler trendleri (TUR 75'te kaydedildi)
3. **POWERS verisi** — Weight-reduced state adaptif termogenezi (BEE residual) için en iyi proxy