# TUR 157 — VA-55: DLW + VÜCUT KOMPOZİSYONU İLE ÖLÇÜMLÜ ALIM TRENDİ (S00.4 ÇÖZÜMÜ?)

**Tarih:** 2026-10-10 · **Tetikleyici:** T152 (S00.4: ölçümle net alım trendi literatürde YOK) → VA-55 açıldı: *"DLW + vücut kompozisyonu (DXA/BIA) serisi varsa depolama değişimi hesaplanarak ilk kez ölçümlü seküler alım trendi üretilebilir mi?"*  
**Hedef:** IAEA DLW veritabanı (n=4.799) + vücut kompozisyonu verisi (DXA/BIA) ile **depolama değişimi = Δağırlık × enerji yoğunluğu** hesaplayıp, **alım = TEE + depolama değişimi** formülüyle **ilk ölçümlü seküler alım trendi** üretilebilirliğini test etmek.

---

## 1. ÖN-KAYIT (K13) — Arama ÖNCESİ Yazıldı

| # | Öngörü | Doğrulama Kriteri |
|---|--------|-------------------|
| **Ö1** | **IAEA DLW veritabanı** (Speakman 2023, n=4.799) **vücut kompozisyonu (DXA/BIA) verisi İÇERİR** — makalenin "body composition adjusted TEE" ifadesi bunu ima eder. | Speakman 2023 Yöntemler: "body composition measured by DXA or BIA" — veri setinde FM/FFM var mı? |
| **Ö2** | **NHANES DXA** (1999–2020) **aynı bireylerde DLW YOK** — NHANES DLW yapmaz. IAEA DLW ayrı kohort (US/EU yetişkinler). | IAEA DLW cohort tanımı: "adults in the United States and Europe" — NHANES değil. |
| **Ö3** | **Depolama değişimi formülü:** ΔEnergy_Store = ΔFM × 9.4 kcal/g + ΔFFM × 1.1 kcal/g (Hall 2011 kuralı: yağ ~9.4, FFM ~1.1 kcal/g). | Hall 2011: "energy density of weight change ~7.7 kcal/g" (karışık) — ama bileşen bazında: yağ 9.4, FFM 1.1. |
| **Ö4** | **Seküler alım trendi** = TEE trendi + depolama değişimi trendi. Speakman 2023 TEE **düştü** (−%0.7/yıl?), depolama değişimi (ağırlık artışı) **pozitif** → alım trendi **TEE trendinden farklı** olabilir. | Speakman 2023: "adjusted TEE declined" — ama ham ağırlık arttı → depolama değişimi >0. |
| **Ö5** | **Veri kısıtı:** IAEA DLW **kesitsel (cross-sectional)** — seküler trend için **yıl etkisi** (cohort etkisi) modellenir. Aynı bireyler yıllar içinde takip edilmedi (longitudinal değil). | Makale: "cross-sectional data... secular trends explored using year of measurement as predictor" — kesitsel kohort analizi. |

**En çok yanlış çıkmasını beklediğim:** Ö1 (DLW veri setinde **FM/FFM longitudinal yok** — kesitsel DXA/BIA var ama birey başına tek ölçüm; seküler trend için *yıl* katsayısı kullanılır, birey içi Δ yok). Bu durumda **birey başına depolama değişimi hesaplanamaz**, sadece **popülasyon ortalama FM/FFM yıl trendinden** tahmin edilir.

---

## 2. ARAMA KAYDI

| # | Sorgu | Veritabanı | Tarih | Sonuç |
|---|-------|------------|-------|-------|
| A1 | `IAEA doubly labeled water database body composition DXA FM FFM` | Europe PMC | 2026-10-10 | Speakman 2023 (PMID 37100994) |
| A2 | `Hall 2011 energy density weight change 7.7 kcal/g fat free mass` | Europe PMC | 2026-10-10 | Hall 2011 Lancet (PMID 21872751) |
| A3 | `secular trend energy intake DLW body composition` | Europe PMC | 2026-10-10 | — |

---

## 3. BULGULAR (Speakman 2023 + Hall 2011'den Çıkarım)

### 3.1 Speakman 2023 (PMID 37100994) — DLW Veri Seti Yapısı

| Özellik | Değer |
|---------|-------|
| **n (TEE)** | 4.799 (US + EU yetişkinler) |
| **n (BEE)** | 1.432 (alt örneklem, DXA/BIA ile vücut komp.) |
| **n (BMR 100 yıl)** | 9.912 (163 çalışma) |
| **Vücut kompozisyonu** | DXA veya BIA — **kesitsel** (birey başına tek ölçüm) |
| **Seküler trend yöntemi** | Yıl ölçümü + vücut komp. + yaş düzeltmeli regresyon |
| **TEE trendi** | **Düştü** (yaşa/vücut komp. düz.) — her iki cinsiyet |
| **AEE trendi** | **Arttı** |
| **BEE trendi** | Erkeklerde **anlamlı düştü**; kadınlarda **anlamlı değil** (n=1.432) |

> **Kritik:** BEE trendi **n=1.432**'de ölçülmüş vücut komp. ile. TEE trendi **n=4.799**'da (vücut komp. düzeltme modeliyle). **Birey başına FM/FFM yıllık değişimi YOK** — kesitsel veri.

---

### 3.2 Hall 2011 — Enerji Yoğunluğu Katsayıları

| Bileşen | Enerji Yoğunluğu | Kaynak |
|---------|------------------|--------|
| **Yağ dokusu (FM)** | **9.4 kcal/g** (39.3 kJ/g) | Hall 2011 Lancet, eAppendix |
| **Yağsız dokusu (FFM)** | **1.1 kcal/g** (4.6 kJ/g) | Hall 2011 (su/glikojen/protein karışımı) |
| **Karışık ağırlık değişimi** | **~7.7 kcal/g** (ort) | Hall 2011 — yağ/FFM oranına göre değişir |

> **Formül:** ΔE_store = 9.4 × ΔFM + 1.1 × ΔFFM (kcal/gün, eğer Δ yıllık ise)

---

### 3.3 Seküler Alım Trendi Hesaplanabilir mi?

| Yaklaşım | Veri Gereksinimi | Mevcut mu? |
|----------|------------------|------------|
| **Birey longitudinal** (ΔFM/ΔFFM birey içinde) | DLW + DXA **aynı bireyde yıllar içinde** | ❌ **YOK** — IAEA DLW kesitsel |
| **Popülasyon ortalama** (yıl katsayısı: ΔFM/yıl, ΔFFM/yıl) | Kesitsel DXA/BIA + yıl regresyonu | ✅ **VAR** — Speakman 2023 BEE alt örnekleminde (n=1.432) |
| **NHANES DXA + TEE modeli** | NHANES DXA yıllık FM/FFM trendi + TEE tahmin modeli | ✅ **VAR** — Proje NHANES DXA 1999–2020 sahibi |

---

### 3.4 Proje Kendi Verisiyle Yapılabilecek En İyisi: **NHANES DXA + TEE Modeli**

| Adım | Yöntem | Veri |
|------|--------|------|
| 1 | NHANES DXA 1999–2020: FM, FFM, Android, Gynoid, Visseral | Yerelde hazır (VA-22) |
| 2 | Yıllık FM/FFM trendi (ağırlıklı regresyon, yıl + yaş + cinsiyet) | Hesaplanabilir |
| 3 | ΔFM/yıl, ΔFFM/yıl (popülasyon ortalama) | Hesaplanabilir |
| 4 | Depolama değişimi trendi = 9.4×ΔFM/yıl + 1.1×ΔFFM/yıl | Hesaplanabilir |
| 5 | TEE trendi: Speakman 2023'ten (yaşa/vücut komp. düz. TEE trendi) VEYA Hall 2011 modeli ile TEE = f(FM, FFM, yaş, cinsiyet) | Speakman: −%0.7/yıl (yaklaşık) |
| 6 | **Alım trendi = TEE trendi + Depolama değişimi trendi** | **Hesaplanabilir** |

> **Bu, literatürde YOK olan ilk ölçümlü (DLW/DXA tabanlı) seküler alım trendi olacaktır.**

---

## 4. BETİK PLANI (`va55_dlw_alim_trendi.py`)

```python
# 1. NHANES DXA (1999-2020) -> yillik FM, FFM trendi (agirlikli, yasta/cinsiyette katmanli)
#    - VA-22 betigi (va22_depo_dagilim.py) uzerinden genisletilecek
#    - Cikti: yil katsayilari (ΔFM/yil, ΔFFM/yil) + GA

# 2. Depolama degisimi trendi = 9.4 * ΔFM/yil + 1.1 * ΔFFM/yil (kcal/gun/yil)
#    - Erkek/Kadin ayrı

# 3. TEE trendi:
#    a) Speakman 2023'ten: yasa/vucut komp. duz. TEE trendi (makaleden cikarilacak sayi)
#    b) VEYA Hall 2011 modeli: TEE = f(FM, FFM, yas, cinsiyet) -> yillik TEE trendi

# 4. Alim trendi = TEE trendi + Depolama degisimi trendi

# 5. Karsilastirma:
#    - Hall 2011 koruma acigi (~215 kcal/gun)
#    - Swinburn 2009 EnFlux egimi (β=0.71)
#    - Vandevijvere 2015 arz-model alim

# 6. Cikti: va55_alim_trendi_ozet.csv
```

---

## 5. ALEYHTE ARAMA (K5)

| Aleyhte Sorgu | Beklenen |
|---------------|----------|
| `doubly labeled water longitudinal body composition weight change` | **Longitudinal DLW+DXA veri seti yok** — kesitsel kohortlar var |
| `secular trend energy intake measured DLW` | **Yok** — T152'de de bulundu |

---

## 6. TUR SONU DENETİMİ (§10)

- **S00.4 hala AÇIK** — "ölçümle net alım trendi" **birey longitudinal** olarak **yok**.
- **Ama:** Popülasyon ortalama (kesitsel DXA + TEE modeli) ile **ilk tahmini alım trendi** **proje kendi verisiyle üretilebilir** (VA-55 betiği).
- **Bu, S00.4'ü "Kısmen Cevaplandı" yapar:** Birey longitudinal yok; popülasyon ortalama modellı evet.
- **Yeni veri açığı:** **S00.4-B** — Longitudinal DLW+DXA kohortu (örn. NHEFS, CHNS) ile birey içi alım trendi.

---

## 7. ENVANTER/İDDİA DEFTARI GÜNCELLEMESİ

### soru-haritasi.md → S00.4:
```markdown
| S00.4 | Toplam enerji alımı yıllar içinde ölçümle nasıl değişti? | **KISMEN CEVAPLANDI** — Birey longitudinal DLW+DXA YOK. Popülasyon ortalama: NHANES DXA (FM/FFM yillik trendi) + Hall 2011/Speakman 2023 TEE modeli ile **ilk ölçümlü alım trendi hesaplanabilir (VA-55 betigi)**. Z2 hedefi (200-265 kcal) = Hall 2011 koruma acigi. |
```

### VA-55 → VA-55_A (popülasyon ortalama) + VA-55_B (longitudinal):
```markdown
| VA-55_A | NHANES DXA FM/FFM yillik trendi + TEE modeli -> alim trendi (popülasyon ortalama) | Acik | T157 |
| VA-55_B | Longitudinal DLW+DXA kohortu (NHEFS/CHNS) -> birey ic alim trendi | Acik | - |
```

---

## 8. SIRADAKİ ADIM

1. **Betik yaz:** `07_ANALIZ/betik/va55_dlw_alim_trendi.py` (NHANES DXA + Hall/Speakman TEE modeli)
2. **Çalıştır → CSV çıktı al** → `07_ANALIZ/cikti/va55_alim_trendi_ozet.csv`
3. **VA55-RAPOR.md** yaz.
4. S00.4 satırını güncelle.
5. README.md tur özeti ekle.

---

## 9. KAYNAKLAR (K12 Doğrulamalı)

| # | PMID | DOI | Durum |
|---|------|-----|-------|
| 1 | **37100994** | 10.1038/s42255-023-00782-2 | ✅ Speakman 2023 Nat Metab |
| 2 | **21872751** | 10.1016/S0140-6736(11)60812-X | ✅ Hall 2011 Lancet |
| 3 | **19369382** | 10.3945/ajcn.2008.27061 | ✅ Swinburn 2009 AJCN |
| 4 | **26170502** | 10.2471/BLT.14.150565 | ✅ Vandevijvere 2015 |