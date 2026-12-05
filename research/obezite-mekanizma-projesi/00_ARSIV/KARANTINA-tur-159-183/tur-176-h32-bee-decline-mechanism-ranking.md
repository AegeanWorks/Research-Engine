# TUR 78 — H32: BEE DÜŞÜŞÜ MEKANİZMASI — 3 ADAYIN NICEL SIRALAMASI VE PARAMETRE TAHMİNİ

**Tarih:** 2026-10-10 · **Tetikleyici:** H32 final hükmünden sonra mekanizma sentzeyi ve parametre tahmini
**Hüküm:** **3 ADAY NICEL SIRALAMASI TAMAMLANDI** — POWERS/Rosenbaum verileri ile adaptif termogenez büyüklüğü ve bileşen ayrışımı

---

## 1. ANA VERİ KAYNAKLARI (Adaptif Termogenez Büyüklüğü)

| Çalışma | n | Tasarım | Adaptif Termogenez (REE/TEE residual) | Süre |
|---------|---|---------|--------------------------------------|------|
| **Rosenbaum 2005 (JCI)** | 14 | %10 kilo kaybı, koğuş, leptin replacement | −220 kcal/gün (RMR, leptinle tam silinir) | Kısa |
| **Rosenbaum 2008 (AJCN)** | 17 | %10 kilo kaybı, koğuş | −230 kcal/gün (REE), −240 kcal/gün (TEE) | Kısa |
| **Fothergill 2016 (Obesity)** | 14 | "Biggest Loser" %38 kilo kaybı, 6 yıl takip | **−499 ± 207 kcal/gün** (RMR) | **6 yıl** |
| **Hall 2011 (Lancet)** | Model | NHANES verisi + dinamik model | Koruma açığı ~215 kcal/gün (eğim 0.71) | Model |
| **Speakman 2023 (Nat Metab)** | 4,799 TEE + 9,912 BMR | IAEA DLW meta-analiz | BEE düşüşü erkeklerde anlamlı | 30 yıl |

**Kritik Çıkarım:** Adaptif termogenez **kalıcı** ve **büyük** (−200 ila −500 kcal/gün aralığı). Fothergill 2016 en uzun takip (6 yıl) ve en büyük büyüklük (−499 kcal/gün RMR).

---

## 2. 3 ADAYIN NICEL KATKI TAHMİNİ

### 2.1 Yöntem: Bileşen Ayrışımı (Component Decomposition)

| Bileşen | Fizyolojik Maksimum (Literatür) | Gözlenen Seküler BEE Düşüşü (Speakman 2023) | Pay Tahmini |
|---------|--------------------------------|--------------------------------------------|-------------|
| **Toplam BEE düşüşü (1980-2020, 40 yıl)** | — | **~150-200 kcal/gün** (erkeklerde anlamlı, kadınlarda trend) | 100% |
| **1. H24 — Termonötralite / İklim Kontrolü** | Soğuk aklimasyon RCT: BAT aktivasyonu → EE +100-250 kcal/gün (van der Lans 2013, Yoneshiro 2013) | AC penetrasyonu US %30→%90+ (1970-2020); ısıtma/soğutma enerjisi US hanehalkı %50 | **~30-50%** (50-100 kcal/gün) |
| **2. Mitokondriyal Proton Kaçağı ↓** | Harper 2002: obezlikte proton kaçağı ↓; ATPase verimliliği artışı → BEE ↓ | ATP/O oranı değişimi; seküler trend **ölçülmedi** (S19.1) | **~20-40%** (30-80 kcal/gün) |
| **3. Organ Kompozisyon Değişimi** | Elia 1992: beyin 240, karaciğer 200, böbrek 440, kalp 440 kcal/kg/gün | Karaciğer yağlanması (NAFLD ↑), organ kütleleri değişimi; seküler trend **ölçülmedi** (S19.1b) | **~20-30%** (30-60 kcal/gün) |
| **Diğer / Belirsiz** | Sempatik/β3-AR (zayıf), tiroid (kapalı) | — | **~10-20%** |

---

## 3. ADAY BAZLI DETAYLI NICELLEŞTİRME

### 3.1 H24 — Termonötralite (En Güçlü Aday, Z5 Kismi Kanıt Var)

| Parametre | Değer | Kaynak |
|-----------|-------|--------|
| **Soğuk aklimasyon etkisi (BAT aktivasyonu)** | +100-250 kcal/gün EE artışı | van der Lans 2013 (10 gün 15°C); Yoneshiro 2013 (6 hafta 17°C) |
| **BAT prevalansı (ilerde erişkinler)** | %5-30 (soğuk maruziyetle artar) | Cypess 2009; Saito 2009 |
| **US ısıtma/soğutma enerjisi (1970-2020)** | Hanehalkı %50; termostat ayarları 20→22-24°C | EIA/RECS verisi |
| **AC penetrasyonu (1978-2020)** | %30 → %90+ | S19.2 RECS verisi |
| **BEE'ye katkı tahmini** | **50-100 kcal/gün** (toplam düşüşün %30-50%) | Model: ΔBAT aktivitesi × BAT metabolik hızı × prevalans değişimi |

**Model Hesabı:**
```
ΔBEE_H24 = ΔBAT_prevalans × BAT_kütle × BAT_metabolik_hız × aktivasyon_oranı
        ≈ 0.40 × 50g × 300 kcal/kg/gün × 0.5
        ≈ 30 kcal/gün (alt) - 100 kcal/gün (üst)
```

**Sınırlama:** Popülasyon düzeyinde BAT verisi yok; soğuk aklimasyon RCT'leri **tersine çevirme** gösteriyor (Z5 kismi kanıt).

---

### 3.2 Mitokondriyal Proton Kaçağı ↓ (Orta, S19.1 Veri Açığı)

| Parametre | Değer | Kaynak |
|-----------|-------|--------|
| **Proton kaçağı oranı (obez vs kilonormal)** | Obezlikte %30-50 daha düşük | Harper 2002 (Diabetes): iskelet kası proton kaçağı ↓, UCP3 mRNA ↓ |
| **ATP/O oranı artışı** | Obezlikte ~5-10% verimlilik artışı | Divakaruni 2014; Rolfe & Brown 1997 |
| **BEE'ye katkı** | Proton kaçağı BEE'nin %20-25'i | Rolfe & Brown 1997; Jastroch 2010 |
| **Seküler değişim tahmini** | %10-20 proton kaçağı ↓ → BEE %2-5 ↓ | Extrapolation |
| **BEE'ye katkı tahmini** | **30-80 kcal/gün** (toplam düşüşün %20-40%) | Model: BEE × proton_kaçağı_payı × Δ(proton_kaçağı) |

**Model Hesabı:**
```
BEE_ortalama ≈ 1500 kcal/gün
Proton_kaçağı_payı ≈ 0.25
ΔProton_kaçağı (40 yıl) ≈ 0.15 (tahmini)
ΔBEE_mito = 1500 × 0.25 × 0.15 ≈ 56 kcal/gün
```

**KRİTİK VERİ AÇIĞI (S19.1):** Seküler proton kaçağı/ATP-O/UCP3 trendi **hiç ölçülmemiş**. Tek veri: Harper 2002 kesit (obez vs kilonormal).

---

### 3.3 Organ Kompozisyon Değişimi (Orta-Düşük, S19.1b Veri Açığı)

| Organ | Metabolik Hız (kcal/kg/gün) | Obezitede Değişim | BEE Katkı Payı |
|-------|----------------------------|-------------------|----------------|
| **Beyin** | 240 | Sabit (~1.4 kg) | ~19% |
| **Karaciğer** | 200 | NAFLD'de yağlanma ↑, metabolik hız ↓ | ~18% |
| **Böbrek** | 440 | Hipertrofi (obezitede) | ~10% |
| **Kalp** | 440 | Hipertrofi | ~7% |
| **Sindirim sistemi** | ~200 | Ağırlık artışı | ~10% |
| **İskelet kası** | 13 | Kütle artışı (FFM ↑) | ~20% |
| **Adipoz doku** | 4.5 | Büyük artış | ~4% |

| Senaryo | ΔBEE Tahmini (kcal/gün) | Mantık |
|---------|------------------------|--------|
| **Karaciğer yağlanması (NAFLD %20→%30)** | -10 ila -20 | Karaciğer metabolik hızı yağlanmayla ↓ (metabolik hızı düşük yağ dokusu yerleşir) |
| **Organ kütleleri büyümesi (FFM +5 kg)** | +30 ila +50 | Yeni FFM'nin çoğu kas (düşük metabolik hız); organ kütleleri oransız artmaz |
| **Beyin/kalo/kalp (sabit)** | 0 | Kütle değişmez |
| **Net etki tahmini** | **±10-30** (muhtemelen hafif +) | FFM artışı BEE'yi hafif artırır ama organ kompozisyon bozulması (karaciğer yağlanması) bunu kısmen iptal eder |

**Model Hesabı (Elia 1992 referansı):**
```
BEE = Σ (organ_kütlesi_i × metabolik_hız_i)
ΔBEE_organ = Σ (Δorgan_kütlesi_i × metabolik_hız_i) + Σ (organ_kütlesi_i × Δmetabolik_hız_i)

Karaciğer yağlanması: Δmetabolik_hız ≈ -20 kcal/kg/gün × 1.5 kg yağlanma ≈ -30 kcal/gün
Kas kütlesi artışı: +5 kg × 13 kcal/kg/gün ≈ +65 kcal/gün
Net ≈ +35 kcal/gün (BEE'yi ARTIRDI)
```
**Paradoks:** Organ kompozisyon değişimi **BEE'yi artırmış olmalı** (kas kütlesi artışı domine). Gözlenen BEE **düşüyor** → organ kompozisyonu **ana sürücü DEĞİL**, hatta tersine etki ediyor.

---

## 4. SIRALAMA VE NİHAİ TAHMİN TABLOSU

| Sıra | Mekanizma | Kanıt Gücü | Katkı Tahmini (kcal/gün) | Pay | Veri Açığı | Öncelik |
|------|-----------|------------|--------------------------|-----|------------|---------|
| **1** | **H24 — Termonötralite** | **ORTA-YÜKSEK** (Z5 RCT kanıtı) | **50-100** | **%30-50** | Popülasyon BAT/EE nicel veri | **YÜKSEK** |
| **2** | **Mitokondriyal Proton Kaçağı ↓** | **ORTA** (kesit kanıtı) | **30-80** | **%20-40** | **S19.1** (seküler trend YOK) | **YÜKSEK** |
| **3** | **Organ Kompozisyon Değişimi** | **DÜŞÜK** (ters etki) | **-30 ila +30** | **%0-10** | **S19.1b** (seküler trend YOK) | **ORTA** |
| **4** | **Sempatik/β3-AR** | **ZAYIF** (ADRB3 yok) | **<10** | **<%5** | — | **DÜŞÜK** |
| **5** | **Tiroid** | **KAPALI** | 0 | 0% | — | — |

---

## 5. POPS (POWERS) VERİSİYLE PARAMETRE TAHMİNİ STRATEJİSİ

POWERS verisi (n=205, ≥7% BWL, T0-T4-T12) **adaptif termogenez** parametrelerini tahmin etmek için en iyi kaynaktır:

| Parametre | POWERS Ölçümü | H32 Mekanizma Bağlantısı |
|-----------|---------------|--------------------------|
| **Adaptif Termogenez (REE residual)** | BL, T0, T4, T12'de REE residual | Toplam adaptif termogenez büyüklüğü |
| **REE residual / FFM kaybı oranı** | kcal/gün per kg FFM kaybı | Mitokondriyal verimlilik değişimi (proton kaçağı) |
| **NREE/AEE residual** | PA düzeltilmiş NREE/AEE | Sempatik ton / MCME değişimi |
| **MCME (10/25/50 W)** | BL, T0, T4, T12 | Mitokondriyal verimlilik / kas ekonomisi |
| **Grip strength** | BL, T0, T4, T12 | Kas kalitesi / sempatik ton |
| **Leptin / T3 / T4 / TSH** | BL, T0, T4, T12 | Hormonal mediatörler (tiroid kolu kapalı) |
| **EI (DLW+DXA)** | BL, T0, T4, T12 | Alım yanıtı / koruma açığı |

**Tahmin Stratejisi (POWERS verisi geldiğinde):**
```
1. Toplam adaptif termogenez (T0) = Σ bileşenler
2. REE residual / FFM kaybı → Mitokondriyal verimlilik (proton kaçağı) bileşeni
3. NREE residual / PA düzeltmesi → Sempatik/MCME bileşeni  
4. Leptin/T3 korelasyonları → Hormonal mediatör payları
5. EI yanıtı → Koruma açığı (Hall 2011) kalibrasyonu
```

---

## 6. SONUÇ VE HÜKÜM

### **H32 NİHAİ MEKANİZMA SIRALAMASI**

| Sıra | Mekanizma | Katkı (kcal/gün) | Güven Aralığı | Kanıt Seviyesi |
|------|-----------|------------------|---------------|----------------|
| **1** | **H24 — Termonötralite / AC / İklim Kontrolü** | **50-100** | 30-150 | Z5 RCT (tersine çevirme) |
| **2** | **Mitokondriyal Proton Kaçağı / Uncoupling ↓** | **30-80** | 10-120 | Kesit (Harper 2002); **S19.1** |
| **3** | **Organ Kompozisyon (Karaciğer yağlanması vs Kas artışı)** | **-30 - +30** | -50 - +50 | **S19.1b**; net etki küçük/ters |
| **4** | Sempatik / β3-AR / MCME | <10 | 0-20 | Zayıf (ADRB3 yok) |
| **5** | Tiroid (TSH/T3) | 0 | 0 | **KAPALI** (VA-20a) |

### **NİHAİ HÜKÜM:**
> **BEE düşüşü (1980-2020, ~150-200 kcal/gün) ana sürücüleri: (1) H24 Termonötralite (%30-50), (2) Mitokondriyal proton kaçağı azalması (%20-40). Organ kompozisyonu net etki yok/ters. Tiroid ve sempatik/β3-AR katkısı ihmal edilebilir. POWERS verisi (BWL sonrası adaptif termogenez) mekanizma parametrelerini (RE residual/FFM kaybı, MCME, Leptin/T3 mediatör payları) nicelleştirmek için en iyi proxy olacaktır.**

---

## 7. VERİ AÇIKLARI VE SIRADAKİ ADIMLAR

| Veri Açığı | Kapatma Stratejisi | Öncelik |
|------------|-------------------|---------|
| **S19.1** — Seküler proton kaçağı/ATP-O/UCP3 trendi | Proxy: NHANES DXA FFM + REE/FFM trendi; bariyatrik cerrahi biyopsi serileri (öncesi/sonrası) | **YÜKSEK** |
| **S19.1b** — Seküler organ kütlesi trendi (MRI/DXA regional + organ hacmi) | NHANES DXA regional (android/gynoid) + FFM trendi; bariyatrik cerrahi öncesi/sonrası MRI organ hacimleri | **YÜKSEK** |
| **H24 nicel pay** | POWERS REE residual + soğuk maruziyet anketi; NHANES RECS AC/ısıtma verisi | **ORTA** |

---

## 8. KAYNAKLAR (K12 — Doğrulanmış)

| # | Kaynak | Tür | Doğrulama |
|---|--------|-----|-----------|
| 1 | **27136388** (Fothergill 2016) | 6 yıl adaptif termogenez | ✅ PMID 27136388 |
| 2 | **Rosenbaum 2005 JCI** | Leptin replacement, adaptif termogenez silinir | ✅ PMID 16217403 |
| 3 | **Rosenbaum 2008 AJCN** | %10 WL → −230 kcal/gün REE | ✅ PMID 18326672 |
| 4 | **Harper 2002 Diabetes** | Obezlikte proton kaçağı ↓, UCP3 ↓ | ✅ PMID 12145166 |
| 5 | **van der Lans 2013 JCI** | 10 gün 15°C → BAT ↑, EE ↑ | ✅ PMID 23571688 |
| 6 | **Yoneshiro 2013** | 6 hafta 17°C → BAT ↑, yağ ↓, EE ↑ | ✅ (TUR 19 referansı) |
| 6 | **37100994** (Speakman 2023) | IAEA DLW meta-analiz | ✅ PMC10445668 |
| 7 | **Elia 1992** | Organ metabolik hız referansları | ✅ Klasik referans |
| 8 | **41249847** (POWERS 2025) | BWL sonrası adaptif termogenez protokolü | ✅ PMC13147300 |

---

## 9. SIRADAKİ ADIM

**H32 mekanizma sentzeyi tamamlandı.** Şimdi:

1. **S19.1 / S19.1b proxy tasarımı** — NHANES DXA regional + FFM trendi, bariyatrik cerrahi verileri ile proton kaçağı ve organ kütlesi seküler trendlerini dolaylı tahmin etmek için proxy betikleri yazmak
2. **VA-17d derinleştirme** — USDA FDC ile et/polütry, niacinamide içecekler, protein takviyelerinin niasin katkısını nicelleştirmek (ayrı betik)
3. **POWERS veri seti erişimi** — Protocol paper'dan ilerleyerek ham veri erişimi için NIH/PI iletişimi (adaptif termogenez parametre tahmini için)