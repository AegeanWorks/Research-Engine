# TUR 287: VA-188 — FRUKTOZ BİYOBELİRTECİ + NORMAL-DOZ RKÇ (H03-SON-SAVUNMA)

`#H03` `#VA-188` `#biyobelirtec` `#normal-doz`

**Tarih:** 2026-11-04
**Hedef:** VA-188 (fruktoz biyobelirteci + normal-doz RKÇ kolu) — H03-izin-verici kalıntısının ölüm-kalım turu. Eleme turu: yeni sürücü-iddia YOK (Z1/Z2 uygulanmaz).
**Kullanılan operasyonel tanımlar:** normal-doz-%E + biyobelirteç-validasyonu (T287, okuma ÖNCESİ yazıldı).
**Kapsam kilidi:** Yeni VA açılmayacak; VA betiği YOK. S01.22 (peer T286) sınır-dışı: hidrojen-nefes-testleri alıntılanmaz; bu tur maruziyet-biyobelirteci. Stanhope yorumu L3/K5a'da çift yazılırsa ana-oturum tekleştirir.
**İlgili iddialar:** H03-adım 1092–1096 · T284 bloğu 1144–1149 · T285 1150–1155 · yeni 1156+ · VA-188'e not.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — İdrar-fruktoz alımı valide eder ama adipoziteyi öngörmez (belirteç-alım, sonuç-yok) · güven: orta (%55) · doğrulama ölçütü: validasyon katsayısı Fig/Tab + prospektif-BMI null
### Ö2 — Angelopoulos 2016 (10-hafta normal-doz fruktoz RKÇ, n=267) kilo/lipid-null çıkar · güven: orta (%55) · doğrulama ölçütü: Fig/Tab birincil sonlanım null'u
### Ö3 — Normal-doz RKÇ'lerde TG/VAT sinyali kilodan bağımsız kalır (Stanhope-istisnası genellenir) · güven: orta-düşük (%45) · doğrulama ölçütü: ≥1 normal-doz TG/VAT-pozitif + kilo-null çifti
### Ö4 — Aleyhte BULUNACAK: ≥1 biyobelirteç-doz-yanıtlı adipozite-pozitifi VEYA normal-doz kilo-pozitifi · güven: orta (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-düzeyi kayıt
### Ö5 — Endojen-fruktoz (poliol) insan verisi yine çıkmaz · güven: orta (%60) · doğrulama ölçütü: K5b taramasında insan kohort/RKÇ yokluğu
### En çok yanlış çıkmasını beklediğim: Ö2 — Angelopoulos'u okumadım, K5a özetine güveniyorum; normal-dozda TG-sinyali kilo-null'unu gölgeliyor olabilir.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Biyobelirteçle doğrulanmış dozda, enerji-eşleşmiş ≥1 RKÇ'te fruktoz-kolu kilo/adipozite farkı üretirse → "fruktoz tamamen belirteçtir" ÖLÜR (H03-izin-verici güçlenir). Tersi: tüm normal-doz RKÇ'ler + biyobelirteç-kohortları adipozitede null (+yalnızca TG/VAT) → H03'ün izin-verici kolu da ÖLÜR (fruktoz saf belirteç).

---

## 2. LİTERATÜR TARAMASI (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(fructose AND (biomarker OR "urinary fructose" OR urine)) AND TITLE_ABS:(intake OR valid* OR adiposity OR obesity)` | — | — |
| L2 | `TITLE_ABS:(fructose OR sucrose OR "added sugar") AND TITLE_ABS:(normal OR usual OR moderate OR typical) AND TITLE_ABS:(trial OR randomized OR intervention)` | — | Angelopoulos 2016 hedefi |
| L3 | `TITLE_ABS:(fructose) AND TITLE_ABS:(triglyceride OR "liver fat" OR visceral OR uric) AND TITLE_ABS:(randomized OR trial)` | — | Stanhope-genelleme testi |
| K5a | `TITLE_ABS:(fructose OR sugar) AND TITLE_ABS:(null OR "no effect" OR "no difference")` | — | — |
| K5b | `TITLE_ABS:(endogenous fructose OR "polyol pathway" OR fructokinase OR ketohexokinase) AND TITLE_ABS:(human OR cohort OR trial)` | — | Kol C retesti |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir.

### 2.2 Biyobelirteç (L1)
- **Tasevska 2021 (PMID 34036321):** 8-gün 24uSF↔15-gün total şeker r=0.68; 4-tekrar kalibre r=0.76/MSPE 0.17 (Fig 2C/Tab 3) — 24h altın.
- **Tasevska 2023 (PMID 37030594):** PM/EVE 2-void spot↔24uSF partial r=0.76; spot-kalibre alım↔gerçek r=0.50/MSPE 0.50 (Tab 4/Tab 5) — spot tavan, 24h'in altında.
- **Ahern 2024 (PMID 38474737):** ad-lib vending r=0.34 (normal-BMI 0.66, fazla-kilolu 0.07); model R²=0.31, yağ% negatif prediktör; BMI/yağ% korelasyon null — alım izlenir, adipozite izlenmez (1156).

### 2.3 Normal-doz RKÇ (L2 + L4)
- **Angelopoulos 2016 (PMID 27023594, D2/E1, n=267, %9E, 10hf):** bel +0.57cm, kilo +0.85kg, TG +10mg/dL, KB düşüşü — tümü zaman-etkisi (grupxzaman p>0.05); tek istisna HFCS-TG yazar-şüpheli (büyük-SEM). Abstract TG birim-hatası (~10 kat, Tablo 2 ile çelişir). Süt-taşıyıcı confound; ITT yok; K9 registry-uyumu doğrulanmadı (1157). Tam-metin OA + suppl-yok (hasSuppl:N).

### 2.4 TG/VAT istisnası (L3)
- **Stanhope %25E (PMID 19381015):** VAT/postprandiyal-TG ayrışması + kilo-null (çift-yönlü istisna, süpra-düzey).
- **%9E Angelopoulos:** kilo-null+TG-null; orta-doz sükroz kayıtları K8-mutlaksız/sükroz-confound'lu → TG/VAT-sinyali kilodan-bağımsız genellenmiyor, %25E-istisnası normal-doza inmiyor (1158; van Oeteren/Rodrigues/Kawakami/Cheng taslak-borçlu).

### 2.5 K5 sentezi + falsifikatör hükmü
- **K5a 7-kayıt:** Sievenpiper/Evans/Dolan-FDA/Lowndes/Joosen/SOLNAS-Campbell-suppl — Kapı-A/B/C/D/E hepsi null (1159).
- **K5b Kol C:** obezite-köprüsü YOK; Koene 2026 +0.37kg p=0.12 NS, Kazierad 2021 +0.83kg NS (IHL düşüşüne rağmen); 44 insan poliol kaydının tamamı diyabetik-mikrovasküler (1160).
- **Falsifikatör:** fruktoz-ölüm kolu İKİNCİ kez üretildi (T284'te tetikleyici, T287'de izin-verici) → H03 belirteç düzeyine indi (1161). Z-skorları değişmedi (Z5 − aynen); değişen nitelik, skor değil.

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **TUTTU** | 24h valide (r=0.68–0.76), spot tavan (r=0.50); adipozite-öngörüsü yok (Ahern BMI null) |
| Ö2 | ✅ **TUTTU** | Angelopoulos Fig-düzeyinde null (grupxzaman tüm sonlanımlarda p>0.05); korkulan TG-gölgesi yazar-şüpheli çıktı |
| Ö3 | ⚠️ **KISMEN** | %25E-istisnası sağlam ama normal-doza inmedi; orta-doz kayıtları confound'lu — genelleme yok |
| Ö4 | ✅ **TUTTU** | 7-kayıtlık null zinciri; en güçlü aleyhte-lehte çifti (Gama/Stanhope) aynı turda kayıtlı |
| Ö5 | ✅ **TUTTU** | Obezite-köprüsü yok; karaciğer-köprüsü var (köprü kiloya geçmez) |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korkum boşa çıktı — Angelopoulos temiz null; TG-gölgesi dağıldı |
| Kendi hatam | — | Bu turda plan-PMID hatası yapmadım (T285 dersi: aday PMID'ler Europe PMC batch-doğrulamasından geçecek) |

## 4. YENİ İDDİALAR (1156+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1156 | Tasevska 24h r=0.68–0.76 / spot r=0.50; Ahern alım r=0.34, adipozite null | D1/E1 | katkılı / etkisiz | kanıtlı |
| 1157 | Angelopoulos %9E-10hf: tüm grupxzaman p>0.05 (HFCS-TG yazar-şüpheli) | D2/E1 | etkisiz (normal-doz) | kanıtlı |
| 1158 | Stanhope-%25E istisnası normal-doza inmez; orta-doz confound'lu | D1-D2/E2-E3 | katkılı (istisna) | olası |
| 1159 | 7-kayıtlık null zinciri (Dolan-FDA + SOLNAS-Campbell dahil) | D1-D3/E1-E3 | korele (aleyhte) | olası |
| 1160 | Kol C obezite-köprüsü yok (Koene +0.37 NS, Kazierad +0.83 NS) | D1+D3/E1 | necessary (negatif) | olası |
| 1161 | T287 kapanış: H03 izin-verici kolu da öldü → belirteç | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA betiği çalıştırılmadı; 1156-1161 sayıları birincil Fig/Tab'lardan (Angelopoulos Tab 1-3; Tasevska Fig 2C/Tab 3-5; Ahern Tab 2-3/Fig 1). VA-188 raporu YOK (açık VA, hesaplama yok) → alıntılanmadı. 44-insan-poliol 'tamamı mikrovasküler' hükmü K5b taramasına dayanır (tek-ajan taraması, tam-kapsam değil).

## 5. AÇILAN BORÇLAR
- (swarm dönüşünde; yeni VA açılmayacak ilkesi — borç VA-188'e not düşülür)
- Sınır notu: S01.22 peer kayıtları (T286) bu turun hükümlerine girmez; hidrojen-nefes-testi alıntılanmaz.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py --check`; `python -m pytest tests/ -q`; `kontrol.ps1` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı.
