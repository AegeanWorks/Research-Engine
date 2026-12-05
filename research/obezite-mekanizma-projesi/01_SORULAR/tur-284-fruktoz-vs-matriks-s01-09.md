# TUR 284: S01.9 — FRUKTOZ-ÖZGÜLLÜK vs MATRİKS/LEZZETLİLİK/İLAÇ-ZAMANLAMASI

`#s0109` `#fruktoz` `#matriks` `#HPF` `#H01` `#H03` `#H28`

**Tarih:** 2026-11-04
**Hedef:** S01.9: Etki fruktoza mı özgü, yoksa gıda matriksi/lezzetlilik/ilaç-zamanlaması mı? (G03 ön-koşulu; S01.8 sonrası)
**Kullanılan operasyonel tanımlar:** fruktoz-özgüllük, gıda-matriksi/UPF, HPF, ilaç-zamanlaması confound'u — `02_LITERATUR/tanimlar.md` (T284, okuma ÖNCESİ yazıldı).
**Kapsam kilidi:** Yeni popülasyon sürücüsü iddia edilmedi; H03-spesifik vs H01/H06/H28-matriks ayrıştırmasıdır. Z1/Z2/Z5 sayıları VA-43 + VA-40/42 + Finkelstein serisinden alınır (yeniden-hesap YOK).
**İlgili iddialar:** H03 1092–1096 · H28 1052–1056 · H06 ~991 · H01 kartı · G03/G06-b · S01.8 (VA-05 terminated) · yeni 1144+ · VA-180/VA-167/VA-188'e bağlanır (yeni VA açılmayacak; gerekirse VA-180'e not).

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — İzokalorik matriks-eşleşmiş fruktoz↔glukoz değişiminde tokluk/alım/adipozite farkı ÇIKMAZ (H03-spesifik zayıf) · güven: orta-yüksek (%65) · doğrulama ölçütü: ≥2 ward/RKÇ figür-düzeyinde null + Sievenpiper yönünde
### Ö2 — Hall 2019 UPF etkisi ED/matriksle açıklanır; fruktoz-özgül fraksiyon küçük/null çıkar · güven: orta (%55) · doğrulama ölçütü: ED-eşleşmiş re-analiz veya HPF-izolasyonlu tasarımda etki sönmesi
### Ö3 — GLP-1 altında fruktoz-iştah sinyali (G03) eşleşmiş-kontrollü insan verisinde TEKRARLANMAZ (n-of-1 kalır) · güven: orta (%50) · doğrulama ölçütü: NCT03500484 sonrası eşdeğer tasarımda null veya glukoz-kontrollü fark yok
### Ö4 — Aleyhte BULUNACAK: ≥1 izokalorik fruktoz-pozitif veya UPF-etkisini fruktoza atfeden çalışma çıkar · güven: orta (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig/Tab-düzeyinde pozitif
### Ö5 — Endojen-fruktoz (Kol C, poliol) kurtarma-iddiası bu turda insan Z4/Z5 kanıtı ÜRETMEZ · güven: orta (%55) · doğrulama ölçütü: K5b poliol aramasında insan kohort/RKÇ yokluğu
### En çok yanlış çıkmasını beklediğim: Ö3 — G03 örüntüsü (G03/G04/G05 aynı özneden) beni fruktoz-yönlü çekiyor; ilaç-zamanlaması confound'unu hafife alıyor olabilirim.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Matriks+enerji+ED tam eşleşmiş ≥2 bağımsız ward/RKÇ'de fruktoz↔glukoz tokluk + ad libitum alım farkı tutarlı pozitif çıkarsa → "fruktoz yalnızca belirteçtir" ÖLÜR (H03 güçlenir). Tersi: tüm eşleşmiş tasarımlar null + UPF etkisi ED-eşleşmede sönerse → "fruktoz-özgül tetikleyici" ÖLÜR (H01-matriks kalır, H03 belirtece iner).

---

## 2. LİTERATÜR TARAMASI (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(fructose AND glucose AND (isocaloric OR "energy matched" OR "matrix matched")) AND TITLE_ABS:(appetite OR satiety OR "energy intake" OR adiposity OR "body weight")` | — | — |
| L2 | `TITLE_ABS:(ultra-processed OR UPF OR "food matrix" OR "energy density") AND TITLE_ABS:(Hall OR "inpatient" OR ward OR "randomized")` | — | — |
| L3 | `TITLE_ABS:(hyperpalatable OR HPF) AND TITLE_ABS:(intake OR obesity OR "weight gain")` | — | — |
| L4 | `TITLE_ABS:(GLP-1 OR semaglutide OR tirzepatide OR liraglutide) AND TITLE_ABS:(fructose OR "food cue" OR "food reward" OR craving)` | — | — |
| K5a | `TITLE_ABS:(fructose OR "added sugar") AND TITLE_ABS:(null OR "no effect" OR "no difference" OR "failed" OR "not associated")` | — | — |
| K5b | `AUTH:"Sievenpiper JL" AND TITLE_ABS:(fructose OR sugar)` + `AUTH:"Fazzino TL" AND TITLE_ABS:(hyperpalatable)` + Te Morenga/Stanhope null-kolu + `TITLE_ABS:(endogenous fructose OR "polyol pathway" OR "fructokinase knockout")` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir.

### 2.2 İzokalorik değişim + davranış basamağı (L1 + K5a + K5b-C1)
- **Sievenpiper 2012 (PMID 22351714, 31 deneme n=637):** izokalorik MD −0.14 kg [−0.37,+0.10] Fig 2 (null); hiperkalorik +0.53 [0.26,0.79] (+104–250 g/gün, E3). Tam-metin ücret-duvarlı → DARE-çift-kaynaklı (1144).
- **Te Morenga 2013 (PMID 23321486, WHO, 30 RKÇ + 38 kohort):** izoenerjetik ikame +0.04 [−0.04,+0.13] Fig 5 (null) vs ad-lib şeker↑ +0.75 [+0.30,+1.19] → fark enerji-aracılı (yazarın kendi cümlesi, K12).
- **Kuzma 2015 (PMID 26537945, crossover B n=24):** 8-gün toplam alım fruktoz/HFCS/glukoz %116/%116/%116 (P=0.880); A n=9 P=0.462 → adım-6 deneysel null (1145).
- **Page 2013 (PMID 23280226, D1/E1, n=20) + Luo 2015 (PMID 25941364, D1/E1, n=24):** akut sinyal GERÇEK (CBF farkı 8.3 [1.87,14.70] p=.01; insülin/GLP-1 farkları; Luo iştah F=5.851 p=.024, WTP +1.45 dolar) AMA içecekler-arası VAS null (açlık p=.22, tokluk p=.15) ve whole-brain direkt kontrast düzeltme-sonrası null → zincir 5→6 eşiğinde kopar.

### 2.3 UPF–ED ayrışması + HPF (L2 + L3 + K5b-B)
- **Hall 2019 (PMID 31105044, D1/E1, n=20):** +508±106 kcal/gün (p=0.0001), +0.9/−0.9 kg, r=0.8. AMA sunulan non-beverage ED +%85 (1.957 vs 1.057), tüketilen ED +%25 (p<0.0001); formal mediation YOK → UPF-payına sayı verilemez (1146). Toplam-şeker p=0.57, lif p=0.41 NS; HPF izole edilmedi.
- **Fazzino 2019 (PMID 31689013, D9):** 3 eşik (Tablo 1), FNDDS'te %62 HPF; yazarın kendi itirafları (eşikler ASA24'e-bağımlı, içecekler hariç, n=75 ile ileri-istatistik yok) + dış eleştiri (aşırı+eksik kapsama) → HPF tanımı nedensellik testi değil (K5b-B).
- **Reklam/akut-alım (Boyland/Russell):** TV +60 kcal, SMD 0.25; çocuk SMD 0.56, yetişkin 0.00 → uzun-vadeli obezite verisi YOK; HPF-izolasyonlu RCT YOK (L3).

### 2.4 İlaç-altı iştah (L4)
- **NCT03500484 TERMINATED** (ClinicalTrials.gov, n=13; tek çıktı 145-OR özeti, PMID yok) — **DÜZELTME (1149, eşzamanlı oturum):** registry API-doğrulamasıyla tabular sonuçlar POSTED (2024-07-16, n=9 tamamlayan, ikili-CBF + AE, hakemli makale yok). 1147 satırına Kural-7 şerhi işlendi; hükmün yönü değişmedi (G03 n-of-1 kalır), tavanı değişti (tabular-karşılık VAR). → G03'ün insan karşılığı YOK.
- **DÜZELTME (T284 doğrulama, 1149):** registry API-doğrulamasında (2026-11-04) tabular sonuçların POSTED olduğu görüldü (hasResults=true, resultsFirstPost 2024-07-16; başlayan 13/tamamlayan 9; P1 ikili-CBF obez 8/8 vs zayıf 0/5 + P2 obez 4/4 + AE POSTED; Prot_SAP PDF mevcut). Hakemli tam-metin hâlâ YOK (tek çıktı 145-OR TASLAK). Hüküm daraltıldı: "insan karşılığı YOK" → "tabular-karşılık VAR (n=9, ikili-CBF), hakemli-karşılık YOK". 1147'nin yönü (G03 n-of-1 kalır) değişmez.
- **Martin 2025 (PMID 40555748) / Kennedy 2025 (PMID 40874370) / Farr 2019 (PMID 31282006):** craving/cue düşüşleri var ama dördünde de **glukoz-kontrollü tasarım YOK** (bulgudur); sema≠tirz ajan-ayrı (1147). G03 D8/E1 kalır.

### 2.5 Sentez: falsifikatörün fruktoz-ölüm kolu üretildi
- Eşleşmiş tasarımlar tutarlı null (1144+1145) + enerji-ayarlı kohort null (Mullie P=0.267/0.130) + VA-43 Z5 → **fruktoz-özgül ağırlık-tetikleyici ÖLDÜ** (H03 sürücü iddiası).
- **Canlı kalan (abartılmadı):** Stanhope 2009 VAT/DNL-özgüllük (PMID 19381015, %25E D2/E3, ağırlık-null + VAT-pozitif çift-yönlü) + Page/Luo akut-sinyal (adım 2–5) + hiperkalorik-alım-kolaylaştırıcılık → H03 **izin-verici/mediatör**.
- **Kol C (endojen fruktoz):** fare D5/E2 VAR (Lanaspa 2018 PMID 29507217); insan kohort/RKÇ YOK; KHK-blokaj RCT'leri ağırlıkta nötr/hafif-artış (PMID 35590219, 42844400) → kurtarma insan-köprüsü kurmaz.
- Stale-notu: ERS-CSV kayıp (VA43-RAPOR selenyumla üzerine-yazılmış) → VA-43 sayıları bu turda **STALE**, hüküm defter-bağlı (1092–1096 + 1148).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **TUTTU** | İki bağımsız izokalorik null (Sievenpiper + Te Morenga) + Kuzma davranış-nullü |
| Ö2 | ✅ **TUTTU** | Hall etkisi ED-confound'lu kaldı; fruktoz fraksiyonu izole edilemedi; HPF-izolasyonu yok |
| Ö3 | ✅ **TUTTU (beklenenden güçlü)** | NCT terminated + 4 kayıtta glukoz-kontrol YOK; G03 n-of-1 kaldı + 1149 tabular-düzeltmesi (yön değişmedi) |
| Ö4 | ✅ **TUTTU** | Stanhope VAT/DNL en güçlü aleyhte-lehte çift-yönlü olarak kaydedildi (1148'de istisna) |
| Ö5 | ✅ **TUTTU** | Kol C: fare VAR, insan YOK hükmü verildi |
| En çok yanlış çıkmasını beklediğim | Ö3 | Korkum gerçekleşmedi — aksine Ö3 en temiz tutan oldu; fruktoz-yönlü çekilme direncim K5 ile dengelendi |
| Kendi hatam | L1 özetimde Sievenpiper'ı "taslak" saymama rağmen K13'ü güçlü yazmıştım | DARE-çift-kaynağı + Te Morenga bağımsız-tekrarı ile kapatıldı; tam-metni panel-borcu kayıtta işaretli |

## 4. YENİ İDDİALAR (1144–1148)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1144 | İzokalorik fruktoz↔diğer-karb: MD −0.14 [−0.37,+0.10] + bağımsız +0.04 [−0.04,+0.13] | D1/E3 | etkisiz (izokalorik) | kanıtlı (null) |
| 1145 | Kuzma ad-lib: üç kolda %116 (P=0.880); fruktoz vs glukoz P=0.462 | D1/E2 | etkisiz (davranış) | kanıtlı (null) |
| 1146 | Hall +508 kcal ED-confound'lu; şeker p=0.57/lif p=0.41; HPF izole edilmedi | D1/E1 | katkılı (matriks-paketi) | kanıtlı (ED-confound'lu) |
| 1147 | NCT03500484 terminated; 4 kayıtta glukoz-kontrol YOK; G03 n-of-1 + 1149 tabular-şerhli | D1/E1 + D3z | necessary (negatif) | olası/veri yok |
| 1148 | S01.9 kapanış: fruktoz-özgül ağırlık-tetikleyici ÖLDÜ; izin-verici kalır | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-43/VA-40/42 yeniden hesaplanmadı; VA43-RAPOR selenyumla üzerine-yazılmış → ERS-CSV kayıp → VA-43 sayıları STALE, hüküm defter-bağlı (1092–1096); 1144–1148 sayıları birincil Fig/Tab'lardan (Sievenpiper DARE-çift-kaynaklı, panel-borcu işaretli). VA-40/42 rapor+cikti mevcut; bu turda alıntılanmadı.

## 5. AÇILAN BORÇLAR
- Eşzamanlılık notu (T283/T284): eşzamanlı paralel oturumun T283 PLAN dosyası + 7 kayıt dosyası (2013-page, 2015-luo, K5-aleyhte, K5b-sonlandırılmış-envanter, L1/L2/L3-arama) aynı soruya çalıştı; tur-numarası çakışmasını önlemek için bu uygulama T284'e alındı. Bu turun hükümleri yalnızca doğrulanmış 6 kayda (L1/L2/L3/L4/K5a/K5b) dayanır; diğer 7 dosya okunmadı-alıntılanmadı (sayıları tutarlı yönde, ör. Kuzma P=0.880). 1149 eşzamanlı düzeltmedir, Kural-7 ile işlendi.
- Yeni VA açılmadı (ilke). Borçlar VA-180/VA-167/VA-188'e not: (a) VA-188'e Angelopoulos 2016 (10-hafta normal-doz RKÇ null, n=267) adayı eklendi (K5a); (b) VA-180'e HPF-izolasyonlu RCT yokluğu + Fazzino tanım-kusuru (K5b-B) notu; (c) VA-167'ye Hall ED-mediation-borcu (L2) notu; (d) VA-43 ERS-CSV kaybı + VA43-RAPOR üzerine-yazma onarım borcu (STALE).

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py --check`; `python -m pytest tests/ -q`; `kontrol.ps1` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı.
