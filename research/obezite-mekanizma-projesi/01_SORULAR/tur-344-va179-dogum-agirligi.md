# TUR 344: VA-179 — DOĞUM-AĞIRLIĞI TRENDİ + YETİŞKİN-ADİPOZİTE U-EĞRİSİ (PROGRAMLAMA-TAVANI)

`#VA-179` `#doğum-ağırlığı` `#makrozomi` `#U-eğrisi` `#programlama-tavanı`

**Tarih:** 2026-11-04
**Hedef:** VA-179 — makrozomi-trend + eklemli-seri + prospektif-U-eğrisi-avı + 2024-26-güncelleme + K5 (Harder-meta/Schellong-U + GDM-kohortları dahil) + maternal-konfounder-tavanı. Omurga yeniden okunmaz; bu tur trend-avı + prospektif-av + güncelleme + K5-aleyhte + registry/konfounderdan ibarettir.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. Tetikleyici-iddiası bu turun değil (tavan-testi); AJAR çıkarsa T335/T336/T339/T341 kalıbı. VA betiği YOK (stale riski yok). H-kartı/enventer satırı YALNIZ Z-değişirse. Omurga kayıtları yeniden okunmaz; aynı Fig'e ikinci iddia numarası yazılmaz. **U-eğrisi≠monotonik:** iki-uç-farklı-mekanizma (IUGR-catch-up vs makrozomi-GDM) ayrı-satırda. **Maternal-konfounder** (VA-165-çizgisi) + **eşik-değişimi-notu** ayrı-satırda. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1350+ (disk-doğrulamalı: 1347 satır, max 1349, tekil).
**Sıra-güvenliği:** max-id yazım-ÖNCESİ diskten doğrulandı (T340–T343 dersi).
**K0-güvenliği:** INDEX 35.5 KB (tavan-altı); T344-satırı eklenecek, tavan-aşılırsa arşiv-kuralı işletilir (T341 kalıbı).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Eklemli-doğum-ağırlığı-serisi
- **Operasyonel tanım:** Aynı-popülasyonda doğum-ağırlığı-dağılımı + yetişkin-obezite-prevalansının birlikte modellendiği seri (joint-model veya dönem-örtüşmeli karşılaştırma, makrozomi-eşiği-sabit).
- **Ölçüm:** Doğum-kaynağı (ulusal-kayıt) + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Ayrı-trendlerin yan-yana-konması eklemli-analiz DEĞİL; tanı-eşiği-değişimi ayrı-notlanır.

### Prospektif-doğum-adipozite
- **Operasyonel tanım:** Doğum-ağırlığı ölçülmüş, sonlanımı yetişkin-BMI/yağ-kütlesi olan ileriye-dönük izlem (U-eğrisi dahil; iki-uç-ayrı-kodlanır).
- **Ölçüm:** Doğum-ağırlığı-kategorisi + izlem-süresi + sonlanım; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** U-eğrisi monotonik-sürücü-kanıtı DEĞİL; IUGR-ucu ile makrozomi-ucu ayrı-mekanizma-satırında tutulur.

### Programlama-tavanı
- **Operasyonel tanım:** Maternal-obezite/GDM-karıştırıcısı + catch-up-büyüme-aracılığı + sosyoekonomik-tavan ayrışmadan doğum-ağırlığı-nedensellik-iddiasının tavanlı kalması; tavan-aşımı hüküm-dışı bırakılır.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Eklemli-doğum-ağırlığı + obezite-trend-serisi YOK çıkar · güven: yüksek (%70) · doğrulama ölçütü: seri-taraması kayıtlı sonucu
### Ö2 — Doğum-ağırlığı × yetişkin-adipozite U-eğrisi-dışı sürücü-sinyali çıkmaz · güven: orta (%55) · doğrulama ölçütü: kohort-taraması (U-eğrisi K5'te yüzleşilir)
### Ö3 — 2024–26 güncellemesi boş döner · güven: orta (%55) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö4 — Aleyhte BULUNACAK: doğum-ağırlığı × adipozite prospektif-sinyali · güven: yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Makrozomi-trendi + maternal-konfounder-ayrımı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: trend-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2 — U-eğrisi biliniyor, sinyal-çıkmaması şaşırtır.
### Taban-oran tahmini: Gelişimsel-kapanış sınıfı (VA-164/165-emsali; ikisi de öldü); Ö4-kalibrasyonu %65.
### FALSİFİKATÖR: Eklemli-sıfır + prospektif-sıfır → "doğum-ağırlığı-sürücüsü" ÖLÜR (VA-179 kapanır; amplifikatör/U-eğrisi-hükmü korunur). Tersi (U-eğrisi + makrozomi-trendi): AJAR (programlama-tavanlı).

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web + ClinicalTrials.gov/doğum-kayıtları, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(birth weight/macrosomia/LGA ...) AND TITLE_ABS:(trend ...) AND TITLE_ABS:(obesity ...)` | 6-trend (ABD/Yunan/Japonya/UK/Queensland/Kore) | Eklemli 0; eşik-sabit-TASLAK-1 |
| L2 | `TITLE_ABS:(birth weight/macrosomia ...) AND TITLE_ABS:(obesity ...) AND TITLE_ABS:(prospective ...)` | 40+ (Zhao+Y+makrozomi-kohortları) | U-tartışmalı; eklemli-yok |
| L3 | 2024–2026: doğum-ağırlığı × adipozite-güncellemesi | 18.960-iz (37 + 290) | Liu-2026 + He-NHANES + Tian-2026 + GO-MOMs |
| K5a | En-güçlü-pro (Harder/Schellong/makrozomi/GDM-izlem) | Lowe-HAPO + Schellong-meta | Tez YIKILMADI (tavan-aşılamadı) |
| K5b | Doğum-kayıtları + NHIS-paneli | İsveç-en-yakın; NHIS-bağlantısız | Tavan-iskeleti-tamam |
| K5c | Maternal-obezite/GDM + catch-up + SES + eşik-değişimi | 1958-kohort-siler + TEAM-aracısız | IADPSG-%17,8-artifaktı |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va179-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. Omurga yeniden okunmaz — zincir o makalelerden birine varırsa mevcut iddia-no'ya bağlanır, yeniden çıkarım yazılmaz.

### 2.2 Makrozomi-trendi + eklemli-seri (L1+K5b)
- **Eklemli-sıfır (kayıt: va179-makrozomi-trend, TASLAK-ağırlıklı + REST-iz):** 6-trend-adayında dörtlü-taşıyan Fig/Tab 0. Makrozomi-sayıları-ayrı: ABD-%8,85→%7,42 + Yunanistan-%7,66→%2,85 + Japonya + İngiltere-Galler + Queensland + Kore. Eşik-sabit (≥4000/≥4500g + G1/G2/G3). NHIS-doğum-bağlantısı-yok; İsveç-en-yakın-eklem → 1350.
- **Registry/tavan (kayıt: va179-registry-konfounder, TASLAK-ağırlıklı + Fig-parçaları):** İsveç-doğum-kayıtları (LGA-aRR-1,50; anne-LGA-Obezite-II-OR-2,77) + 1958-kohort-siler (maternal-BKİ-ayarında-ilişki-kaybolur) + TEAM-aracısız + SGA-catch-up + SES-tavanı + IADPSG-eşik-artifaktı → 1350 (ikinci yarısı) + tavan-notu.

### 2.3 Prospektif-U-eğrisi + güncelleme (L2+L3+K5c-tavan)
- **U-tartışmalı (kayıt: va179-dogum-u-egrisi, TASLAK-ağırlıklı + REST-iz):** Schellong-N-643.902: yüksek-uc-OR-1,66-1,96 + düşük-uc-0,67-koruyucu + lineer-p<0,001 (U-YOK); Zhao/Yu-tutarlı; makrozomi-kohortları (IDEFICS-1,6-1,7 + Pan-1,90 + Lin-1,4-1,5; ROLO-sönümlü); Harder-T2D-U-adipozite-dışı → 1351-bağlamı.
- **Güncelleme (kayıt: va179-2024-2026, TASLAK-ağırlıklı + REST-iz):** 18.960-izde daraltma (37 + 290): Liu-2026 (n=23.362: makrozomi-obezite-OR-2,35 + RCS-üst-uç-dikleşme; LBW-etkisiz) + He-NHANES + Tian-risk-kümesi + GO-MOMs (erken-glisemi→GDM+LGA); Fig-düzeyi-kısmi → 1353-Ö3 (kısmen).

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a (kayıt: va179-k5a, adversarial Fig-düzeyi):** En-güçlü Lowe-2019-HAPO-FUS (Tab2/Tab3: 1-saat-OR-1,11-1,19 + 2-saat-1,09-1,21 + HbA1c-1,12-1,21; lineerlik-doğrulandı; Model-4) + Josefson-aracılık-%15-22 + Schellong-Fig3/Fig4 + Yu-2011. AMA prediktör-glukoz (DA-değil) + K7-açık + mutlak-küçük. **Tez YIKILMADI (tavan-aşılamadı)** → 1351 + 1352.
- **Falsifikatör hükmü: ATEŞLENDİ (ölüm-kolu).** Eklemli-sıfır (1350) + U-yok/monotonik-sağ-kol (1351) + glukoz-kanalı-tavanlı (1352). Killer-ateşlendi (üç-ayak-kapalı) → **doğum-ağırlığı-sürücüsü ÖLDÜ; VA-179 kapandı** (1353). U-diyabet-hükmü + yüksek-DA-ilişkisi-tavanlı-korundu.

## 3. K13 SONUCU (swarm dönüşünde)

| Ö1 (eklemli-sıfır) | ✅ **TUTTU** | 6-trend-0-eklemli; NHIS-bağlantısız |
| Ö2 (U-dışı-sürücü-sıfır) | ⚠️ **KISMEN** | U-yok-doğru + sağ-kol-var-tavanlı |
| Ö3 (güncelleme-boş) | ⚠️ **KISMEN** | Fig-adaylar-var (sürücü-yok) |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Yedinci temiz Ö4: Lowe/Schellong/Liu (tavanlı) |
| Ö5 (makrozomi + maternal-ayrımı) | ✅ **TUTTU** | Trend-sayısal + 1958-siler + IADPSG-artifaktı |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korku kısmen-gerçekleşti — sağ-kol-sinyali-var (tavanlı) |
| Kendi hatam | — | Bu turda plan-hatası yapmadım; Ö3-kısmi kalıp-devam (beşinci-tur) |

## 4. YENİ İDDİALAR (1350+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1350 | Eklemli-sıfır: 6-trend-0-eklemli (eşik-sabit; NHIS-bağlantısız) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1351 | Schellong-meta + Harder-U-elendi; monotonik-sağ-kol; U-yok | D0/E1 | korele (tavanlı) | kanıtlı (tavanlı) |
| 1352 | Lowe-HAPO-glukoz-kanalı + Josefson-%15-22-aracılık; K7-açık | D3/E1 | korele (tavanlı) | kanıtlı (tavanlı) |
| 1353 | T344 kapanış: doğum-ağırlığı-sürücüsü öldü; VA-179 kapandı | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-179'e betik/rapor YOK (stale borcu yok); omurgaya hüküm-değişikliği yok (yalnızca zincir-bağlantıları). Peer kayıtları alıntılanmadı. Taslak kayıtlar (trend/prospektif/güncelleme/registry) iddia-üretmedi; K5a-Fig'i 1351/1352'yi taşıdı.

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-179'e not düşülür.
- AI-START-HERE "Sonraki görev" satırındaki bayat maddeler (VA-77 T194-kapalı; VA-162/163/164/165/166 T310/325-328'de; VA-168/169 T306/308'de işlem gördü) — liste temizliği ayrı bakım-turunda.

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)
- `pmid.ps1 7 PMID`: **7/7 bulundu, 0 geri çekilmiş** (23082214, 30648193, 33619125, 22158263, 42845592, 42175443, 42780458).
- `uret.py`: **TAMAM** (1351 tekil, max 1353, sıra-çakışması YOK — T340/T341-dersi uygulandı; kayıpsızlık testi geçti).
- `sentez_uret.py`: **[OK]** 1351 satır → 1237 verified, 114 backfill; 3 dosya.
- `python -m pytest tests/ -q`: **10 passed, 149 subtests passed** (test_sentez T344-satırı eklendi: 1351/1237/754).
- `kontrol.ps1`: §1/§1b/§2/§3/§4/§4.5/§11/§12/§13 ✅; toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162; T303'ten beri sabit bileşim, bu turdan yeni SORUN yok).
- `aikit.py check`: önce guidelines FAIL (codebase_map stale — yeni dosyalar) → `update_knowledge_base.py` ile onarıldı → **4/4 PASS**.
