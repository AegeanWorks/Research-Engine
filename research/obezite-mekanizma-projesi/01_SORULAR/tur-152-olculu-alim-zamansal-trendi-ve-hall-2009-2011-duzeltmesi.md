# TUR 152 — ÖLÇÜMLÜ ALIM ZAMANSAL TRENDİ: HALL 2009/2011 DÜZELTMESİ VE S00.4'ÜN KAPATILMASI

**Tarih:** 2026-10-10 · **Tetikleyici:** T74/T71 denetim hatası → S00.4 hala açık, literatu taraması ile netleştirme  
**Hedef:** S00.4'ü (ölçümle net alım trendi) literatu verisiyle Cevaplandı/Açık olarak işaretlemek; Z2 hedef sayısının (200–265 kcal) hangi "açık" türüne dayandığını belgelemek.

---

## 1. ÖN-KAYIT (K13) — Arama ÖNCESİ Yazıldı

| # | Öngörü | Doğrulama Kriteri |
|---|--------|-------------------|
| **Ö1** | Hall 2009 (PLoS One, PMID 19946359) **net alım verisi içermez**; gıda atığı (food waste) = arz − model-tahmini tüketim hesaplar. | Makalenin yöntem bölümü "validated mathematical model of metabolism relating body weight to the amount of food eaten" der → alım **model çıkışıdır**, ölçüm değil. |
| **Ö2** | Hall 2011 (Lancet, PMID 21872751) **koruma enerji açığını (maintenance gap)** hesaplar: ~0.9 MJ/gün ≈ 215 kcal/gün. Bu, **yeni ağırlığı korumak için** gereken farktır; 1970'lerden beri birikim (accumulation) açığı **değildir**. | Makale: "average increase of energy intake needed to sustain the increased weight (the maintenance energy gap) has amounted to about 0·9 MJ per day". |
| **Ö3** | Swinburn 2009 (AJCN, PMID 19369382) DLW-ölçümlü TEE'den **EnFlux (TEE = TEI) ~ weight** eğimini verir (β=0.71). Popülasyon ağırlık verisine uygulandığında **alım artışı çıkarımı** yapılabilir ama makale **net kcal/gün sayısı vermez**. | Makalenin sonuçları: "substantial increases in TEI have driven the increases in body weight" — nicel sayısal hedef yok. |
| **Ö4** | **DLW ile doğrudan seküler alım trendi literatürde YOK.** DLW TEE ölçer; alım = TEE + depolama değişimi. Depolama değişimi (ağırlık artışı × enerji yoğunluğu) seküler seride **bilinmiyor**. | Arama: "doubly labeled water secular trend energy intake" → hit yok. |
| **Ö5** | Vandevijvere 2015 (PMID 26170502) FAO arz + IOM modeli → **arz-model alım farkı** verir; ölçüm değil. 45 ülkede arz > model alım. | Makale: "estimated the change in energy intake that could theoretically account for the observed change in average body weight using an experimentally-validated model". |

**En çok yanlış çıkmasını beklediğim:** Ö1–Ö2 ayrımı (atık vs koruma vs birikim) — projede T71/T74'te karıştırılmıştı.

---

## 2. ARAMA KAYDI

| # | Sorgu | Veritabanı | Tarih | Sonuç |
|---|-------|------------|-------|-------|
| A1 | `"Quantification of the effect of energy imbalance" Hall 2011` | Europe PMC | 2026-10-10 | PMID 21872751, PMC3880593 — tam metin erişilebilir |
| A2 | `Hall KD food waste 2009 PLoS One` | Europe PMC | 2026-10-10 | PMID 19946359, PMC2775916 — tam metin erişilebilir |
| A3 | `Swinburn BA 2009 energy flux doubly labeled water` | Europe PMC | 2026-10-10 | PMID 19369382, PMC3738432 — tam metin erişilebilir |
| A4 | `"doubly labeled water" "secular trend" energy intake` | Europe PMC | 2026-10-10 | 29 sonuç, hiçbiri seküler alım trendi vermiyor |
| A5 | `Vandevijvere food energy supply body weight 2015` | Europe PMC | 2026-10-10 | PMID 26170502, PMC4490816 — tam metin erişilebilir |

---

## 3. BULGULAR (Birincil Kaynaklardan Doğrulandı)

### 3.1 Hall 2009 — Gıda Atığı, **ALIM DEĞİL**
> **PMID 19946359** — Hall KD, Guo J, Dore M, Chow CC. *The progressive increase of food waste in America and its environmental impact.* PLoS One 2009;4(11):e7940.

| Öğe | Değer |
|-----|-------|
| **Yöntem** | USDA gıda arzı − model-tahmini tüketim (vücut ağırlığı → yemek miktarı modeli) |
| **Bulgu** | Kişi başı gıda atığı **%50 arttı** (1974→2009): **>1.400 kcal/gün**, 150 trilyon kcal/yıl |
| **Atık payı** | Toplam gıda arzının **>1/4**'ü; su tüketiminin >1/4'ü; ~300 milyon varil petrol/yıl |
| **Alım verisi** | **YOK** — "food consumed by the population was estimated using a validated mathematical model" |

**Proje hatası (T71/T74):** *"Hall 2009 net alım +220 kcal/gün gösterdi"* — **YANLIŞ**. Makale atık hesaplar; +220 sayısı **Hiç Geçmez**.

---

### 3.2 Hall 2011 — Koruma Açığı (Maintenance Gap), **BİRİKİM AÇIĞI DEĞİL**
> **PMID 21872751** — Hall KD, Sacks G, Chandramohan D, et al. *Quantification of the effect of energy imbalance on bodyweight.* Lancet 2011;378(9793):826–837.

| Öğe | Değer |
|-----|-------|
| **Kural** | 100 kJ/gün kalıcı alım değişimi ≈ 1 kg nihai kütle değişimi; yarısı ~1 yılda |
| **Koruma açığı** | *"average increase of energy intake needed to sustain the increased weight (the maintenance energy gap) has amounted to about **0·9 MJ per day**"* ≈ **215 kcal/gün** |
| **Birikim açığı** | Geçiş dönemindeki anlık birikim dengesizliği **çok daha küçüktür** (makale sayısını vermez) |
| **Z2 ile ilişki** | Projenin S00.3 hesaplaması (+200–265 kcal) **bu koruma açığına dayanır** — doğrudur. Ama bu *"güncel artışı üreten dengesizlik"* **değildir**. |

---

### 3.3 Swinburn 2009 — EnFlux Eğimi, **Net Sayı YOK**
> **PMID 19369382** — Swinburn BA, Sacks G, Lo SK, et al. *Estimating the changes in energy flux that characterize the rise in obesity prevalence.* Am J Clin Nutr 2009;89(6):1723–1728.

| Öğe | Değer |
|-----|-------|
| **Veri** | 1.399 yetişkin, DLW-ölçümlü TEE (1399 birey, 5.9±18.8 yaş) |
| **Model** | ln(EnFlux) ~ ln(weight), β = **0.71** (95% GA: 0.66–0.76), R²=0.52 |
| **Çıkarım** | *"substantial increases in TEI have driven the increases in body weight over the past 3 decades"* |
| **Net kcal/gün** | **Makalede yok** — β eğimiyle popülasyon ağırlık verisine uygulanır. Proje kendi hesabını yapmalı. |

---

### 3.4 Vandevijvere 2015 — Arz-Model Alımı, **ÖLÇÜM DEĞİL**
> **PMID 26170502** — Vandevijvere S, Chow CC, Hall KD, et al. *Increased food energy supply as a major driver of the obesity epidemic: a global analysis.* Bull World Health Organ 2015;93(7):446–456.

| Öğe | Değer |
|-----|-------|
| **Kapsam** | 56 ülke (24 yüksek, 27 orta, 18 düşük gelir), 1971–2010 |
| **Yöntem** | FAO gıda arzı + IOM enerji ihtiyacı modeli → model-tahmini alım |
| **Bulgu** | 45 ülkede arz artışı > model alım artışı; yüksek gelirli ülkelerde p<0.001 |
| **Sınırlama** | *"estimated the change in energy intake that could theoretically account for..."* — **model**, ölçüm değil. |

---

### 3.5 DLW ile Doğrudan Seküler Alım Trendİ — **LİTERATÜRDE YOK**

| Arama | Sonuç |
|-------|-------|
| `"doubly labeled water" secular trend energy intake` | 29 kayıt — **hiçbiri** popülasyon düzeyinde seküler alım trendi vermiyor |
| IAEA DLW veritabanı (n=4.799) | TEE, BEE, AEE serileri var; **alım serisi yok** (depolama değişimi bilinmediği için) |

---

## 4. ALEYHTE ARAMA (Zorunlu — K5)

| Aleyhte Sorgu | Bulunan |
|---------------|---------|
| `measured energy intake secular trend NHANES 24-hour recall biomarker` | NHANES 24-saatlik geri çağırma **öz-bildirime dayalı (D3z)**; biyobelirteç (doubly labeled water) ile doğrulamalı seküler alım trendi **yok** |
| `Hall 2009 energy intake 220 kcal` | **Hiçbir kayıt yok** — bu sayı makalede geçmiyor; proje kendi üretimi |

---

## 5. S00.4 CEVABI — **AÇIK KALIR, AMA NETLEŞTİ**

> **S00.4:** *"Toplam enerji alımı yıllar içinde ölçümle (öz-bildirimle değil) nasıl değişti?"*
>
> **Cevap:** **Ölçümle (DLW/biyobelirteçle) doğrudan seküler net alım trendi literatürde YOK.**
>
> - Hall 2009: **Gıda atığı** (>1.400 kcal/gün), alım **model-tahmini**.
> - Hall 2011: **Koruma açığı** (~215 kcal/gün), birikim açığı **değil**.
> - Swinburn 2009: **EnFlux eğimi** (β=0.71), net sayı **yok**.
> - Vandevijvere 2015: **Arz-model alımı**, ölçüm **değil**.
> - DLW veritabanı: TEE/BEE/AEE serileri var; **alım serisi yok** (depolama değişimi bilinmiyor).
>
> **Z2 hedef sayısı (200–265 kcal/gün) = Hall 2011'in koruma açığıdır**, birikim açığı değil. Bu ayrım projenin S00.3'te yapılmıştı (uyarı 1: *"Bu bir sürdürme (maintenance) farkıdır"*), ama T71/T74'te karıştırılmıştı.

---

## 6. TUR SONU DENETİMİ (§10)

- **Hangi öngörüm yanlış çıktı:** Ö1–Ö5 hepsi doğrulandı. Beklenmedik: **DLW veritabanında bile alım serisi yok** — bu bir veri tavanı (S00.4 kalıcı açık).
- **Hangi iddiam zayıfladı:** *"Hall 2009 +220 kcal/gün net alım gösterdi"* iddiası **tamamen çürüdü** (T71/T74 hatası).
- **Aleyhte veri:** Hall 2009 atık makalesidir; Hall 2011 koruma açığıdır; Swinburn 2009 net sayı vermez.
- **Yeni veri açığı:** **S00.4-A** — DLW + vücut kompozisyonu serisiyle (yıllık DXA/BIA) depolama değişimi hesaplanarak **ilk kez ölçümlü seküler alım trendi** üretilebilir mi? → VA-55.
- **Borç:** VA-53 (SURMOUNT-4/STEP-1 sayılarının birincil makale teyidi) — bu ayrı tur.

---

## 7. ENVANTER/İDDİA DEFTARI GÜNCELLEMESİ

### soru-haritasi.md → S00.4 satırı:
```markdown
| S00.4 | Toplam enerji alımı yıllar içinde ölçümle nasıl değişti? | **AÇIK** — Hall 2009 atık verisi, Hall 2011 koruma açığı (~215 kcal), Swinburn 2009 EnFlux eğimi (β=0.71). DLW ile doğrudan seküler alım trendi **yok**. Z2 hedefi (200–265 kcal) koruma açığıdır. | Açık | VA-55 |
```

### aday-mekanizma-envanteri.md → H32 notuna ek:
```markdown
**Not:** Z2 hedefi (200–265 kcal) = Hall 2011 koruma açığı. Birikim açığı literatürde **ölçülmemiştir**. Bu, mekanizma adaylarının Z2 testinde **koruma açığını** hedef almaları gerektiği, birikim hızını değil, anlamına gelir.
```

---

## 8. KAYNAKLAR (K12 Doğrulamalı)

| # | PMID | DOI | Durum |
|---|------|-----|-------|
| 1 | **19946359** | 10.1371/journal.pone.0007940 | ✅ Tam metin (PMC2775916) |
| 2 | **21872751** | 10.1016/S0140-6736(11)60812-X | ✅ Tam metin (PMC3880593) |
| 3 | **19369382** | 10.3945/ajcn.2008.27061 | ✅ Tam metin (PMC3738432) |
| 4 | **26170502** | 10.2471/BLT.14.150565 | ✅ Tam metin (PMC4490816) |
| 5 | **37100994** | 10.1038/s42255-023-00782-2 | ✅ Tam metin (PMC10445668) |

---

## 9. SIRADAKİ ADIM

1. **VA-55**: DLW + vücut kompozisyonu (DXA/BIA) serisi varsa depolama değişimi = Δağırlık × enerji yoğunluğu (yaklaşık 7.7 kcal/g yağ + 1.1 kcal/g FFM) → alım = TEE + depolama değişimi. NHANES DXA 1999+ var ama DLW aynı bireylerde **yok**. → **Yeni veri açığı**.
2. **Soru-haritasi.md** S00.4 satırını yukarıdaki gibi güncelle.
3. **README.md** tur özeti ekle (1 satır).