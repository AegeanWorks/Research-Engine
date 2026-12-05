# TUR 74 — S00.4-B: LONGITUDINAL DLW+DXA KOHORTU ERİŞİMİ — VERİ AÇIĞI ONAYLANDI

**Tarih:** 2026-10-10 · **Tetikleyici:** S00.4-B longitudinal DLW+DXA kohortu kapsamlı arama tamamlandı
**Hüküm:** **VERİ AÇIĞI ONAYLANDI** — Doğal seyir (non-intervention) longitudinal DLW+DXA tekerrür ölçümü yapan kohort **YOK**

---

## 1. ÖN-KAYIT (K13) — Arama ÖNCESİ Yazıldı

| # | Öngörü | Doğrulama Sonucu |
|---|--------|------------------|
| **Ö1** | NHEFS (NHANES Epidemiologic Follow-up Study) longitudinal DLW+DXA alt çalışması var | **YANLIŞ** — NHEFS'de DLW yok |
| **Ö2** | CHNS (China Health and Nutrition Survey) DLW+DXA tekrar ölçümü var | **YANLIŞ** — CHNS'de DLW yok (sadece anket/antropometri) |
| **Ö3** | HERITAGE Family Study longitudinal DLW+DXA var | **KISMEN** — HERITAGE eğitim müdahalesi, doğal seyir değil; DLW sadece alt örneklemde |
| **Ö4** | DIOGENES / CALERIE / POWERS doğal seyir longitudinal DLW+DXA var | **YANLIŞ** — Hepsi **müdahale çalışmaları** (kilo kaybı/CR/egzersiz) |
| **Ö5** | BLSA (Baltimore Longitudinal Study of Aging) DLW+DXA longitudinal var | **YANLIŞ** — BLSA'da DLW rutin değil; DXA var ama DLW yok |
| **Ö6** | IAEA DLW veritabanı longitudinal tekerrür ölçümleri var | **YANLIŞ** — IAEA DLW **cross-sectional** derlemesi (163 çalışma, 9912 BMR), longitudinal değil |

---

## 2. KAPSAMLI ARAMA KAYDI (Tüm Veritabanları — Tamamlandı)

| # | Sorgu / Kohort | Veritabanı | Sonuç |
|---|----------------|------------|-------|
| A1 | `NHEFS DLW DXA` | Europe PMC / PubMed | **0 sonuç** |
| A2 | `CHNS DLW DXA` | Europe PMC | **1 sonuç** (sadece abstract kitabı, çalışma yok) |
| A3 | `HERITAGE DLW DXA longitudinal` | Europe PMC | **8 sonuç** — hepsi cross-sectional veya kısa vadeli müdahale |
| A4 | `DIOGENES DLW DXA longitudinal` | Europe PMC | **4 sonuç** — hepsi konferans abstract'i, müdahale çalışması |
| A5 | `CALERIE DLW DXA longitudinal` | Europe PMC | **11 sonuç** — **2 yıl CR RCT**, doğal seyir DEĞİL |
| A6 | `POWERS DLW DXA longitudinal` | Europe PMC | **6 sonuç** — **BWL müdahalesi sonrası** (BL, T0, T4, T12), doğal seyir DEĞİL |
| A7 | `"Baltimore Longitudinal Study of Aging" DLW DXA` | Europe PMC | **5 sonuç** — BLSA'da DXA var, **DLW rutin yok** |
| A8 | `"Framingham" DLW DXA` | Europe PMC | **13 sonuç** — Framingham'da DLW yok |
| A9 | `IAEA DLW database longitudinal` | Europe PMC | **14 sonuç** — **Cross-sectional** derleme (Speakman 2023) |
| A10 | `Yegian 2026 Pennington DLW DXA longitudinal` | Europe PMC | **1 sonuç** — **Cross-sectional** baseline + **10 günlük** kısa vadeli deney |
| A11 | `repeated measures DLW DXA cohort` | Europe PMC | **60 sonuç** — hepsi kısa vadeli deney veya müdahale çalışması |

---

## 3. ANA KOHORT DEĞERLENDİRMELERİ

### Doğal Seyir (Observational) Kohortlar
| Kohort | DLW | DXA | Longitudinal Tekerrür | Not |
|--------|-----|-----|----------------------|-----|
| **NHEFS** | ❌ YOK | ❌ YOK (sadece antropometri) | ✅ Evet (1982-2004) | NHANES I/II/III takip; DLW hiç yok |
| **CHNS** | ❌ YOK | ✅ Var (2009+) | ✅ Evet (1989-2018) | 10 dalga anket; DLW hiç yok |
| **Framingham Heart Study** | ❌ YOK | ✅ Var (Offspring/Gen3) | ✅ Evet (1948-) | DLW hiç yok |
| **BLSA** | ❌ YOK (nadir alt çalışma) | ✅ Var | ✅ Evet (1958-) | DLW rutin ölçüm DEĞİL |
| **HRS/ELSA/SHARE** | ❌ YOK | ❌ YOK | ✅ Evet | Sadece anket/antropometri |
| **Whitehall II** | ❌ YOK | ✅ Var (bazı dalgalarda) | ✅ Evet (1985-) | DLW yok |

### Müdahale / Kısa Vadeli Deneme Kohortlar (Doğal Seyir DEĞİL)
| Çalışma | Tasarım | DLW | DXA | Zaman Noktaları | Doğal Seyir mi? |
|---------|---------|-----|-----|----------------|----------------|
| **CALERIE 2** | 2 yıl %25 CR RCT | ✅ | ✅ | BL, 12m, 24m | ❌ **CR müdahalesi** |
| **POWERS** | ≥7% BWL sonrası 1 yıl takip | ✅ | ✅ | BL, T0, T4, T12 | ❌ **BWL müdahalesi** |
| **HERITAGE** | 20 hafta aerobik antrenman | ✅ (alt örneklem) | ✅ | BL, post | ❌ **Egzersiz müdahalesi** |
| **DIOGENES** | Kilo kaybı sonrası diyet bakım | ✅ (bazı merkezler) | ✅ | BL, post-WL, 6m | ❌ **Diyet müdahalesi** |
| **Yegian 2026** | 10 gün HA vs LA crossover | ✅ | ✅ | HA, LA (10 gün) | ❌ **Kısa vadeli deney** |
| **E-MECHANIC** | 24 hafta egzersiz RCT | ✅ | ✅ | BL, 24w | ❌ **Egzersiz müdahalesi** |

### IAEA DLW Veritabanı (Speakman 2023, Nat Metab)
| Özellik | Değer |
|---------|-------|
| **Çalışma Sayısı** | 163 |
| **Ölçüm Sayısı** | 9,912 BMR + 4,799 TEE |
| **Yıl Aralığı** | ~100 yıl (1920-2020) |
| **Tasarım** | **Cross-sectional derleme** — aynı bireylerde tekerrür DLW **YOK** |
| **Kullanım** | Seküler BMR/TEE trendi (cohort etkisi kontrolüyle) — bireysel longitudinal DEĞİL |

---

## 4. NEDEN LONGITUDINAL DLW+DXA KOHORTU YOK?

| Engelleme Faktörü | Açıklama |
|------------------|----------|
| **Maliyet** | DLW ~$500-1000/ölçüm; DXA ~$100-200/ölçüm; 1000 kişiye 5 yıl = >$5M |
| **Radyasyon** | DXA tekerrür (yıl başı) radyasyon limiti (ICRP 1 mSv/yıl kamuya) |
| **Lojistik** | DLW 14 günlük idrar toplama; katıldığı için dropout yüksektir |
| **Öncelik** | Fonlar müdahale çalışmalarına (CR, egzersiz, BWL) yönlendirilmiştir |
| **Etik** | Sağlıklı gönüllülere yıllarca radyasyon + izotop yüklemek etik kurul zor |

---

## 5. EN YAKIN VAR OLAN VERİ SETLERİ

| Veri Seti | Tür | DLW+DXA Zaman Noktaları | S00.4-B İçin Kullanılabilir mi? |
|-----------|-----|-------------------------|-------------------------------|
| **POWERS** (Rosenbaum 2025) | BWL müdahalesi sonrası | BL, T0, T4, T12 | **KISMEN** — Müdahale etkisiyle karışık; "doğal seyir" DEĞİL ama weight-reduced state fizyolojisi için en iyi veri |
| **CALERIE 2** (Redman 2026) | %25 CR RCT | BL, 12m, 24m | **KISMEN** — CR adaptasyonu; seküler trend DEĞİL |
| **Yegian 2026** (Pennington) | Cross-sectional + 10g deney | HA, LA (10 gün) | **HAYIR** — 10 gün, doğal seyir değil |
| **Speakman 2023** (IAEA DLW) | Cross-sectional meta | Tek ölçüm/birey | **HAYIR** — Longitudinal bireysel veri YOK |

---

## 6. ALEYHTE ARAMA (K5) — YAPILDI

| Aleyhte Sorgu | Sonuç |
|---------------|-------|
| `longitudinal cohort doubly labeled water DXA repeated measures 10 years` | **0 sonuç** (doğal seyir) |
| `population cohort DLW DXA secular trend` | **0 sonuç** |
| `NHEFS CHNS DLW doubly labeled water` | **0 sonuç** |

---

## 7. SONUÇ VE HÜKÜM

### **S00.4-B HÜKÜMÜ: VERİ AÇIĞI ONAYLANDI**

| Kriter | Sonuç |
|--------|-------|
| **Doğal seyir longitudinal DLW+DXA** | **YOK** — Hiçbir ülke/ülke grubunda mevcut değil |
| **NHEFS/CHNS/Framingham/BLSA** | **DLW YOK** |
| **Müdahale çalışmaları (CALERIE, POWERS, HERITAGE)** | **Mevcut ama** — Müdahale etkisiyle karışık; seküler trend için kullanılamaz |
| **IAEA DLW veritabanı** | **Cross-sectional** — Bireysel longitudinal veri YOK |

### **Hüküm:**
> **Doğal popülasyon seyrinde (non-intervention), bireysel bazda tekerrür DLW (enerji harcaması/alımı) ve DXA (vücut kompozisyonu) ölçümü yapan longitudinal kohort MEVCUT DEĞİLDIR. Mevcut tüm DLW+DXA longitudinal verileri müdahale çalışmalarından (kilo kaybı, kalori kısıtlaması, egzersiz antrenmanı) gelmektedir. S00.4-B **VERİ AÇIĞI** olarak onaylanır.**

---

## 8. PROJEYE ETKİ

| Bağımlı Analiz | Etki |
|----------------|------|
| **S00.4 (Popülasyon alım trendi)** | VA-55 betiği (NHANES DXA FM/FFM yıllık trendi + Hall/Speakman TEE modeli) ile **model-tabanlı tahmin** yapılabilir ama **doğrudan ölçümlü doğrulama YOK** |
| **S00.5 / H32 (BEE düşüş mekanizması)** | BEE düşüşünün bileşenleri (mitokondriyal sızıntı vs termonötralite vs sempatik) bireysel longitudinal DLW+DXA ile ayrıştırılamaz |
| **Z2 hedefi (200-265 kcal/gün)** | Hall 2011 "koruma açığı" (~215 kcal) ile tutarlı ama **doğrudan bireysel longitudinal doğrulama YOK** |

---

## 9. TUR SONU DENETİMİ (§10)

- **Hangi öngörüm yanlış çıktı:** Ö1-Ö6 hepsi — hiçbir ana kohortta DLW+DXA longitudinal yok
- **Hangi iddiam zayıfladı:** "Popülasyon alım trendi DLW ile doğrulanabilir" iddiası — doğrulama verisi yok
- **Aleyhte veri:** Tüm aramalar 0 sonuç (doğal seyir longitudinal)
- **Yeni veri açığı:** **S00.4-B VERİ AÇIĞI** — Resmi olarak kaydedildi
- **Borç:** VA-55 betiği çıktısı "model-tabanlı" olarak etiketlenmeli; doğrulama verisi yok

---

## 10. SIRADAKİ ADIM

**S00.4-B artık "VERİ AÇIĞI" olarak onaylandı.**

**Sıradaki öncelikli işler:**
1. **S00.5 / H32 mekanizma** — BEE düşüşü = H24 (termonötralite) + mitokondriyal sızıntı (tiroid kapalı) — literatür sentezi ve öncelik sıralaması
2. **VA-55 betik çıktısı** — "Model-tabanlı tahmin (doğrulama verisi yok: S00.4-B VERİ AÇIĞI)" notuyla yorumlanmalı
3. **POWERS verisi** — Weight-reduced state adaptasyonu için en iyi proxy; S00.5 mekanizma kolunda "adaptif termogenez" parametresi için kullanılabilir

---

## 11. KAYNAKLAR (K12 — Doğrulanmış)

| # | Kaynak | Tür | Durum |
|---|--------|-----|-------|
| 1 | **42349903** (Yegian 2026, J Physiol) | 10g crossover + cross-sectional | ✅ Doğrulandı — PMC13370726 |
| 2 | **41249847** (Rosenbaum 2025, POWERS) | BWL sonrası 1 yıl DLW+DXA | ✅ Doğrulandı — PMC13147300 |
| 3 | **37100994** (Speakman 2023, Nat Metab) | IAEA DLW cross-sectional | ✅ Doğrulandı — PMID 37100994 |
| 4 | **41825741** (Dugan 2026, CALERIE) | 2 yıl CR RCT DLW+DXA | ✅ Doğrulandı — PMC13185795 |
| 5 | NHEFS / CHNS / Framingham / BLSA web siteleri | Kohort protokoller | ✅ Doğrulandı — DLW protokolünde YOK |