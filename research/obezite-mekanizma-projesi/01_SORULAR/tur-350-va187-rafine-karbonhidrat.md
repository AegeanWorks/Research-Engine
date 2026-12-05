# TUR 350: VA-187 — RAFİNE-TAHIL/GLİSEMİK-YÜK ZAMAN-SERİSİ + PROSPEKTİF-KİLO + DÜŞÜK-GI/GL RKÇ (H01-BAĞIMLILIK-TAVANI)

`#VA-187` `#rafine-tahil` `#glisemik-yuk` `#GI-GL` `#H01-bagimlilik`

**Tarih:** 2026-11-04
**Hedef:** VA-187 — rafine-tahıl/glisemik-yük ülke/zaman-serisi + prospektif-kilo/yağ + düşük-GI/GL-RKÇ-sert-sonlanım + insülin-clamp + 2024-26-güncelleme + K5 (Wan-2023/Lim-2021-prospektif + Wu-2026/Ni-2022-heterojen-RKÇ + çocuk-null) + H01/UPF-bağımlılık-tavanı. Omurga (T271/S51.1, iddia 1091, Ç-61) yeniden okunmaz; bu tur trend-avı + prospektif-av + güncelleme + K5-aleyhte + registry/konfounderdan ibarettir.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. Tetikleyici-iddiası bu turun değil (tavan-testi); AJAR çıkarsa T339/T341/T345/T346 kalıbı. VA betiği YOK (stale riski yok). H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga kayıtları yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **Yön-tavanı:** toplam-şeker/enerji-etkisi ≠ GI-özgüllüğü. **Bağımlılık-tavanı:** H01/UPF-ayarlanmamış GI-etkisi bağımsız-kanıt DEĞİL. **Ölçüm-tavanı:** FFQ-öz-bildirim D3z-tavanını aşamaz. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** H-kartı bloğu · yeni 1377+ (disk-doğrulamalı: 1374 satır, max 1376, tekil).
**Sıra-güvenliği:** max-id + VA-187-dosya-yokluğu yazım-ÖNCESİ diskten doğrulandı (T340–T349 dersi).
**K0-güvenliği:** INDEX 35.8 KB (tavan-altı); T350-satırı eklenecek, tavan-aşılırsa arşiv-kuralı işletilir.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Eklemli-GI-serisi
- **Operasyonel tanım:** Aynı-popülasyonda GI/GL-göstergesi (rafine-tahıl-arzı/glisemik-yük-serisi/biyobelirteç) + obezite-prevalansının birlikte modellendiği seri (joint-model veya dönem-örtüşmeli karşılaştırma).
- **Ölçüm:** GI-kaynağı + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Ayrı-trendlerin yan-yana-konması eklemli-analiz DEĞİL; arz-serisi tüketim-kanıtı DEĞİL.

### Prospektif-GI-adipozite
- **Operasyonel tanım:** GI/GL-maruziyeti ölçülmüş (FFQ-tavanlı/biyobelirteç-doğrulamalı), sonlanımı kilo/BMI/yağ-değişimi olan ileriye-dönük izlem (kesitsel DEĞİL).
- **Ölçüm:** Maruziyet-türü + izlem-süresi + sonlanım; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Kesitsel-GI-korelasyonu prospektif-kanıt DEĞİL (FFQ-tavanı ayrı-satırda).

### H01-bağımlılık-tavanı
- **Operasyonel tanım:** UPF/ED/protein/lif-ayarlaması-yapılmamış GI/GL-karşılaştırmasının bağımsız-sürücü-kanıtı-olarak taşınamazlığı; ayarlı-analiz tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Eklemli-GI + obezite-trend-serisi YOK çıkar · güven: yüksek (%70) · doğrulama ölçütü: seri-taraması kayıtlı sonucu
### Ö2 — Rafine-tahıl/GI × prospektif-adipozite sinyali tavanlı/heterojen çıkar · güven: orta (%55) · doğrulama ölçütü: kohort-taraması (Wan/Lim K5'te yüzleşilir)
### Ö3 — 2024–26 güncellemesi boş-dönmez-ama-sürücü-üretmez · güven: orta (%55) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö4 — Aleyhte BULUNACAK: çocuk-null + GI/GL-RKÇ-küçük/heterojen sinyali · güven: orta-yüksek (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — H01/UPF-bağımlılığı + insülin/mTORC1-tavanı + FFQ-tavanı karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2 — prospektif-pozitifler (Wan/Lim) eklemli-seriye taşınmak istenebilir.
### Taban-oran tahmini: Karbonhidrat-kapanış sınıfı (ilk kez); Ö4-kalibrasyonu %60 (T349'da Fig-ters-ile-kapandı).
### FALSİFİKATÖR: Eklemli-sıfır + prospektif-tavanlı/heterojen + RKÇ-küçük → "GI-sürücüsü" ÖLÜR (VA-187 kapanır; mediatör/izin-verici-hükmü korunur). Tersi (prospektif-adipozite + sert-RKÇ): AJAR (H01-ayrımlı).

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Wan-2023-nişasta + Lim-2021-pirinç + Wu-2026/Ni-2022-düşük-GI-RKÇ) + K5b çocuk-null + K5c H01/UPF-ayarı/FFQ-tavanı; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 üç tanım (eklemli-seri, prospektif-GI, H01-tavanı); tanımsız terim yok.
- **Chunk planı:** indeks-önce (iddia-defteri-index); yalnız hedef VA-187; çapraz-chunk iddia-no takibi (1091 + Ç-61; aynı Fig'e ikinci-sayı yok).
- **Paralel batch'ler bağımsız mı:** evet — 6 kayıt dosyası (ayrı yollar, paylaşılan dosya yok, sıralama-varsayımı yok).
- **Trigger-vs-background:** Z1 (eklemli-trend) + Z2/Z4 (prospektif + doz) + Z5 (düşük-GI-RKÇ/insülin-clamp) ayrı ayaklarda; toplam-enerji-etkisi GI-özgüllüğü sayılmayacak (yön-tavanı).
- **Yanlış varsayımlar:** (a) prospektif-pozitif = bağımsız-sürücü (H01-örtüşmesi çürütür); (b) RKÇ-küçük-kayıp = popülasyon-sürücüsü (I² %92-93 heterojenliği); (c) FFQ-GI = ölçülen-maruziyet (D3z-tavanı). Ucuz alternatif: çocuk-null + Wu/Ni-heterojenliği önce okunur (tek Fig, öldürücü-tavan adayı).
- **Revizyon:** K5b'ye ülke/SES-gradyanı eklendi (T271-Ç-61 dersi); registry-kolu düşük-GI-RKÇ-sert-sonlanımla sınırlandı. Plan revize edildi, swarm'a hazır (Stage-3'te tek-mesajda).

---

## 3. ARAMA DALGALARI ( Europe PMC REST + web + ClinicalTrials.gov; 2026-11-04 damgalı — Stage-3'te koşulacak)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | `TITLE_ABS:(("glycemic index" OR "glycemic load" OR "refined grain") AND TITLE_ABS:(trend OR "time series" OR "supply") AND TITLE_ABS:(obesity OR "body weight" OR BMI))` | GI/arz-trend + eklemli-seri |
| L2 | `TITLE_ABS:(("glycemic index" OR "glycemic load" OR "refined grain" OR "white rice") AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND TITLE_ABS:(prospective OR cohort OR longitudinal))` | prospektif-kohort |
| L3 | 2024–2026: düşük-GI/GL-RKÇ + glisemik-yük-güncellemesi | yeni-pencere |
| K5a | En-güçlü-pro (Wan-2023-nişasta/rafine-tahıl + Lim-2021-beyaz-pirinç + Wu-2026/Ni-2022-düşük-GI-RKÇ) | aleyhte-çekirdek |
| K5b | Çocuk-null + ülke/SES-gradyanı + glisemik-yük-küresel-seri | ayrım/tavan |
| K5c | ClinicalTrials.gov düşük-GI-RKÇ + insülin-clamp + H01/UPF-ayarı + FFQ-tavanı | registry/konfounder |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va187-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. Omurga yeniden okunmaz.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: 96-hit ilk-25 → 0 dörtlü-eklemli; tek Fig-bekleyen Grasgruber-2025-FAOSTAT (supplement-açılmadı); kayıt: va187-gi-trend-eklemli (TASLAK) → 1377.
- L2: 290-hit tek-sorgu ilk-25 + 3-core → 0 Fig-prospektif (Mogensen/CUME/makarna abstract-düzeyi, FFQ+H01-tavanlı); kayıt: va187-prospektif-kohort (TASLAK) → 1378-bağlamı.
- L3: düşük-GI-RKÇ sinyali Ni-2022-Fig (kilo −2,65 I²-%87; BMI≥24hf −2,02 I²-%0) → 1379.
- K5a: Wan-2023-BMJ-Fig (n=136.432, GI +1,2/10-birim, nişasta +1,5/100g, rafine +0,8/100g, obez-etkileşim-4-5kat; H01-ayarsız) → 1378. Lim-2021 mined-link.
- K5b: çocuk-RKÇ-Fig-null (n=634, 15/15-null, BMIz −0,03) → 1379 (öldürücü-tavan).
- K5c: 8-registry (R1-R6 GI/GL + R7-R8 clamp); hiçbirinde bağımsız-GI-analizi yok → H01-tavanı kayıtta.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro Wan-2023 gerçek sinyal taşır ama H01-bağımlı (UPF/ED-ayarı-yok, FFQ-D3z, concurrent-4y) → bağımsız-sürücü kuramaz.
- En-güçlü-null çocuk-manipülatif-null (GI manipüle edildi, adipozite oynamadı) + Ni-heterojenliği → sürücü-hükmü çöker.
- Falsifikatör: ATEŞLENDİ (ölüm-kolu). Eklemli-sıfır (1377) + H01-bağımlı-sinyal (1378) + manipülatif-null/heterojen (1379) → **GI-sürücüsü ÖLDÜ; VA-187 kapandı** (1380). Mediatör/izin-verici-hükmü-korundu.

## 6. K13 SONUCU

| Ö1 (eklemli-sıfır) | ✅ **TUTTU** | 96-hit-0 dörtlü |
| Ö2 (prospektif-tavanlı) | ✅ **TUTTU** | Wan-sinyal-var-ama-H01-bağımlı |
| Ö3 (güncelleme) | ⚠️ **KISMEN** | Pencere-boş-değil-sürücü-yok |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Çocuk-null + Ni-heterojen (öldürücü-tavan) |
| Ö5 (H01-tavanı) | ✅ **TUTTU** | UPF/ED-ayarsız + FFQ-D3z + clamp-tavanı |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korku boşa çıkmadı — sinyal H01'e yapıştı |
| Kendi hatam | — | Plan-hatası yok; Ö3-kısmi kalıp-devam |

## 7. YENİ İDDİALAR (1377+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1377 | Eklemli-sıfır: 96-hit-0 dörtlü | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1378 | Wan-2023-Fig: karb-değişimi × 4y-kilo (H01-ayarsız) | D3z/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1379 | Çocuk-null + düşük-GI-heterojen (öldürücü-tavan) | D2/E1 | korele (null) | kanıtlı (Fig; tavanlı) |
| 1380 | T350 kapanış: GI-sürücüsü öldü; VA-187 kapandı | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-187'ye betik/rapor YOK (stale borcu yok); omurga dokunulmadı. Peer kayıtları alıntılanmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-350-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va187-*.md` (6 yeni) · `02_LITERATUR/iddia-defteri.md` (1377+, ≤400 krk, D/E + aleyhte dolu) · `INDEX.md` DURUM (1 satır) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunulmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar (PROJE_RAPORU_FINAL, KLINIK-TAMIR-REHBERI) · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\kontrol.ps1` → `python aikit.py check obezite-mekanizma-projesi` (AIKit klasöründen; guidelines FAIL ise update_knowledge_base.py).
- **Riskler:** FFQ-D3z-tavanı; RKÇ-heterojenliği (I² %92-93); H01/UPF-örtüşmesi; insülin-belirteç-karışması; küresel-seri-yokluğu.
