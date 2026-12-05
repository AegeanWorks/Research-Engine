# TUR 355: VA-192 — BEBEKLİK/ERKEN-YAŞAM ADİPOZİTE-REBOUND + ANNE-KOHORTU + WIC-KESİTİ (ÖLÇÜM-SETİ-TAVANI)

`#VA-192` `#bebeklik` `#adipozite-rebound` `#WIC` `#anne-kohortu`

**Tarih:** 2026-11-04
**Hedef:** VA-192 — bebeklik/erken-yaşam adipozite serisi (<24ay-null-genişletme + şiddetli-obezite-rebound) + anne-kohortu-üçgeni (sezaryen/emzirme/maternal-GWG) + WIC-paket-kesiti (Daepp-ITS + Sekhobo-paket-öncesi) + 2024-26-güncelleme (Zeng/Huang/Emmerich) + K5 (sibling-null + ITS-kırılma-YOK + şiddetli-obezite-artış) + ölçüm-seti-tavanı. Omurga (T297/S01.6-S01.9-anne-üçgeni, iddia 1200-1204) yeniden okunmaz; bu tur uniform-şablon-ikinci-geçiş (eklemli + prospektif + güncelleme + K5 + registry), 12 mevcut-kayıt bağlam-çıpa.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. Tetikleyici-iddiası bu turun değil (tavan-testi); AJAR çıkarsa T339/T341/T345/T346 kalıbı. VA betiği VAR (stale-kontrol-şart: va02b/va03/va18/va20a/va26b — çıktı-CSV-yoksa-STALE-say, alıntılama). H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga 12-kayıt yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Ölçüm-tavanı:** ölçüm-seti-validate-edilmeden trait-regain-hükmü kurulamaz (T296-dersi). **Kesit-tavanı:** WIC-paket-öncesi-düşüş paket-etkisi-kanıtı DEĞİL. **Üçgen-tavanı:** sezaryen/emzirme/maternal-tek-kol nedensel-kanıt DEĞİL (sibling-şartı). Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1397+ (disk-doğrulamalı: 1394 satır, max 1396, tekil).
**Sıra-güvenliği:** max-id + VA-192-yeni-dosya-yokluğu (va192-uniform-*.md) yazım-ÖNCESİ diskten doğrulandı (T340–T354 dersi).
**K0-güvenliği:** INDEX 36.0 KB tavanda; T355-satırı eklenecek, tavan-aşılırsa satır-kısaltma-kuralı işletilir (T351–T354 kalıbı; arşive dokunulmaz).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Eklemli-bebeklik-serisi
- **Operasyonel tanım:** Aynı-popülasyonda bebeklik-maruziyeti (anne-GWG/sezaryen/emzirme/WIC) + çocuk-adipozite-prevalansının birlikte modellendiği seri (joint-model veya dönem-örtüşmeli karşılaştırma).
- **Ölçüm:** Maruziyet-kaynağı + adipozite-kaynağı + örtüşme-penceresi + birlikte-sonuç; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Ayrı-trendlerin yan-yana-konması eklemli-analiz DEĞİL.

### Prospektif-erken-yaşam
- **Operasyonel tanım:** Doğum/anne-maruziyeti ölçülmüş, sonlanımı ≥2y-adipozite olan ileriye-dönük izlem (kesitsel DEĞİL) + sibling/ITS-durumu etiketli.
- **Ölçüm:** Maruziyet + izlem-süresi + sonlanım + sibling/ITS; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Sibling-siz-pozitif nedensel-kanıt DEĞİL (üçgen-tavanı ayrı-satırda).

### Ölçüm-seti-tavanı
- **Operasyonel tanım:** Trait-regain/ölçüm-seti-validasyonunun (T296: set-validate-edilmedi) adipozite-hükmüne taşınamazlığı; validate-edilmemiş-set tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Eklemli-bebeklik + adipozite-trend-serisi YOK çıkar (<24ay-null-genişletme-ile) · güven: orta-yüksek (%65) · doğrulama ölçütü: seri-taraması kayıtlı sonucu
### Ö2 — Anne-üçgeni (sezaryen/emzirme/maternal) GRADE-düşük/karışık çıkar · güven: orta (%55) · doğrulama ölçütü: kohort-taraması (sibling K5'te yüzleşilir)
### Ö3 — WIC-rebound-üçlüsü karışık-yönlü/paket-öncesi-etkili çıkar · güven: orta (%55) · doğrulama ölçütü: ITS-kayıtları
### Ö4 — Aleyhte BULUNACAK: sibling-null + Daepp-ITS-kırılma-YOK + Emmerich-genişletme · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Anne-ladder + ölçüm-seti + ülke/SES-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2 — maternal-koef adipozite-nedeni sanılabilir (üçgen-tavanı).
### Taban-oran tahmini: Erken-yaşam-kapanış sınıfı (ilk uniform-geçiş); Ö4-kalibrasyonu %60 (T354'te tam-sonum-ile-kapandı).
### FALSİFİKATÖR: Eklemli-sıfır + üçgen-sonum + ITS-kırılma-YOK → "erken-yaşam-sürücüsü" ÖLÜR (VA-192 kapanır; izlem-hükmü korunur). Tersi (G2-pik + maruziyet-karışık + ölçüm-validasyonlu): AJAR.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (G2-pik + maternal-ladder + WIC-rebound) + K5b sibling-null + K5c Daepp-ITS-null/Emmerich-genişletme; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 üç tanım (eklemli-seri, prospektif-erken-yaşam, ölçüm-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-192; çapraz-chunk iddia-no takibi (1200-1204 + omurga-12-kayıt; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt dosyası (va192-uniform-*.md; ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (eklemli-trend) + Z2/Z4 (prospektif + doz + anne-ladder) + Z5 (sibling/ITS + ölçüm-validasyonu) ayrı ayaklarda; WIC-paket-öncesi-düşüş paket-etkisi sayılmayacak (kesit-tavanı).
- **Yanlış varsayımlar:** (a) maternal-koef = neden (sibling-tavanı çürütür); (b) WIC-düşüşü = paket-başarısı (paket-öncesi-tavan); (c) ölçüm-seti = validate (T296-tavanı); (d) G2-pik = maruziyet-kanıtı (seçim-tavanı). Ucuz alternatif: sibling-null + Daepp-ITS önce okunur (tek Fig, öldürücü-tavan adayı).
- **Revizyon:** K5c'ye ölçüm-seti-validasyon-kolu eklendi (T296-dersi); registry-kolu WIC-paket-RKÇ-ile sınırlandı. Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web + ClinicalTrials.gov; 2026-11-04 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("infant" OR "early life" OR "birth cohort") AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR adiposity OR BMI))` | bebeklik-serisi + eklemli |
| L2 | `TITLE_ABS:((cesarean OR breastfeeding OR "maternal obesity" OR "gestational weight gain") AND TITLE_ABS:(offspring) AND TITLE_ABS:(obesity OR adiposity OR BMI) AND TITLE_ABS:(prospective OR cohort OR sibling))` | anne-üçgeni + sibling |
| L3 | 2024–2026: bebeklik-adipozite + WIC-güncellemesi (Zeng/Huang/Emmerich) | yeni-pencere |
| K5a | En-güçlü-pro (G2-pik + maternal-ladder + WIC-rebound-pozitif) | aleyhte-çekirdek |
| K5b | Sibling-null + Daepp-ITS-kırılma-YOK + Emmerich-genişletme | ayrım/tavan |
| K5c | Ölçüm-seti-validasyonu + ülke/SES + WIC-paket-registry | konfounder/tarih |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va192-uniform-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`; mevcut 12 va192-*.md omurga-bağlam, yeniden okunmaz). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: uniform-trend ilk-25 → 0 dörtlü-eklemli (Fig-bekleyen-2-açılmadı); kayıt: va192-uniform-trend-eklemli (TASLAK) → 1397.
- L2: maternal-üçgen ilk-25 → 0 Fig-prospektif; kayıt: va192-uniform-maternal-ucgen (TASLAK) → 1397-bağlamı.
- L3: WIC-güncelleme-tek-politika-bağlam (sayı-yok); kayıt: va192-uniform-wic-guncelleme (TASLAK) → 1397-bağlamı.
- K5a: Deng-2025-HAPO-HK-Fig (maternal-ladder-TAM + rebound-trajektori + OW-aOR-2,04 + GDM-aOR-2,87; doğrudan-yağ-kaliper; sibling/MR-yok) → 1398-YENİ-PRO.
- K5b: Hawkins-2019-sibling-Fig (N=55.058/43.894; 4-sürücü-between-pozitif→within-null; sigara-tam-null) → 1399-öldürücü-tavan.
- K5c: ölçüm-validasyon-YOK (7-satır-hepsi-craving; regain-prediktif-hiçbirinde-yok) + 4-registry (R1-R4; kilo-ikincil/birincil-değil) → tavan kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Deng gerçek sinyal taşır (doğrudan-yağ + paternal/DAG-direnç) ama sibling-açık + n=13-kırılgan-hücre + GBTM-esnekliği → bağımsız-sürücü kuramaz.
- En-güçlü-tavan Hawkins: 4-sürücü-tek-tasarımda-çöker + 5y-replikasyon → üçgen-nedenselliği kurulamaz.
- Falsifikatör: ATEŞLENMEDİ (ara-kol). Eklemli-sıfır (1397) + yeni-pro-tavanlı (1398; kohort-var) + sibling-null (1399) → **VA-192 AJAR; H NE ÖLDÜ NE DİRİLDİ** (1400). Ölçüm/sibling-hükmü-korunur. Revival: eklemli-seri + sibling-çözen + validasyonlu-ölçüm.

## 6. K13 SONCU

| Ö1 (eklemli-sıfır) | ✅ **TUTTU** | Uniform-0 + update-sayısız |
| Ö2 (üçgen-GRADE-düşük) | ❌ **YANLIŞ (sinyal-var)** | Deng-ladder/trajektori (tavanlı) |
| Ö3 (WIC-karışık) | ⚠️ **KISMEN** | Politika-bağlam-sayısız + omurga-karışık |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Hawkins-sibling-null + ölçüm-tavanı (öldürücü) |
| Ö5 (ladder/ölçüm-tavanı) | ✅ **TUTTU** | Anne-ladder + T296-tavanı + SES |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korku gerçekleşti — maternal-sinyal Fig-düzeyinde-geldi |
| Kendi hatam | Ö2-yönü | Üçgen-tavanı sinyali-öldürmedi, AJAR-bıraktı |

## 7. YENİ İDDİALAR (1397+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1397 | Eklemli-sıfır + prospektif-YOK + update-YOK | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1398 | Deng-2025-pro: ladder + trajektori (doğrudan-yağ) | D0/E2 | korele (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1399 | Hawkins-sibling-null + ölçüm-tavanı (öldürücü) | D0/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1400 | T355 ara-hüküm: VA-192 AJAR | D9 | korele (ajar) | belirsiz (tavanlı) |

Stale-check: VA-192'ye betik VAR (va02b/va03/va18/va20a/va26b) ama uniform-tur betik-çıktısı-kullanmadı (hesap-kolu-yok); omurga-12-kayıt yeniden-okunmadı. Peer kayıtları alıntılanmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-355-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va192-uniform-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1397+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır; K0-tavanda satır-kısaltma) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunulmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` (kural: dokunulmaz) · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları · omurga-12-kayıt (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** ölçüm-seti-validasyonsuzluğu (T296); maruziyet-karışması; ITS-güç-tavanı; anne-ladder-ekolojisi; WIC-paket-öncesi-karışması.
