# TUR 466: VA-160-REVİVAL — FAMOTİDİN/SİMETİDİN-YETİŞKİN-KİLO YENİ-YOK + PPI-TASLAK + K5 ABT-MİKROBİYOTA-ARACILIK; VA-160 SÜRER

`#VA-160` `#H2RA` `#famotidin` `#K5`

**Tarih:** 2026-11-07
**Hedef:** VA-160 yetişkin-kilo borcunu 2. dalgada kapat (famotidin-kohortu + H2RA-vs-PPI + mikrobiyota-K5'i).
**Tanımlar:** VA-160 (veri-aciklari): yetişkin-H2RA-kilo-verisi, endikasyon-eşleşmeli; kilo-kriteri (ağırlık/BMI-sonlanımlı Fig/Tab).
**Kapsam kilidi:** Yeni VA açılmadı. Kural: kilo-YENİ-YOK + TASLAK + K5-Fig → SÜRER. T452 "nötr" hükmü korunur. Omurga yeniden okunmadı. Peer kayıtlarına dokunulmadı.
**İddialar:** 1836-1837 (disk-doğrulamalı: 1833 tekil → 1835 tekil, max 1837; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + yeni-dosya-varlığı yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T466-satırı K0-birleştirme-kuralıyla (form-kısaltması T465-öncesi).

---

## 0. TANIMLAR (okuma öncesi)

### Kilo-kriteri-1
- **Operasyonel tanım:** Yetişkin-kohortta H2RA-maruziyeti + ağırlık/BMI-sonlanımı aynı Fig/Tab-setinde; BMI-baz-kovaryet sayılmaz.
- **Ölçüm:** maruziyet-sınıfı + sonlanım-yönü + Fig/Tab-no.

## 1. K13 ÖN-KAYIT

### Ö1 — Famotidin/simetidin-kilo Fig-kaydı açılır · güven: düşük-orta (%40) · doğrulama: Fig-kaydı
### Ö2 — H2RA-vs-PPI Fig-kaydı açılır · güven: orta (%50) · doğrulama: Fig-kaydı
### Ö3 — Falsifikatör ateşlenmez, VA-160 sürer · güven: yüksek (%70) · doğrulama: killer-YOK
### En çok yanlış: Ö1 — endikasyon-konfoundı + kovaryet-tuzağı.
### Taban-oran: revival-sınıfı; Ö3 %70.
### FALSİFİKATÖR: Endikasyon-eşleşmeli H2RA→kilo-pozitif → "nötr" RED; null → VA-160-KAPANIR (nötr-onay).

## 2. PLAN-DOĞRULAMA

- **K5 ayrı mı:** evet (Liu-2024 ABT-mikrobiyota-aracılık, adversarial).
- **Tanım var mı:** evet §0.
- **Chunk:** indeks-önce; 1836+ takibi.
- **Bağımsız mı:** evet — 3 dosya (famotidin-yoklama / PPI-TASLAK / K5-kohort).
- **Yanlış varsayımlar:** (a) COVID-famotidin RKÇ'leri kilo raporlar (yanlış — semptom/PAH/greft-sonlanımlı; kilo-yok); (b) MIMIC/PUD-kohortları kilo-sonlanımlıdır (yanlış — mortalite/hiperlipidemi-sonlanımlı, BMI-kovaryet).
- **Revizyon:** Revizyon gerekmedi.

## 3. DALGA

| # | Kaynak | Dalga |
|---|---|---|
| L1 | Famotidin/simetidin-kilo araması (227+568+54+35+MeSH) | YENİ-YOK (8 aday elendi) |
| L2 | H2RA-vs-PPI (136+450+44+17+29) | TASLAK (D4/E3, baz-only/kovaryet) |
| K5 | Liu-2024 CF-ABT-kohortu | YENİ-Fig (aracılık) |

## 5. SONUCU

### 5.1 Kayıt
- L1: 1000+ taramada kilo-sonlanımlı yetişkin famotidin/simetidin-birincili YOK (kovaryet-tuzağı: 41006522/42027967/39805983/35144974/39761829). Dosya-YAZILMADI.
- L2: Head-to-head-doğru/outcome-yanlış + kilo-doğru/head-to-head-yanlış deseni → `va160-h2ra-ppi-v1.md` TASLAK (K12f: tabloya-girmedi).
- K5: ABT→GM-ayrışması + büyüme-null + endikasyon-yükü (n=145, D3/E3) → 1836 (aleyhte-doğrudan-etkiye). H2RA-ayrımı-YOK tavanı açık.

### 5.2 Falsifikatör
- ATEŞLENMEDİ. Killer-yok. → **VA-160 SÜRER** (T452-nötr korunur; yetişkin-famotidin-borcu).

## 6. K13 SONCU

| Ö1 | ❌ YENİ-YOK | kovaryet-tuzağı (doğru-korku) |
| Ö2 | ⚠ TASLAK | baz-only/kovaryet |
| Ö3 | ✅ TUTTU | K5-Fig, VA-160-sürer |
| En çok yanlış | Ö1 | Doğru-korku |
| Hatam | Yok | MeSH-tamamlayıcısı doğru-karardı |

## 7. YENİ İDDİALAR (1836-1837)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1836 | K5-ABT-aracılık | D3/E3 | korele (aleyhte) | kanıtlı |
| 1837 | T466 ara-hüküm | D9 | korele (açık) | belirsiz |

Stale-check: VA-160'a betik YOK; omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK

- **Dokunulacak:** iddia-defteri.md (1836-1837, ÖNCE-YAZILDI) · `01_SORULAR/tur-466-*.md` · `02_LITERATUR/kayitlar/va160-*.md` (2 yeni: h2ra-ppi-TASLAK + k5-mikrobiyota) · `INDEX.md` · `AI-START-HERE.md`.
- **Dokunmayacak:** chunk'lar · `00_ARSIV/` · tuzaklar · peer kayıtları.
- **Verify:** çift-kayıt → `uret.py` → `sentez_uret.py` → `pytest` → `kontrol.ps1` → `aikit.py check`.
- **Riskler:** CF-özel-tavanı; pooled-H2RA/PPI-tavanı; OTC-körlüğü; endikasyon-konfoundı.
