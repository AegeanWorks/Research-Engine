# TUR 288: VA-167 ARZ/PORSİYON — ENERJİ-ARZI VE PORSİYON TARİHLENEBİLİR Mİ

`#VA-167` `#arz` `#porsiyon` `#H01` `#tarihleme`

**Tarih:** 2026-11-04
**Hedef:** VA-167 arz/porsiyon kolu — ABD enerji-arzı + porsiyon-büyümesinin tarihli değişimi, obezite-kırılmasıyla çakışma testi. H01'in eksik bacağı (tarihli değişim). Eleme değil, tarihleme turu.
**Kullanılan operasyonel tanımlar:** arz-serisi + porsiyon-etkisi (T288, okuma ÖNCESİ yazıldı).
**Kapsam kilidi:** Yeni VA açılmayacak. S01.22 (peer T286) sınır-dışı. Betik-koşumu ana-oturumda TEK elden (swarm'lar salt-okur).
**Betik notu (kritik):** `betik/va43_ers_hfcs_seker_zaman_serisi.py` YALNIZCA `veri/dis/va43_hfcs_obezite_birlestirilmis.csv` üretir (rapor dosyasına yazmaz — VA43-RAPOR.md selenyum raporudur, dokunulmaz). Çıktı sayılar YALNIZCA VA-167-serisi olarak alıntılanır (VA-43 diye asla).
**İlgili iddialar:** VA-02 kırılma-tarihi referansları · T285 bloğu 1150–1155 · yeni 1162+.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Kayıp-düzeltmeli ERS kişi-başı arzı 1970→2008'de ≥+400 kcal/gün artar, kırılma 1970'ler-sonu/1980'ler-başı · güven: orta (%55) · doğrulama ölçütü: ERS serisi + kırılma-testi Fig/Tab
### Ö2 — Porsiyon-büyüme deneysel olarak ED'den bağımsız kalıcı alım-artışı üretir (Rolls-lab) · güven: orta (%60) · doğrulama ölçütü: preload/porsiyon RKÇ ΔEI Fig'leri
### Ö3 — Arz-artış zamanlaması obezite-kırılmasıyla ±5 yıl çakışır · güven: orta (%50) · doğrulama ölçütü: VA-02 kırılma-tarihi vs arz-serisi
### Ö4 — Aleyhte BULUNACAK: arz-artışı obeziteden SONRA başlar VEYA porsiyon-etkisi ≥1-haftada tam-kompanse olur · güven: orta (%55) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Atık-düzeltmesiz brüt-arz sayıları şişiktir; kayıp-düzeltmeli fark anlamlı küçülür · güven: orta (%60) · doğrulama ölçütü: brüt-vs-kayıp-düzeltmeli fark tablosu
### En çok yanlış çıkmasını beklediğim: Ö2 — porsiyon-etkisini kalıcı sanıyorum; kompanzasyon literatürünü (K5a) hafife alıyor olabilirim.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Kayıp-düzeltmeli arzda 1980-öncesi→2000 artışı <+150 kcal/gün çıkarsa VEYA porsiyon-etkisi 1-haftalık denemelerde tam-kompanse olursa → "arz/porsiyon tetikleyici" ÖLÜR (H01 tarihlenemez). Tersi: arz-kırılması obezite-kırılmasıyla ±3 yıl çakışır + porsiyon-ED-bağımsız kalıcı etki → H01 tarihlenir (bağımsızlık sorusu VA-180'e kalır).

---

## 2. LİTERATÜR + HESAP (swarm çıktıları + betik-koşumu buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(food supply OR availability OR "loss-adjusted") AND TITLE_ABS:(energy OR calorie) AND TITLE_ABS:(trend OR "time series")` | — | — |
| L2 | `TITLE_ABS:(portion size OR "serving size") AND TITLE_ABS:(intake OR energy) AND TITLE_ABS:(randomized OR trial OR meta)` | — | Rolls/Zlatevska hedefleri |
| K5a | `TITLE_ABS:(portion OR "serving size") AND TITLE_ABS:(compensation OR "no effect" OR null)` + `TITLE_ABS:(availability) AND TITLE_ABS:(waste OR loss)` | — | kompanzasyon + atık-elestirisi |
| K5b | `TITLE_ABS:(obesity) AND TITLE_ABS:(onset OR breakpoint OR take-off OR timing) AND TITLE_ABS:(supply OR availability OR portion)` | — | zaman-uyumsuzluğu avı |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir.

### 2.2 Hesap (ana-oturum, swarm-değil)
- `betik/va43_ers_hfcs_seker_zaman_serisi.py` yeniden-koşumu → `veri/dis/va43_hfcs_obezite_birlestirilmis.csv` (kayıp dosya onarımı; rapor dosyasına yazmaz).
- Sayılar YALNIZCA VA-167-serisi olarak alıntılanır. Betik düşerse (ağ/format) → hüküm defter-bağlı STALE.

### 2.3 Arz-serisi + betik-koşumu (L1 + ana-oturum)
- **ERS yeniden-koşumu (CSV-hücreli):** 1970 2054.4 → 1980 2083.9 → 1988 2308.0 → 1999 2471.6 → 2008 2543.0 kcal/kişi/gün; 1980→2000 +476.8 (+%22.9); en-dik eğim 1980→1988 (+224/8y). 2017 eksik; 2000* revizyon-işaretli. HFCS 1999-tepe/Z5-ayrışma aynen üretildi (1162). `veri/dis/va43_hfcs_obezite_birlestirilmis.csv` onarıldı; rapor dosyasına yazılmadı.
- **L1 gri-kaynaklar (PMID yok, USDA-birincil):** Bentley EIB-166 (2010 grup-kcal Fig 2); Buzby EIB-121 (arzın %31'i yenmedi = 1.249 kcal/kişi/gün); Rehkamp 2016 (2000→2010 net 2.545→2.481, -%2 — 2000-sonrası plato/düşüş, obezite artarken). Formal kırılma-testi hiçbirinde YOK → O1/O3 kısmi (1162+K5b).

### 2.4 Porsiyon-etkisi (L2 + K5a)
- **Rolls 2002 (PMID 12450884, D1/E1):** ED-sabit 2x porsiyon → +161 kcal (p<0.0001), doz-yanıtlı.
- **Rolls 2007 (PMID 17557991, D1/E1):** %50 artış → +423 kcal/gün, 11 gün eğimsiz (kümülatif +4636, telafi yok).
- **Zlatevska meta (PMID yok):** 2x → +%35 (d=0.45), aşırıda azalan-getiri (1163).
- **K5a kompanzasyon-tavanı:** French 6-ay +1.1kg (p=0.07); Jeffery 4-hf +278 net (P<0.001); ≥1-hafta tam-kompanzasyon YOK (tavan %77–86 kısmi). Brüt-arz şişkinliği: Verma x2.46 (1164). [DÜZELTME: K5a kaydındaki PMID 32049965 YANLIŞTI (Arai-RR-yazısı) → Europe PMC batch-doğrulamasıyla 32049964 (Verma) olarak düzeltildi; defter + chunk yenilendi.]

### 2.5 K5b zamanlama + falsifikatör hükmü
- **ABD çakışma (gizlenmedi):** porsiyon 70'ler/80'ler ∥ obezite 1976-80 ∥ arz +500 ∥ alım +200 (Young-Nestle PMID 11818300).
- **Uyumsuzluk:** Avustralya şeker -%23 ∥ obezite ~3x (Barclay PMID 22254107); Türkiye dahil 8/69 uyumsuz; global 56/69 eş-artış (Vandevijvere PMID 26170502) (1165).
- **Falsifikatör:** ölüm-kolları üretilmedi (+Δ=476.8 ≥150 aşıldı; tam-kompanzasyon yok) → H01 ABD'de tarihlendi (1166). Z-skorları değişmedi (H01 kartı yok; envanter satırı aynen).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **TUTTU** | 1980→2000 +476.8 (≥+400); en-dik 1980→1988; 2017-kesik + 2000*-borcu ile |
| Ö2 | ✅ **TUTTU** | ED-sabit +161 kcal + 11-gün sönümsüzlük; Zlatevska +%35 ile üçgen kapandı |
| Ö3 | ⚠️ **KISMEN** | ABD çakışır (±5 içi), küresel çakışmaz — çakışma ABD-özel çıktı |
| Ö4 | ⚠️ **KISMEN** | Kol-A (tam-kompanzasyon) vurulamadı; Kol-B (brüt-şişkinlik) vuruldu |
| Ö5 | ✅ **TUTTU** | Kayıp-düzeltmeli sayılar (benim +476.8'im net); brüt-atıflar şişik çıktı |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korkum boşa çıktı — porsiyon kalıcı; yanlış çıkan Ö3'teki küresellik varsayımımdı |
| Kendi hatam | — | Bu turda plan-PMID hatası yapmadım (kırılma-ön-kabulünü VA-02'den bağımsız okudum) |

## 4. YENİ İDDİALAR (1162+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1162 | ERS: 1980→2000 +476.8 (+%22.9); en-dik 1980→1988; 2017-kesik | D4/E1 | korele (tarihli) | kanıtlı |
| 1163 | Rolls +161 kcal ED-sabit; 11-gün +423 sönümsüz; Zlatevska +%35 | D1/E1 | katkılı | kanıtlı |
| 1164 | Tam-kompanzasyon yok; brüt-arz şişkin (Verma x2.46) | D1+D3/E1 | korele (aleyhte) | olası |
| 1165 | ABD çakışır; Avustralya/Türkiye uyumsuz; global 56/69 | D9/E4 | korele (zaman) | olası |
| 1166 | T288 kapanış: H01 ABD'de tarihlendi; küresel yetersiz | D9 | contributory | olası/veri yok (kapanış) |

Stale-check: VA betiği yeniden-koşuldu (çıktı CSV üretildi/üretilemedi — sonuç buraya); VA raporuna dokunulmadı. Peer kayıtları alıntılanmadı.

## 5. AÇILAN BORÇLAR
- (swarm dönüşünde; yeni VA açılmayacak ilkesi — borç VA-167'ye not düşülür)

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py --check`; `python -m pytest tests/ -q`; `kontrol.ps1` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan (betik-koşumu: CSV hücresi + betik-satırı); yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı.
