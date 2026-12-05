# POWERS VERİ SETİ ERİŞİM TALEP PROTOKOLÜ
# Adaptif Termogenez Parametre Tahmini İçin Ham Veri Erişimi

**Tarih:** 2026-10-10
**Hazırlayan:** Obesity Mechanism Project
**Hedef:** POWERS Consortium (Rosenbaum, Leibel, Gallagher, Allison, Speakman, vb.)

---

## 1. PROJE BAĞLAMI VE GEREKSİNİM

### 1.1 Neden POWERS Verisi?
POWERS (Physiology Of the WEight Reduced State) çalışması, ≥%7 kilo kaybı sonrası 1 yıl takip eden, n=205 hedefli, DLW+DXA+REE+AEE+MCME+Leptin+T3+TSH+EI (DLW+DXA) ölçümleri yapan tek prospektif, çok merkezi, ham veri setidir.

**H32 Mekanizma Modeli İçin Gerekli Parametreler:**
| Parametre | POWERS Ölçümü | H32 Bağlantısı |
|-----------|---------------|----------------|
| **REE residual / FFM kaybı** | BL, T0, T4, T12 | Mitokondriyal verimlilik (proton kaçağı) bileşeni |
| **NREE/AEE residual** | PA düzeltilmiş | Sempatik ton / MCME bileşeni |
| **MCME (10/25/50 W)** | BL, T0, T4, T12 | Mitokondriyal verimlilik / kas ekonomisi |
| **Leptin / T3 / TSH** | BL, T0, T4, T12 | Hormonal mediatör payları (tiroid kolu kapalı) |
| **EI (DLW+DXA)** | T0-T12 entegrasyonu | Koruma açığı (Hall 2011) kalibrasyonu |
| **Grip strength** | BL, T0, T4, T12 | Kas kalitesi / sempatik ton |

### 1.2 Mevcut Literatürdeki Boşluk
- Speakman 2023 (IAEA DLW): Cross-sectional, seküler trend
- Rosenbaum 2005/2008: n=14-17, kısa süreli, leptin replacement
- Fothergill 2016: n=14, "Biggest Loser", 6 yıl takip ama müdahale aşırı
- **POWERS:** n=205, prospektif, ≥%7 WL, 1 yıl takip, PA kontrolü, DLW+DXA+REE+MCME — **tek uygun veri seti**

---

## 2. TALEP EDİLEN VERİ SETİ

### 2.1 Temel Veri Seti (De-identified, Participant-level)
| Değişken Grubu | Değişkenler | Zaman Noktaları |
|--------------|-------------|-----------------|
| **Demografi** | Age, Sex, Race, Baseline BMI, Baseline FM%, Baseline FFM | BL |
| **Antropometri** | Weight, FM (DXA), FFM (DXA), Waist Circumference | BL, T0, T4, T12 |
| **Enerji Harcaması** | TEE (DLW), REE (IC), NREE, AEE, TEF | BL, T0, T4, T12 |
| **REE Bileşenleri** | REE measured, REE predicted (Mifflin), REE residual | BL, T0, T4, T12 |
| **Aktivite** | AEE (DLW-REE-TEF), PA (accelerometry), PAL | BL, T0, T4, T12 |
| **MCME** | 10W, 25W, 50W, 75W efficiency | BL, T0, T4, T12 |
| **Kas Gücü** | Grip strength (dom/non-dom) | BL, T0, T4, T12 |
| **Hormonlar** | Leptin, TSH, FT3, FT4, Insulin, Glucose | BL, T0, T4, T12 |
| **Alım** | EI (DLW+DXA), 24h recall (x4) | BL, T0, T4, T12 |
| **Kilo Değişimi** | Weight change T0→T4, T4→T12, T0→T12 | T0, T4, T12 |
| **Site** | CUIMC vs DTP | All |

### 2.2 Türetilmiş Değişkenler (Hesaplanacak)
| Değişken | Formül |
|----------|--------|
| **Adaptive Thermogenesis (AT)** | REE_residual = REE_measured - REE_predicted(FFM, FM, Age, Sex) |
| **AT_T0** | AT at T0 (vs BL prediction) |
| **AT_T4** | AT at T4 (vs T0 prediction) |
| **AT_T12** | AT at T12 (vs T4 prediction) |
| **REE_residual_per_kg_FFM_loss** | AT_T0 / (FFM_BL - FFM_T0) |
| **NREE_residual** | NREE_measured - NREE_predicted(FFM, FM, PA) |
| **MCME_change** | MCME_T0 - MCME_BL, MCME_T4 - MCME_T0 |
| **Leptin_change** | Leptin_T0 - Leptin_BL, Leptin_T4 - Leptin_T0 |
| **T3_change** | FT3_T0 - FT3_BL, FT3_T4 - FT3_T0 |
| **EI_residual** | EI_measured - EI_predicted(BL) |
| **Weight_Regain_T12** | Weight_T12 - Weight_T0 |

---

## 3. ANALİZ PLANI (H32 Mekanizma Parametre Tahmini)

### 3.1 Bileşen Ayrışımı Modeli
```
Total Adaptive Thermogenesis (T0) = 
    β1 × (Mitokondriyal Proton Kaçağı ↓) +
    β2 × (Sempatik/MCME) +
    β3 × (Hormonal: Leptin/T3) +
    β4 × (Organ Kompozisyon) +
    ε
```

**Tahmin Edilecek Parametreler:**
| Parametre | Beklenen Aralık | Yöntem |
|-----------|-----------------|--------|
| **Mitokondriyal payı (β1)** | %20-40 | REE_residual / kg_FFM_loss vs MCME correlation |
| **Sempatik/MCME payı (β2)** | <10% | NREE_residual vs PA-adjusted MCME |
| **Hormonal payı (β3)** | ~0% (tiroid kapalı) | Leptin/T3 mediation analysis |
| **Organ payı (β4)** | %0-10 | FFM composition change vs REE residual |

### 3.2 İstatistiksel Modeller
```r
# Model 1: Total AT decomposition
lm(AT_T0 ~ MCME_change + Leptin_change + T3_change + FFM_loss + FM_loss + Site)

# Model 2: REE residual per kg FFM loss
lm(REE_residual_per_kg_FFM ~ MCME_T0 + Leptin_T0 + T3_T0 + Age + Sex)

# Model 3: Mediation analysis
mediate(Leptin_change -> MCME_change -> AT_T0)
mediate(T3_change -> AT_T0)

# Model 4: Weight regain prediction
lm(Weight_Regain_T12 ~ AT_T0 + AT_T4 + EI_T4 + MCME_T4 + Leptin_T4)
```

---

## 4. VERİ PAYLAŞIM PROTOKOLÜ

### 4.1 Gerekli Onaylar
- [ ] **IRB Amendment** (Columbia University / Drexel / Pitt DCC)
- [ ] **DCC Approval** (Steven Belle, DCC Principal Investigator)
- [ ] **POWERS Steering Committee** Approval (Rosenbaum, Leibel, Gallagher, Allison)
- [ ] **NIH/NIDDK Program Officer** Notification (Maren Laughlin)
- [ ] **Data Use Agreement (DUA)** Execution

### 4.2 Veri Formatı ve Teslim
| Format | Detay |
|--------|-------|
| **Format** | CSV + SAS/Stata/R data files + Data Dictionary |
| **Teslim Yolu** | Secure file transfer (NIH BOX / SFTP) |
| **Anonimizasyon** | Participant ID hash, Site maskeli, Date shifted |
| **Eksik Veri Raporu** | Missingness pattern per variable per timepoint |
| **Kalite Kontrol** | Range checks, Outlier flags, Consistency flags |

### 4.3 Zaman Çizelgesi
| Aşama | Süre |
|-------|------|
| IRB/DCC Onayı | 4-6 hafta |
| DUA İmzalanması | 2 hafta |
| Veri Hazırlığı (DCC) | 2-3 hafta |
| Veri Teslimi | 1 hafta |
| Kalite Kontrol (Alıcı) | 1 hafta |
| **Toplam** | **10-14 hafta** |

---

## 5. İLETİŞİM BİLGİLERİ VE YETKİLİLER

### 5.1 Ana İletişim Noktaları
| Rol | Kişi | Kurum | E-posta |
|-----|------|-------|---------|
| **PI (CUIMC)** | Rudolph Leibel | Columbia | rll2@cumc.columbia.edu |
| **PI (CUIMC)** | Michael Rosenbaum | Columbia | mr2001@cumc.columbia.edu |
| **PI (DTP)** | Susan B. Roberts | Tufts/Dartmouth | susan.roberts@tufts.edu |
| **PI (DTP)** | Kelly C. Allison | Penn | kca@pennmedicine.upenn.edu |
| **DCC PI** | Steven Belle | Pittsburgh | belle@edc.pitt.edu |
| **DCC Co-PI** | Wendy King | Pittsburgh | wking@edc.pitt.edu |
| **NIH Program Officer** | Maren Laughlin | NIDDK | laughlinm@niddk.nih.gov |

### 5.2 Proje İletişim (Bizim Taraf)
| Rol | Kişi | E-posta |
|-----|------|---------|
| **Lead Analyst** | [Proje Lideri] | [email] |
| **Biostatistician** | [İstatistikçi] | [email] |
| **Data Manager** | [Veri Yöneticisi] | [email] |

---

## 5. RESMİ BAŞVURU METNİ (E-posta Taslağı)

**Konu:** POWERS Study Data Access Request — Adaptive Thermogenesis Component Decomposition Analysis (H32 Mechanism)

**Kime:** Dr. Rudolph Leibel, Dr. Michael Rosenbaum, Dr. Susan B. Roberts, Dr. Kelly C. Allison, Dr. Steven Belle, Dr. Maren Laughlin

**CC:** Dr. Dympna Gallagher, Dr. John Speakman, Dr. Sai Krupa Das

---

**Sayın Dr. Leibel, Dr. Rosenbaum, Dr. Roberts, Dr. Allison, Dr. Belle, Dr. Laughlin,**

POWERS konsorsiyumuna saygılarımla; "Physiology Of the WEight Reduced State" (POWERS) çalışmasının ham verisine erişim talebinde bulunmaktayız.

**Proje:** "Obesity Mechanism Project" — Obezite epidemisinin 1980'den itibaren sürücü mekanizmalarını Z1-Z7 kriterleriyle nicelleştirmeyi amaçlayan sistematik bir araştırma programı.

**Spesifik Hedef:** H32 mekanizması ("Bazal metabolik hızın düşmesi") alt bileşenlerinin (Mitokondriyal proton kaçağı, H24 Termonötralite, Sempatik/MCME, Organ kompozisyon) POWERS verisiyle nicel ayrışımı.

**Neden POWERS?** Literatürdeki tek prospektif, ≥%7 WL sonrası 1 yıllık, n≈205, DLW+DXA+REE+AEE+MCME+Leptin/T3+EI (DLW+DXA) ölçümleri yapan, PA-kontrollü, weight-reduced state adaptif termogenezini bileşenlerine ayırabilecek tek veri seti.

**Taleplerimiz:**
1. De-identified participant-level dataset (CSV/SAS/R formatında)
2. Variables: Demographics, Anthropometry (DXA), Energy Expenditure (DLW, IC, MCME), Hormones (Leptin, TSH, FT3, FT4), Intake (DLW+DXA, 24h recall), PA (Accelerometry), MCME (10/25/50/75W), Grip Strength, Weight change (BL, T0, T4, T12)
3. Data Dictionary + Missing Data Report + Quality Control Flags
4. De-identified, Site-masked, Date-shifted format (CSV + R/SAS + Data Dictionary)

**Analiz Planı:** H32 mekanizması bileşen ayrışımı (Mitokondriyal proton kaçağı vs H24 vs Sempatik/MCME vs Organ kompozisyon) — POWERS longitudinal verisiyle REE residual/FFM loss vs MCME, Leptin/T3 mediation, Weight regain prediction modelleri.

**Gerekli Onaylar:** IRB Amendment (Columbia/Pitt), DCC Approval (Belle/King), POWERS Steering Committee, NIDDK Program Officer (Laughlin), DUA.

**Zaman Çizelgesi:** IRB/DCC onayı (4-6 hafta) → DUA (2 hafta) → Veri hazırlığı (2-3 hafta) → Teslim (1 hafta) → Toplam ~10-14 hafta.

**Veri Güvenliği:** De-identified, Site-masked, Date-shifted, Secure transfer (NIH BOX/SFTP), DUA kapsamında.

Detaylı analiz planı, değişken listesi ve DUA taslağı ektedir. Görüşme talebinde bulunmaktayız.

Saygılarımla,

**[İsim, Unvan, Kurum]**
[E-posta] | [Telefon]
**Obesity Mechanism Project**
Z1-Z7 Kriterleriyle Obezite Mekanizma Nicelleştirme Programı

**Ekler:**
1. Detaylı Analiz Planı ve Değişken Listesi (PDF)
2. Değişken Listesi ve Veri Sözlüğü Şablonu (Excel)
3. DUA Taslağı (Word)
3. IRB Amendment Özeti (PDF)

---

## 6. TAKİP PLANI

| Hafta | Eylem | Sorumlu |
|-------|-------|---------|
| 1 | Resmi e-posta gönderimi (Yukarıdaki taslak) | Lead Analyst |
| 2 | Takip e-postası (Cevap yoksa) | Lead Analyst |
| 3-4 | IRB Amendment hazırlığı (Columbia/Pitt) | IRB Coordinator |
| 4-6 | DCC Onayı ve DUA İmzalanması | DCC PI / Legal |
| 6-8 | Veri Hazırlığı (DCC) | DCC Data Manager |
| 8-9 | Veri Teslimi ve Kalite Kontrol | Data Manager / Biostatistician |
| 10-12 | Analiz Başlangıcı | Biostatistician / Lead Analyst |

---

## 7. RİSK YÖNETİMİ

| Risk | Olasılık | Etki | Azaltıcı Tedbir |
|------|----------|------|-----------------|
| IRB reddi | Düşük | Yüksek | Columbia/Pitt IRB'leri POWERS için onaylı protokollere sahip |
| DCC reddi | Orta | Yüksek | Steering Committee desteği (Rosenbaum/Leibel) önceden alınmalı |
| Veri kalitesi düşük | Düşük | Orta | DCC QC protokolleri zaten mevcut |
| Eksik veri çok | Orta | Orta | Missing data pattern analizi planlı |
| Site farkı (CUIMC vs DTP) | Yüksek | Orta | Site covariate olarak modele dahil edilecek |

---

**Belge Versiyonu:** 1.0
**Tarih:** 2026-10-10
**Hazırlayan:** Obesity Mechanism Project
**Sınıflandırma:** İç Kullanım — Resmi Başvuru Öncesi Taslak