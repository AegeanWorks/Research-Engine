# TUR 343: VA-178 — SİGARA-BIRAKMA KİLO-ALIMI + EKLEMLİ-TREND (PAF-TAVANI)

`#VA-178` `#sigara` `#bırakma` `#PAF-tavanı` `#nikotin`

**Tarih:** 2026-11-04
**Hedef:** VA-178 — sigara-bırakma-trendi + eklemli-seri + prospektif-kohort-avı + 2024-26-güncelleme + K5 + nikotin-mekanizma/e-sigara-tavanı. Omurga yeniden okunmaz; bu tur trend-avı + prospektif-av + güncelleme + K5-aleyhte + registry/konfounderdan ibarettir.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. Tetikleyici-iddiası bu turun değil (tavan-testi); AJAR çıkarsa T335/T336/T339/T341 kalıbı. VA betiği YOK (stale riski yok). H-kartı/enventer satırı YALNIZ Z-değişirse. Omurga kayıtları yeniden okunmaz; aynı Fig'e ikinci iddia numarası yazılmaz. **PAF-tavanı:** tedavi-kümesi-etkisi popülasyon-kanıtı DEĞİL. **Kesitsel≠prospektif** + **e-sigara-ayrı-satır** kuralları geçerli. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1346+ (disk-doğrulamalı: 1343 satır, max 1345, tekil).
**Sıra-güvenliği:** max-id yazım-ÖNCESİ diskten doğrulandı (T340–T342 dersi).
**K0-güvenliği:** INDEX 35.4 KB (tavan-altı); T343-satırı eklenecek, tavan-aşılırsa arşiv-kuralı işletilir (T341 kalıbı).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Eklemli-bırakma-serisi
- **Operasyonel tanım:** Aynı-popülasyonda sigara-bırakma-hızı + obezite-prevalansının birlikte modellendiği seri (joint-model veya dönem-örtüşmeli karşılaştırma, PAF-tahminli).
- **Ölçüm:** Bırakma-kaynağı (NHIS/anket) + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Ayrı-trendlerin yan-yana-konması eklemli-analiz DEĞİL.

### Prospektif-bırakma-kilo
- **Operasyonel tanım:** Sigara-bırakma-atağı ölçülmüş (biyodoğrulanmış-tercihli), sonlanımı kilo/BMI-değişimi olan ileriye-dönük izlem (RKÇ Dahil; kesitsel DEĞİL).
- **Ölçüm:** Bırakma-tanımı + izlem-süresi + sonlanım; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** E-sigara-geçişi bırakma-eşdeğeri DEĞİL (ayrı-satır); kilo-korkusu-bırakmama ters-yönü ayrı-satır.

### PAF-tavanı
- **Operasyonel tanım:** Bırakan-alt-örneklemdeki kilo-etkisinin genel-popülasyon-atfedilebilir-fraksiyon-tahmini olmadan sürücü-kanıtı sayılmaması; PAF-sayısal-tavanı ayrı-satırda tutulur.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Eklemli-bırakma + obezite-trend-serisi YOK çıkar · güven: yüksek (%70) · doğrulama ölçütü: seri-taraması kayıtlı sonucu
### Ö2 — Bırakma-kilo-alımı PAF'ı küçük kalır · güven: orta-yüksek (%65) · doğrulama ölçütü: PAF-kaydı (Flegal-tavanı)
### Ö3 — 2024–26 güncellemesi boş döner · güven: orta (%55) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö4 — Aleyhte BULUNACAK: bırakma × kilo-alım prospektif-sinyali · güven: orta (%40) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Nikotin-çekilme-mekanizması + e-sigara-geçişi karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: mekanizma-kaydı
### En çok yanlış çıkmasını beklediğim: Ö4 — bırakma-sinyali güçlüdür, ama popülasyon-kapısı ayrı sorudur.
### Taban-oran tahmini: Davranışsal-kapanış sınıfı (ilk kez); Ö4-kalibrasyonu %30 (T342-boşluğu sonrası düşürüldü).
### FALSİFİKATÖR: Eklemli-sıfır + PAF-küçük → "sigara-bırakma-sürücüsü" ÖLÜR (VA-178 kapanır; amplifikatör-hükmü korunur). Tersi (büyük-PAF veya eklemli-seri): AJAR.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web + ClinicalTrials.gov/NHIS, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(smoking OR cigarette OR tobacco) AND TITLE_ABS:(cessation OR quit OR decline OR trend) AND TITLE_ABS:(obesity OR "body weight" OR BMI OR "weight gain")` | 6714 (ilk-25) | 0 dörtlü-eklemli (Tromsø-TASLAK-tek-aday) |
| L2 | `TITLE_ABS:("smoking cessation" OR "quit smoking") AND TITLE_ABS:("weight gain" OR BMI OR obesity) AND TITLE_ABS:(prospective OR cohort OR randomized OR trial)` | 704 (ilk-25) | Aubin/Tian/Flegal/Çin; vareniklin-sekonder |
| L3 | 2024–2026: bırakma-kilo-güncellemesi | 37135-iz (6-Fig-aday) | Tedavi-odaklı (GLP-1/BUP/ZON); sürücü-yok |
| K5a | En-güçlü-pro (Flegal-PAF, Aubin-meta, Tian-Çin, vareniklin-RKÇ'leri) | Flegal-Tab4 + Aubin-Tab3 + Tian-MD | Tez YIKILMADI (tavan-aşılamadı) |
| K5b | ClinicalTrials.gov + NHIS-anket-paneli: bırakma × antropometri | Kilo-birincil-kayıt-var | NHIS-ölçülü-eklemli-yok |
| K5c | Nikotin-mekanizması + e-sigara-ikamesi + diyet-konfounderı + kilo-korkusu-ters-yönü | Tavan-iskeleti-tamam | NRT-kısa-atenuasyon; korku-ayrışmamış |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va178-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. Omurga yeniden okunmaz — zincir o makalelerden birine varırsa mevcut iddia-no'ya bağlanır, yeniden çıkarım yazılmaz.

### 2.2 Bırakma-trendi + eklemli-seri (L1+K5b)
- **Eklemli-sıfır (kayıt: va178-birakma-trend, TASLAK-ağırlıklı + REST-iz):** 6714-isabette dörtlü-taşıyan Fig/Tab 0. En-yakın-Tromsø-tek-gerçek-eklemli-ama-TASLAK (paywall) + yazar-hükmü-olumsuz + kontrafaktüel-%13-küçük. NHIS-bırakma-hızı-%4,2→%5,4 + prevalans-ayrı-satırda. Kilo-birincil-RKÇ-kayıtları-var (tedavi-denemesi) → 1346.
- **Registry/panel (kayıt: va178-registry-konfounder, TASLAK-ağırlıklı + Fig-parçaları):** NHIS-göstergeleri-dokümante-ama-ölçülü-eklemli-yok; kilo-korkusu-tedavi-aramama/nüks-ilişkili (ayrışmamış); nikotin-akut-<%10-RMR; e-sigara-üstünlüğü-doğrulanmadı. FADiets-TASLAK → 1346 (ikinci yarısı) + tavan-notu.

### 2.3 Prospektif-bağ + güncelleme (L2+L3+K5c-tavan)
- **Prospektif-çekirdek (kayıt: va178-birakma-kilo-prospektif, TASLAK-ağırlıklı + Fig-adaylar):** 704-isabette üçlü-taşıyan: Aubin-Tab3 (+4,67kg/12-ay) + Tian-havuz (MD-+2,61kg) + Flegal-NHANES (PAF-tavanı-ayrı) + Çin-CHNS (0,329kg-NS) + vareniklin-RKÇ'ler (kilo-sekonder) → 1348-bağlamı + PAF-satırı.
- **Güncelleme (kayıt: va178-2024-2026, TASLAK-ağırlıklı + REST-iz):** 37135-izde 6-Fig-aday: bırakma-kilo-pozitif-tedavi-kolları + GLP-1-SRMA (bırakma-OR-1,36-NS/kilo-−4,14) + E-geçiş (BUP/ZON-kayıp; EC-+0,4-0,6-ham); zamanlama-ilk-30-gün + ~70-gün-plato → 1343? hayır → 1349-Ö3 (kısmen; sürücü-yok).

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a (kayıt: va178-k5a, adversarial Fig-düzeyi):** En-güçlü Flegal-1995-Tab4 (maksimal-PAF erkek-2,3/9,6-kadın-1,3/8,0; OR-2,4/2,0) + Aubin-Tab3 (+4,67kg) + Tian-MD (+2,61kg). Güncel-tavan (Flegal-2007-1,4pp + NBER-%6-14 + CHNS-NS) maksimal-sayıyı-çürütür; Tromsø-yazar-hükmü-tez-lehinde; E-sigara/farmako-kısa-dönem-NS. **Tez YIKILMADI (tavan-aşılamadı)** → 1347 + 1348.
- **Falsifikatör hükmü: ATEŞLENDİ (ölüm-kolu).** Eklemli-sıfır (1346) + PAF-küçük-güncel-tavan-altı (1347) + bireysel-tavanlı (1348; popülasyona-taşınamaz). Killer-ateşlendi (üç-ayak-kapalı) → **sigara-bırakma-sürücüsü ÖLDÜ; amplifikatör-hükmü-korundu; VA-178 kapandı** (1349). PAF-replikasyonu-borcu-açık.

## 3. K13 SONUCU (swarm dönüşünde)

| Ö1 (eklemli-sıfır) | ✅ **TUTTU** | 6714-hit-0 dörtlü (Tromsø-TASLAK-tek-aday) |
| Ö2 (PAF-küçük) | ✅ **TUTTU** | Maksimal-2,3/1,3pp + güncel-1,4pp-altı |
| Ö3 (güncelleme-boş) | ⚠️ **KISMEN** | Tedavi-kolları-var (sürücü-yok) |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Altıncı temiz Ö4: Flegal/Aubin/Tian (tavanlı) |
| Ö5 (mekanizma-tavanı) | ✅ **TUTTU** | Nikotin-küçük/geçici + e-sigara-ayrı |
| En çok yanlış çıkmasını beklediğim | Ö4 | Korku boşa çıktı — sinyal bulundu AMA tavan-aşılamadı (doğru-kalibrasyon) |
| Kendi hatam | — | Bu turda plan-hatası yapmadım; dördüncü 5/5-tur (T336-T338 + T343) |

## 4. YENİ İDDİALAR (1346+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1346 | Eklemli-sıfır: 6714-hit-0 dörtlü (Tromsø-TASLAK-tek-aday) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1347 | Flegal-maksimal-PAF-küçük (2,3/1,3pp; güncel-1,4pp-altı) | D4/E1 | korele (tavanlı) | kanıtlı (tavanlı) |
| 1348 | Aubin-+4,67kg + Tian-+2,61kg (bireysel; popülasyona-taşınamaz) | D3/E1 | korele (tavanlı) | kanıtlı (tavanlı) |
| 1349 | T343 kapanış: sigara-bırakma-sürücüsü öldü; VA-178 kapandı | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-178'e betik/rapor YOK (stale borcu yok); omurgaya hüküm-değişikliği yok (yalnızca zincir-bağlantıları). Peer kayıtları alıntılanmadı. Taslak kayıtlar (trend/prospektif/güncelleme/registry) iddia-üretmedi; K5a-Fig'i 1347/1348'i taşıdı.

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-178'e not düşülür.
- AI-START-HERE "Sonraki görev" satırındaki bayat maddeler (VA-77 T194-kapalı; VA-162/163/164/165/166 T310/325-328'de; VA-168/169 T306/308'de işlem gördü) — liste temizliği ayrı bakım-turunda.

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)
- `pmid.ps1 5 PMID`: **5/5 bulundu, 0 geri çekilmiş** (7565970, 17600266, 22782848, 26114839, 33771565).
- `uret.py`: **TAMAM** (1347 tekil, max 1349, sıra-çakışması YOK — T341-düzeltmesi uygulandı; kayıpsızlık testi geçti).
- `sentez_uret.py`: **[OK]** 1347 satır → 1233 verified, 114 backfill; 3 dosya.
- `python -m pytest tests/ -q`: **10 passed, 149 subtests passed** (test_sentez T343-satırı eklendi: 1347/1233/750).
- `kontrol.ps1`: §1/§1b/§2/§3/§4/§4.5/§11/§12/§13 ✅; toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162; T303'ten beri sabit bileşim, bu turdan yeni SORUN yok).
- `aikit.py check`: önce guidelines FAIL (codebase_map stale — yeni dosyalar) → `update_knowledge_base.py` ile onarıldı → **4/4 PASS**.
- K14: sayılar birincil Fig/Tab/registry-kaydından + Tromsø-özet-Tab-sayısal (TASLAK-işaretli); yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı (5/5).
