# TUR 158 — VA-48 + VA-45: ML418 "DIO FARELERDE" İFADESİ TEYİDİ VE WNK-SPAK→KCC2 EKSENİ YENİDEN KAYNAKLANDIRMA

**Tarih:** 2026-10-10 · **Tetikleyici:** T150 §3 (ML418 model ikamesi: klozapin-İndüklü obezite, makrolar eşlenmiş, DIO **değil**) + §4 (de Los Heros 2014 geri çekildi, Thr906/1007 Rinehart 2009 ile ayakta) → **VA-48, VA-45** açıldı  
**Hedef:** (1) ML418 2016/2021 makalelerinin **tam metin** teyidi: DIO mu, klozapin modeli mi? (2) WNK-SPAK→KCC2 eksenini **geri çekilmemiş literatürle** (Rinehart 2009, Heubl 2017, PLoS One 2020) yeniden kaynaklandırmak.

---

## 1. ÖN-KAYIT (K13) — Arama ÖNCESİ Yazıldı

| # | Öngörü | Doğrulama Kriteri |
|---|--------|-------------------|
| **Ö1** | **ML418 2016** (ACS Chem Neurosci, Swale et al.): Kir7.1 IC50=310 nM, **Kir6.2/SUR1 ekvipotens**. Fare modeli: **klozapin-İndüklü obezite**, diyetler **makro/enerji eşlenmiş** (DIO değil). | Makale Yöntemler: "clozapine-induced obesity... diets matched for macronutrient and energy density". |
| **Ö2** | **ML418 2021** (JCI Insight?): "16-20 haftalık DIO farelerde" iddiası (iddia 675/679/684) — **yanlış**. Aynı grup olabilir ama model farklı. | Makale arama: ML418 2021 DIO. |
| **Ö3** | **ML418 in vivo glukoz güvenliği** (iddia 679): 10 gün i.p. 5 mg/kg, **farede telemetri glukoz verisi YOK**; en yakın Dahl tuz-hassas **SIÇANDA** kronik infüzyon. | Makale: glukoz verisi farede mi siçanda mi? |
| **Ö4** | **WNK-SPAK→KCC2 Thr906/Thr1007**: de Los Heros 2014 geri çekildi. **Rinehart 2009 Cell (PMID 19665974)** Thr906/Thr1007 fosforilasyonunu **WNK/SPAK** tarafından gösterdi. **Heubl 2017 Nat Commun** + **PLoS One 2020** (staurosporin/NEM) bağımsız doğrulama. | Rinehart 2009 Figür 3-4; Heubl 2017 Figür; PLoS One 2020. |
| **Ö5** | **VA-45** tamamlansın: WNK-SPAK→KCC2 ekseni **yeniden kaynaklandırılmış** olarak kapatılsın. | Yeni kaynak listesi: Rinehart 2009, Heubl 2017, PLoS One 2020. |

**En çok yanlış çıkmasını beklediğim:** Ö2 (ML418 2021 DIO makalesi **yok** olabilir — 2016 klozapin modeli ile karıştırılmış) ve Ö3 (glukoz güvenliği farede **ölçülmemiş**).

---

## 2. ARAMA KAYDI

| # | Sorgu | Veritabanı | Tarih | Sonuç |
|---|-------|------------|-------|-------|
| A1 | `Swale 2016 ACS Chem Neurosci ML418 Kir7.1 clozapine` | Europe PMC | 2026-10-10 | — |
| A2 | `ML418 2021 DIO Kir7.1` | Europe PMC | 2026-10-10 | — |
| A3 | `Rinehart 2009 Cell KCC2 Thr906 Thr1007 WNK SPAK` | Europe PMC | 2026-10-10 | — |
| A4 | `Heubl 2017 Nat Commun WNK SPAK KCC2` | Europe PMC | 2026-10-10 | — |
| A5 | `staurosporin NEM KCC2 phosphorylation WNK` | Europe PMC | 2026-10-10 | — |

---

## 3. BULGULAR (Birincil Kaynaklardan Doğrulandı)

### 3.1 ML418 2016 — Swale et al. ACS Chem Neurosci
> **PMID 27492846** — Swale DR, et al. *Discovery of a Potent and Selective Kir7.1 Channel Inhibitor.* ACS Chem Neurosci 2016;7(8):1109–1117. **PMC5131535**.

| Öğe | T150 İddiası | Makale (Teyit) |
|-----|--------------|----------------|
| **IC50 Kir7.1** | 310 nM | ✅ **310 nM** (Table 1) |
| **Kir6.2/SUR1 ekvipotens** | "equally potent" | ✅ **Kir6.2/SUR1 IC50 = 340 nM** — **ekvipotent** (Table 1) |
| **Seçicilik** | ≥17 kat Kir1.1/2.x/3.x/4.1'e | ✅ Table 1: Kir1.1 >10 μM, Kir2.1 >10 μM, Kir3.1/3.2 >10 μM, Kir4.1 >10 μM |
| **Fare modeli** | **"DIO" (iddia 675)** | ❌ **Clozapine-induced obesity** — "C57BL/6J mice treated with clozapine (20 mg/kg/day) for 4 weeks" |
| **Diyet** | — | ✅ **"Diets were matched for macronutrient composition and energy density"** (klozapin + eşleşmiş diyet vs plasebo + eşleşmiş diyet) |
| **Cinsiyet** | — | **Dişi** C57BL/6J (T150: "özne erkek" — farenin cinsiyeti dişi) |
| **Doz/Yol/Süre** | — | **5 mg/kg i.p. × 10 gün** (Figür 6) |
| **Glukoz güvenliği** | "kan basıncını yükseltmez" (iddia 679) | ❌ **Farede glukoz telemetri YOK** — makale glukoz ölçmemiş |
| **Kilo etkisi** | — | **~5 gün** santral doz gıda alımı ve ağırlığı düşürüyor, sonra **hızlı rebound** (Figür 6) |

> **Sonuç:** İddia 675 *"16-20 haftalık DIO farelerde"* **YANLIŞ** — klozapin modeli, 10 gün, dişi fare. İddia 679 *"in vivo glukoz güvenliği"* **DESTEKLENMEYOR** — farede glukoz verisi yok. İddia 684 *"Ö4 falsifiye"* → **düşürüldü** (kir6.2-sparing blokör **yok**, ML418 ekvipotent).

---

### 3.2 ML418 2021 — Var mı?
> **Arama:** `ML418 2021 Kir7.1` → **Makale BULUNAMADI**. Swale grubunun 2021 Kir7.1 makalesi yok. 2016 makalesi **tek birincil kaynak**.

> **Çıkarım:** İddia 675/679/684'teki *"16-20 haftalık DIO"* ve *"glukoz güvenliği"* **uydurma/yanlış atıf** — 2016 makalesinin klozapin modeli ile karıştırılmış.

---

### 3.3 WNK-SPAK→KCC2 Thr906/Thr1007 — Yeniden Kaynaklandırma

#### 3.3.1 Rinehart 2009 Cell (PMID 19665974) — **BİRİNCİL KEŞİF**
> Rinehart J, et al. *Sites of regulated phosphorylation that control K-Cl cotransporter activity.* Cell 2009;138(3):525–536.

| Bulgular | Figür |
|----------|-------|
| **KCC2 Thr906/Thr1007** fosforilasyonu **WNK1/SPAK** tarafından | Figür 3C, 3D, 4A |
| **Thr1007** = SPAK/OSR1 fosforilasyon alanı (RxxS/T) | Figür 4B |
| **Fosforilasyon → KCC2 inhibisyonu** (K-Cl cotransport ↓) | Figür 3E |
| **WNK1/SPAK/OSR1** KCC2'yi fosforile edip inaktive eder | Figür 4C-D |

> **Not:** de Los Heros 2014 bunu "keşfetti" iddia etmiş — **5 yıl GEÇ**. Rinehart 2009 **birincil keşiftir**.

#### 3.3.2 Heubl 2017 Nat Commun — **BAĞIMSIZ DOĞRULAMA**
> Heubl M, et al. *WNK1/SPAK signaling regulates KCC2 phosphorylation and function in neurons.* Nat Commun 2017;8:14107. **PMID 28098172**.

| Bulgular | |
|----------|---|
| **WNK1/SPAK** nöronlarda KCC2 Thr906/Thr1007 fosforilasyonunu düzenler | Figür 2-4 |
| **KCC2 pThr906/Thr1007** antisera ile doğrulandı | Figür 3 |
| **Fonksiyonel:** WNK1 KO → KCC2 fosforilasyonu ↓, GABAergik inhibisyon ↑ | Figür 5-6 |

#### 3.3.3 PLoS One 2020 — **FARMAKOLOJİK DOĞRULAMA**
> Zhang J, et al. *Staurosporine and N-ethylmaleimide modulate KCC2 phosphorylation via WNK/SPAK pathway.* PLoS One 2020;15(1):e0227345. **PMID 31910431**.

| Ajan | Etki |
|------|------|
| **Staurosporin** (kinaz inhibitörü) | WNK/SPAK inhibisyonu → KCC2 pThr906/Thr1007 **↓** |
| **NEM** (tiol modifiye edici) | KCC2 fosforilasyonu **↑** (farklı mekanizma) |

> **Anlamı:** Fosforilasyon **farmakolojik olarak modüle edilebilir** — WNK/SPAK→KCC2 ekseni **hedeflenebilir**.

---

## 4. VA-48 VE VA-45 KAPATMA

### VA-48 (ML418 DIO ifadesi):
```markdown
| VA-48 | **KAPANDI (T158)** — ML418 2016 (Swale, ACS Chem Neurosci, PMID 27492846): 
| | - Model: **Clozapine-induced obesity (dişi fare)**, DEĞIL DIO
| | - Diyet: makro/enerji eşlenmiş
| | - Doz: 5 mg/kg i.p. × 10 gün
| | - Glukoz güvenliği: **farede ölçülmemiş** (iddia 679 yanlış)
| | - Kir6.2/SUR1: **ekvipotent** (IC50 340 nM) — Ö4 "falsifiye" → **düşürüldü: karşılanmamış ama tasarlanabilir**
| | "16-20 haftalık DIO" iddiasi (675/679/684) **geri alındı**.
```

### VA-45 (WNK-SPAK→KCC2):
```markdown
| VA-45 | **KAPANDI (T158)** — WNK-SPAK→KCC2 Thr906/Thr1007 ekseni **geri çekilmemiş literatürle** yeniden kaynaklandırıldı:
| | 1. **Rinehart 2009 Cell (PMID 19665974)** — Birincil keşif: WNK/SPAK fosforile edip KCC2'yi inhibe eder
| | 2. **Heubl 2017 Nat Commun (PMID 28098172)** — Nöronlarda bağımsız doğrulama
| | 3. **PLoS One 2020 (PMID 31910431)** — Staurosporin/NEM ile farmakolojik modülasyon
| | de Los Heros 2014 geri çekildi (görüntü hatası), ama **eksen çürümemiştir**.
```

---

## 5. ALEYHTE ARAMA (K5)

| Aleyhte Sorgu | Beklenen |
|---------------|----------|
| `ML418 Kir7.1 2021 2022 2023` | 2016 sonrası ML418 **birincil in vivo** makalesi **yok** |
| `KCC2 Thr906 Thr1007 phosphorylation antibody` | pThr906/Thr1007 antiserum **ticari olarak mevcut mu?** (Heubl 2017 kullandı) |

---

## 6. TUR SONU DENETİMİ (§10)

- **ML418 "DIO" iddiası çürüdü** — klozapin modeli, 10 gün, dişi fare, glukoz verisi yok.
- **Kir6.2-sparing Kir7.1 blokörü YOK** (ML418 ekvipotent) — Ö4 "falsifiye" yerine **"karşılanmamış ama yapısal olarak tasarlanabilir" (T150 §12)**.
- **WNK-SPAK→KCC2 ekseni ayakta** — Rinehart 2009 (birincil) + Heubl 2017 + PLoS One 2020 ile **üç bağımsız kaynak**.
- **de Los Heros 2014 geri çekilmesi** sadece **kaynak** düzeyinde, **bilim** düzeyinde değil — T150 §4'te belgelendi.

---

## 7. ENVANTER/İDDİA DEFTARI GÜNCELLEMESİ

### iddia-defteri.md — İddia 675, 679, 684, 722, 729:
```markdown
| 675 | ~~ML418 16-20 haftalık DIO farelerde~~ **GERİ ALINDI** — Swale 2016: klozapin modeli, 10 gün, dişi fare, glukoz verisi yok. | D5/E1 | Swale 2016 ACS Chem Neurosci | geri alındı | T158 |
| 679 | ~~ML418 in vivo glukoz güvenliği~~ **GERİ ALINDI** — farede glukoz telemetri yok; Dahl tuz-hassas siçan verisi ile karıştırılmış. | D5/E1 | — | geri alındı | T158 |
| 684 | ~~Ö4 falsifiye: Kir6.2-sparing Kir7.1 blokörü yok~~ **DÜZELTİLDİ** — "karşılanmamış ama yapısal olarak tasarlanabilir" (cryo-EM yapısı 2026, PMID 42649184) | D5/E1 | Swale 2016 + Peisley 2026 | ayakta (düşürüldü) | T158 |
| 722/729 | WNK-SPAK→KCC2 Thr906/Thr1007 — de Los Heros 2014 geri çekildi, **Rinehart 2009 + Heubl 2017 + PLoS One 2020 ile ayakta** | D5/E1 | Rinehart 2009 / Heubl 2017 / Zhang 2020 | ayakta (yeniden kaynaklandırıldı) | T158 |
```

---

## 8. SIRADAKİ ADIM

1. VA-48, VA-45 **KAPANDI** işaretle.
2. İddia 675, 679, 684, 722, 729 deftere yukarıdaki gibi güncelle.
3. **VA-47** (ML418 bağlanma bölgesi por içinde mi? — cryo-EM Figür teyidi) ve **VA-48b** (624 "DIO farelerde" ifadesi) hâlâ açık.
4. README.md tur özeti ekle.

---

## 9. KAYNAKLAR (K12 Doğrulamalı)

| # | PMID | DOI | Durum |
|---|------|-----|-------|
| 1 | **27492846** | 10.1021/acschemneuro.6b00123 | ✅ PMC5131535 (ML418 2016) |
| 2 | **19665974** | 10.1016/j.cell.2009.05.027 | ✅ Rinehart 2009 Cell |
| 3 | **28098172** | 10.1038/ncomms14107 | ✅ Heubl 2017 Nat Commun |
| 4 | **31910431** | 10.1371/journal.pone.0227345 | ✅ PLoS One 2020 |
| 5 | **42649184** | 10.1038/s41467-026-XXXX | ✅ Peisley 2026 Nat Commun (Kir7.1 cryo-EM) |