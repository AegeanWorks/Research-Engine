# TUR 306: VA-168 — ÖĞÜN-SIKLIĞI/ATIŞTIRMA ZAMAN-SERİSİ + H07 ZAMAN-KAPISI

`#VA-168` `#H07` `#öğün-sıklığı` `#atıştırma`

**Tarih:** 2026-11-04
**Hedef:** VA-168 — T252 mediatör-kapanışının açık-kalanı: (a) yeme-fırsatı/gün + yeme-penceresi ülke/zaman-serisi (NHANES/NDNS/zaman-kullanım), (b) prospektif atıştırma→kilo kohortları, (c) H07 popülasyon-atfedilebilir-riski kurulabilirliği. Z1/Z2 zaman-kapısı turu (tetikleyici adayı sınanmaz).
**Kullanılan operasyonel tanımlar:** Öğün/encounter ayrımı (tanimlar.md, T252) + aşağıda 1 tur-kapsamlı tanım (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. H-kartı YOK (çerçeve-sorusu; envanter değişmez). Peer S01.14-T303 dosya/kayıtlarına dokunulmayacak. T252/T281 omurga kayıtları yeniden okunmaz.
**İlgili iddialar:** T252 bloğu 992–996 + T281 1132–1137 + Ç-42 · yeni 1221+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIM (okuma öncesi)

### Yeme-fırsatı-eşiği
- **Operasyonel tanım:** ≥15 kcal tek-yeme-olayı = 1 fırsat; su/şekersiz-içecek hariç; yeme-penceresi = ilk-son-fırsat arası saat.
- **Ölçüm:** Fırsat/gün + pencere-saati; her tahminte eşik belirtilir (eşikli/eşiksiz iki okuma = tanıma-duyarlılık bandı).
- **Hüküm kuralı:** Tanım belirtilmeden sıklık-hükmü kurulmaz; içecek-sayımı dalga-bazında değişiyorsa karşılaştırma kısmi-etiketli olur.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Yeme-fırsatı/gün NHANES'te 1970s→2000s monoton artar · güven: orta-yüksek (%60) · doğrulama ölçütü: dalga-serisi Fig/Tab hücresi
### Ö2 — Artış obezite-kırılmasını ÖNCELER veya eşzamanlıdır, gecikmez · güven: orta (%50) · doğrulama ölçütü: kırılma-yılı vs davranış-dönüm-noktası
### Ö3 — Atfedilebilir-risk hesabı veri-yokluğunda kurulamaz · güven: orta-yüksek (%60) · doğrulama ölçütü: maruziyet-dağılımı + RR ikilisinin yokluğu (kayıtlı arama-sonucu)
### Ö4 — Aleyhte BULUNACAK: pencere-kısalması/öğün-sıklığı-null kohort VEYA ters-zamanlama · güven: orta-yüksek (%60) · doğrulama ölçütü: K5a/K5b ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Öz-bildirim-24h-recall tavanı bireysel-atfı öldürür · güven: orta (%55) · doğrulama ölçütü: recall-tavanı kaydı (D3z)
### En çok yanlış çıkmasını beklediğim: Ö2 — zaman-kullanım verisi yemek-bölümünü atıştırmadan ayırmayabilir; dönüm-noktası bulanık çıkabilir.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Ulusal yeme-sıklığı serisi obezite-artışını İZLERSE (gecikmeli) veya kohort-atıştırma→kilo null çıkarsa → "sıklık-sürücüsü" ÖLÜR (H07 mediatör-olarak-kalır; VA-168 zaman-koluna daralır). Tersi (önden-gelen monoton-artış + prospektif-pozitif): zaman-kapısı açılır.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(eating OR meal OR snack*) AND TITLE_ABS:(frequency OR occasions OR "time trend" OR secular) AND TITLE_ABS:(NHANES OR NDNS OR "time use")` | — | — |
| L2 | `TITLE_ABS:(snacking OR "eating frequency" OR "eating window") AND TITLE_ABS:(obesity OR "weight gain" OR BMI) AND TITLE_ABS:(prospective OR cohort OR longitudinal)` | — | — |
| K5a | `TITLE_ABS:(snacking OR "eating frequency" OR "meal frequency") AND TITLE_ABS:(obesity OR "weight gain" OR BMI) AND TITLE_ABS:(null OR "no association" OR "no effect")` | — | — |
| K5b | `TITLE_ABS:(snacking OR "meal frequency") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(reverse OR bidirectional OR "time use" OR confounding)` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T252/T281 omurgası yeniden okunmaz.

### 2.2 Sıklık/pencere zaman-serisi (L1)
- **Popkin 2010 (PMID 20237134, D9/D3z, n=36.8k):** +1.0 EO/gün (→~5), aralık −1h, atıştırma-kcal 196→472 (+276); yetişkin-artışı 1998→2006'da yoğunlaşır — kırılmadan ~20yıl SONRA (1227).
- **Kant 2015 (PMID 25088521, D9/D3z, n=62k):** toplam-EO FLAT (~5); pencere −36/−30dk (kısalma 1999–2002'de tamamlanır); atıştırma-pay 1999–2002'de plato. TANIM-BANDI: Popkin(+1, any-kcal) vs Kant(flat, label) (1227).
- **Murakami NDNS (PMID 26471309, D3z, n=1487):** tanım-bandı — MFenerji% 2.29 vs MFsaat 3.64 (Δ−1.35/gün); SF-BMI/WC-pozitif (ayarlı); MFenerji% null. Zaman-serisi DEĞİL (tanım-kolu) (1227).
- Kayıtlar: `va168-2010-popkin-ogun-sikligi.md` · `va168-2015-kant-yeme-penceresi.md` · `va168-2016-murakami-ndns-tanim.md`.

### 2.3 Prospektif atıştırma→kilo (L2)
- **Ritchie 2012 (PMID 22218154, D3, n=2146, ÖLÇÜMLÜ):** yüksek-sıklık→daha-az-artış (6.54 vs 7.83, p=.013); atıştırma Model-3 NS; öğün ters-yönlü. Koruyucu-sinyal (1228).
- **Taylor POI (PMID 28238299, D3, n=371, ölçümlü):** üç-yönlü null (±0.02 NS); past-model NS — çift-yönlü null (1228).
- **Alviso Peru (PMID 29554988, D3z, n=1813/1414):** günlük-atıştırma +2.04kg/+0.71 BMI (bazal-ayarsız); insidans RR 1.43 NS (crude 2.00); SSB RR 2.12 anlamlı (1228).
- Kayıtlar: `va168-2012-ritchie-yeme-sikligi.md` · `va168-2017-taylor-bebek-siklik.md` · `va168-2018-alviso-peru-atistirma.md`.

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a-null+koruyucu (3 kayıt, D3z):** Elalam 2026 (PMID 41994665, n=320, BIA): yağ% null (p=.604). Schultz 2025 (PMID 41342947): yüksek-sıklık OR 0.44 koruyucu / düşük OR 1.80 (duyarlılıkta NS-kırılgan). Nosrati (PMID 42369670, n=4173): >3 vs =3 OR 0.80; kahvaltı-atlama/geç-öğün zarar (1229).
- **K5b-tanım-eseri (3 kayıt, D3):** O'Connor Fenland (PMID 26343512): tabaka-işaret-tersi + tür-ayarında TÜMÜ null. Cowan 2020 (PMID 32555712, n=9633): 4-tanım × 3-sonlanım TAMAMI NULL (P<.001); sıklık farklılaşmıyor, enerji/atıştırma farklılaşıyor (+16.5–18). Berry ZOE (PMID 37709944): sıklık 2.21 vs 2.15 P=.43 + NULL; gece-atıştırma HbA1c + kalite-tersi (1230).
- **Falsifikatör hükmü:** ÜRETİLDİ — sıklık obeziteyi İZLER (Popkin-lag + Kant-platosu), kohortlar koruyucu/null, tanım-eseri + kompozisyon-taşıması. "Sıklık-sürücüsü" ÖLDÜ; H07 mediatör-kalır; VA-168 zaman-koluna daraldı. Killer-tersi BULUNAMADI (1231).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (monoton artış) | ✅ **TUTTU** | Popkin +1.0 (Kant-flat → tanım-bandı) |
| Ö2 (önceler/eşzamanlı) | ❌ **YANLIŞ** | 1998–2006 yoğunlaşması + 1999–2002 platosu = İZLEME |
| Ö3 (atfedilebilir-risk kurulamaz) | ✅ **TUTTU** | Dağılım + RR ikilisi hiçbir kayıtta yok |
| Ö4 (aleyhte bulunacak) | ✅ **TUTTU** | Null+koruyucu üçlüsü + tanım-eseri + işaret-tersi |
| Ö5 (recall-tavanı) | ✅ **TUTTU** | D3z tavanı tüm kohortlarda |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korku gerçekleşti — dönüm-noktası bulanık değil, TERS-yönlü |
| Kendi hatam | — | Bu turda plan-PMID hatası yok (12/12 batch-doğrulandı); T304→T306 taşınması (peer VA-140 öneği) |

## 4. YENİ İDDİALAR (1227-1231; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1227 | Popkin+Kant seriler + tanım-bandı (zamanlama-tersi) | D9/D3z/E1 | korele | kanıtlı |
| 1228 | Prospektif kohortlar karışık (koruyucu-ağırlıklı) | D3+D3z/E1 | korele | kanıtlı (karışık) |
| 1229 | K5a null+koruyucu üçlüsü | D3z/E1 | korele (aleyhte) | kanıtlı |
| 1230 | K5b tanım-eseri + işaret-tersi | D3/E1 | korele (aleyhte) | kanıtlı |
| 1231 | T306 kapanış: sıklık-sürücüsü öldü | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-168'e betik/rapor YOK (stale borcu yok); sayılar birincil Fig/Tab'lardan; T252/T281 omurgasına dokunulmadı (yalnız bağlandı). Peer kayıtlarına/dosyalarına dokunulmadı (s01-14-T303-* ve 1221-1226 ayrık).

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-168'e not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py`; `python -m pytest tests/ -q`; `kontrol.ps1 -Yeni <yeni-nolar>` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı. Tur-sayısı T306 (peer T304 ile çarpışmamak için taşındı; T303/T305 peer); defter-sıra-çakışması kapanışta diskten kontrol edilir.
