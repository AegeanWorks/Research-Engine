# TUR 336: VA-170 — PFAS SERUM-TRENDİ + PROSPEKTİF-ADİPOZİTE BAĞI (H12-SÜRÜCÜ-KOLU)

`#VA-170` `#H12` `#PFAS` `#PFOA` `#trend`

**Tarih:** 2026-11-04
**Hedef:** VA-170 — H12'nin (PFAS) popülasyon-bacağı: serum-trendi + eklemli-seri + prospektif-adipozite + yeni-nesil-PFAS. T254 omurgası (PFAS-mekanizma) yeniden okunmaz; bu tur trend-avı + prospektif-av + 2024-26-güncelleme + K5-aleyhte (Liu-2018-tipi dahil) + registry/panel/konfounderdan ibarettir.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK (stale riski yok). H-kartı/enventer satırı YALNIZ Z-değişirse. T254 omurga kayıtları yeniden okunmaz; aynı Fig'e ikinci iddia numarası yazılmaz. **Kesitsel≠prospektif:** kesitsel-NHANES-sinyal kohort-kanıtı DEĞİL. **Geri-alım-tavanı:** kilo-veren-kohortta geri-alım ≠ insidans. **Eklemli≠ayrı:** ayrı-yayınlanan trendler eklemli-analiz DEĞİL. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** T254 bloğu · H12 kartı · Ç-42 · yeni 1318+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Eklemli-PFAS-serisi
- **Operasyonel tanım:** Aynı-popülasyon/aynı-dönemde PFAS-serum-konsantrasyonu + adipozite-ölçümünün birlikte modellendiği seri (joint-model veya paralel-trend-karşılaştırması, dönem-örtüşmeli).
- **Ölçüm:** İki-trendin dönemi + örtüşme-penceresi + birlikte-model-sonucu; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Ayrı-yayınlanan trendlerin yan-yana-konması eklemli-analiz DEĞİL (tavan: görsel-makas).

### Prospektif-PFAS-adipozite
- **Operasyonel tanım:** PFAS-maruziyeti (serum/idrar) ölçülmüş, sonlanımı BMI/yağ-kütlesi/kilo-değişimi olan prospektif-kohort/izlem (geri-alım-kohortları dahil ama tavanlı).
- **Ölçüm:** Maruziyet-matrisi + sonlanım + izlem-süresi + tasarım-yönü; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Geri-alım-kohortu (POUNDS-Lost-tipi) insidans-kanıtı DEĞİL (tavan: geri-alım-tavanı); kesitsel-kohort prospektif DEĞİL.

### Geri-alım-tavanı
- **Operasyonel tanım:** Kilo-vermiş-kohortta PFAS × geri-alım ilişkisi, genel-popülasyonda PFAS × obezite-insidansı iddiasına taşınamaz; ayrı-satırda tutulur.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Eklemli PFAS-serum + obezite-trend-serisi YOK çıkar · güven: yüksek (%70) · doğrulama ölçütü: seri-taraması kayıtlı sonucu
### Ö2 — 2024–26 PFAS-adipozite prospektif-güncellemesi boş döner · güven: orta (%55) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö3 — Yeni-nesil-PFAS insan-adipozite verisi çıkmaz · güven: orta (%60) · doğrulama ölçütü: kimyasal-taraması
### Ö4 — Aleyhte BULUNACAK: PFAS × kilo-alım/geri-alım prospektif-sinyali · güven: orta (%40) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — PFAS-düşüş + obezite-artış makası sayısallaştırılır · güven: orta-yüksek (%65) · doğrulama ölçütü: trend-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 — Liu-tipi sinyal zaten literatürde var.
### Taban-oran tahmini: EDC-kapanış sınıfı (ilk kez); Ö4-kalibrasyonu %40 (ajan-sınıfı sinyal-verir).
### FALSİFİKATÖR: Eklemli-seri-sıfır + prospektif-sinyal-sıfır → "H12-sürücüsü" ÖLÜR (VA-170 yapısal-veri-yok ile kapanır). Tersi (prospektif-adipozite-sinyali): AJAR (T335 kalıbı; replikasyon + doz-trend borcu).

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web + ClinicalTrials.gov/NHANES, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(PFAS OR "perfluoroalkyl" OR PFOA OR PFOS) AND TITLE_ABS:(trend OR "time series" OR NHANES OR serum) AND TITLE_ABS:(2000 OR 2010 OR 2020 OR decline OR decrease)` | 492 (ilk-25 + 2 Fig-trend) | Botelho-%74/%87 + Pan-n=13.887; eklemli 0 |
| L2 | `TITLE_ABS:(PFAS OR PFOA OR PFOS) AND TITLE_ABS:("weight gain" OR "weight regain" OR BMI OR obesity OR adiposity) AND TITLE_ABS:(prospective OR cohort OR longitudinal)` | 179 (7 üçlü-kohort) | Liu-2018 + Cardenas-2018 + 5 prenatal-abstract |
| L3 | 2024–2026: (GenX/HFPO-DA/short-chain) × adipozite | 441/263/68-iz | 0 Fig-insan (hayvan/bitki/plasenta) |
| K5a | En-güçlü-pro (Liu + güncellemeler + kesitsel-en-güçlü) | G.Liu-Fig + Cardenas-Fig + Geiger-TASLAK | Tez YIKILMADI (AJAR): tavanlı-sinyal |
| K5b | ClinicalTrials.gov + NHANES-paneli | NCT00072995 + NCT07836023-ilgili; panel analit-taşır | Eklemli-yok; PF-ilaç elendi |
| K5c | Yarılanma-ömrü + ikame + eş-maruziyet + PFOA-2015/Stockholm-2019 | PFOA-2,1-10,1y/PFOS-3,3-27y/PFHxS-4,7-35y | Kısa-zincir gün-hafta |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va170-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T254 omurgası yeniden okunmaz — zincir o makalelerden birine varırsa mevcut iddia-no'ya bağlanır, yeniden çıkarım yazılmaz.

### 2.2 Serum-trendi + eklemli-seri (L1+K5b)
- **Trend-var + eklemli-sıfır (kayıt: va170-pfas-serum-trend, TASLAK-ağırlıklı + REST-Fig):** Botelho-2025 (1999→2017-Mar2020: PFOA-%74, PFOS-%87) + Pan-2024 (n=13.887: PFOA-4,5→1,4ng/mL, PFOS-%83-87). Eklemli-analiz (joint-model) 0 — ayrı-trendler eklemli-değil → 1318.
- **Registry/panel (kayıt: va170-registry-konfounder, TASLAK-ağırlıklı):** Kimyasal-TBT/obezite-kaydı-yok-örneği gibi kimyasal-PFAS/obezite-RKÇ kaydı yok (NCT00072995 Liu-kaynağı + NCT07836023-ilgili); NHANES-paneli analit-taşır (1999-2000 11-analit; 2017-20 ~17-analit) ama antropometri-eklemli-yok → 1318 (ikinci yarısı) + takvim-notu (PFOA-2015-faz-out, Stockholm-2019).

### 2.3 Prospektif-bağ + yeni-nesil (L2+L3+K5c-konfounder)
- **Prospektif-sınıf (kayıt: va170-pfas-prospektif-bag, TASLAK-ağırlıklı + Fig-adaylar):** 179-isabette üçlü-taşıyan 7 kohort (Viva/Boston-Birth/Odense/Faroe/MIREC + Liu + Cardenas). Liu-2018 doğrulandı (kadın-regain PFOS-PFDA Ptrend-0,006-0,03); geri-alım ayrı-satırda (Grandjean-2023/Teen-LABS); kesitseller elendi (KoNEHS/CHMS) → 1319-bağlamı.
- **Yeni-nesil-sıfır (kayıt: va170-genx-yeni-nesil, TASLAK):** 441/263/68-izde GenX/HFPO-DA-insan-adipozite-Fig 0; kısa-zincir-vekil karışık/null (Beck-DXA/Kaplan-GWG/Sun-fenotip Fig-açılmadı); ikame-notu (PFOA-2006-15→GenX-2009; NHANES-legacy-%16-87-düşüş) → 1320.

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a (kayıt: va170-k5a, adversarial Fig-düzeyi):** En-güçlü ikili: G.Liu-2018 (kadın-T3-T1 +1,7-2,2kg; 0-6ay-kayıp-null; erkek-null; RMR-baskılanması-eşlikli) + Cardenas-2018 (plasebo-doubling +1,80kg/9yıl; yaşam-tarzı-null). Omurga-bağlantısı temiz: P.Liu-RR1,25=1002'de kayıtlı; G.Liu 1005-Bennett-üzerinden-dolaylı (aynı-Fig-ikinci-sayı-yok). Geiger-OR-2,73 TASLAK-kesitsel (kural-dışı). **Tez YIKILMADI (AJAR):** insidans-kohortu YOK; sinyal geri-alım-tavanlı.
- **Falsifikatör hükmü: İKİNCİ AJAR (T335 kalıbı).** Killer-ateşlenmedi (sinyal-var: 1319); revival-kısmen (eklemli-sıfır: 1318; yeninesil-sıfır: 1320). **VA-170 AJAR kalır** (1321); H12 Z-tablosu değişmez (1002-heterojen/1005-sınırlı aynen). İstenen: insidans-kohortu + eklemli-seri (borç VA-170'te açık).

## 3. K13 SONUCU (swarm dönüşünde)

| Ö1 (eklemli-seri yok) | ✅ **TUTTU** | Joint-model 0; makas sayısal (Pan-403-TASLAK-notuyla) |
| Ö2 (güncelleme-boş) | ✅ **TUTTU** | Fig-insan-kohortu 0 (abstract-küçük/karışık) |
| Ö3 (yeninesil-sıfır) | ✅ **TUTTU** | GenX-Fig 0; kısa-zincir-vekil karışık |
| Ö4 (aleyhte bulunacak) | ✅ **TUTTU** | İkinci temiz Ö4: G.Liu + Cardenas Fig-düzeyi (tavanlı) |
| Ö5 (makas-sayısal) | ✅ **TUTTU** | PFOA-%74/PFOS-%87 + Pan-n=13.887 |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korku yersizdi — geri-alım-sinyali eklemli-seri-değil |
| Kendi hatam | — | Bu turda plan-hatası yapmadım; beş-öngörünün-beşi-tuttu (ilk kez — kalibrasyon notu) |

## 4. YENİ İDDİALAR (1318+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1318 | Makas-sayısal + eklemli-sıfır (Botelho-%74/%87 + Pan-n=13.887) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1319 | Cardenas-plasebo-doubling +1,80kg/9yıl (yaşam-null); G.Liu-1005-çizgisi | D3/E1 | korele (tavanlı) | kanıtlı (prospektif-iki-kohort) |
| 1320 | Yeninesil-sıfır; panel-eklemsiz; Geiger-TASLAK-kesitsel | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1321 | T336 ara-hüküm: VA-170 AJAR; H12 ne öldü ne dirildi | D9 | korele (ajar) | belirsiz (tavanlı-sinyal) |

Stale-check: VA-170'e betik/rapor YOK (stale borcu yok); T254 omurgasına hüküm-değişikliği yok (1002/1005 aynen; yalnızca zincir-bağlantıları). Peer kayıtları alıntılanmadı. Taslak kayıtlar (trend/prospektif/yeninesil/registry) iddia-üretmedi; K5a-Fig'i 1319'u taşıdı (G.Liu-aynı-Fig-ikinci-sayı-yok).

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-170'e not düşülür.
- AI-START-HERE "Sonraki görev" satırındaki bayat maddeler (VA-77 T194-kapalı; VA-162/163/164/165/166 T310/325-328'de; VA-168/169 T306/308'de işlem gördü) — liste temizliği ayrı bakım-turunda.

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)
- `pmid.ps1 5 PMID`: **5/5 bulundu, 0 geri çekilmiş** (39848516, 38787093, 29438414, 30646133, 33223205).
- `uret.py`: **TAMAM** (1319 tekil, max 1321, 3 chunk + 2 indeks yazıldı; kayıpsızlık testi geçti).
- `sentez_uret.py`: **[OK]** 1319 satır → 1205 verified, 114 backfill; 3 dosya.
- `python -m pytest tests/ -q`: **10 passed, 149 subtests passed** (test_sentez T336-satırı eklendi: 1319/1205/722).
- `kontrol.ps1`: §1/§1b/§2/§3/§4/§4.5/§11/§12/§13 ✅; toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162; T303'ten beri sabit bileşim, bu turdan yeni SORUN yok).
- `aikit.py check`: önce guidelines FAIL (codebase_map stale — yeni dosyalar) → `update_knowledge_base.py` ile onarıldı → **4/4 PASS**.
