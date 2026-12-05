# TUR 442: VA-155 — PNN-SÜLFASYON-KODU TURU (KISMİ-COĞRAFYA + HUANG-NULL + KOD-YOK; AÇIK-KALDI)

`#VA-155` `#PNN` `#sülfasyon` `#AgRP` `#WFA`

**Tarih:** 2026-11-06
**Hedef:** VA-155 (hipotalamik PNN C4S/C6S sülfasyon kodu: Kuczynski/Mirzadeh/Beddows + Huang-null + harita-avı): kısmi-coğrafya + reseptör-bağlantısızlık + C4S-spesifik-yokluk; AÇIK-KALDI (kod-haritası-YOK).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi kod-kriteri + harita-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Kod-kuralı: AgRP-spesifik-C4S-antikor/MS → GÜÇLENİR; WFA-agnostik-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** Sun-2024-kapalı (TASLAK; Fig-sayısı taşınmadı). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1749+ (disk-doğrulamalı: 1748 tekil, max 1748; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-155-yeni-dosya-yokluğu (va155-*) yazım-ÖNCESİ diskten doğrulandı (T340–T441 dersi: tur-dosyası-numarası da diskten; LEDGER-ÖNCE kuralı uygulandı).
**K0-güvenliği:** 36.0 KB sınırda; T442-satırı K0-T443-birleştirme-kuralıyla (T392-T441 satırı genişletilir).

---

## 0. TUR-KAPSAMLI KOD TANIMI (okuma öncesi)

### Kod-kriteri-1
- **Operasyonel tanım:** AgRP-spesifik-C4S-antikor/MS-Fig (sülfasyon-kod-noktası); WFA/homolog/bedelsiz-patoloji KOD-DEĞİL.
- **Ölçüm:** Fig-kaydı + titre-eğrisi + reseptör-bağlantısı (PTPRσ/köprü-varlığı).

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — AgRP-spesifik-sülfasyon-haritası BULUNMAZ · güven: yüksek (%85) · doğrulama ölçütü: hitCount-taraması
### Ö2 — Kısmi-coğrafya çıkar (agrecan-bariyeri + P0-P90 + C4S-patoloji) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%75) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: homolog-null + reseptör-bağlantısızlık · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — harita-tam-çıkar (kısmi-çıktı).
### Taban-oran tahmini: temel-sınıf (birinci); Ö4-kalibrasyonu %60 (T441'de kapandı).
### FALSİFİKATÖR (çift-yönlü): AgRP-spesifik-MS + reseptör-bağlantısı → GÜÇLENİR; WFA-agnostik-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (agrecan-bariyeri + olgunlaşma + patoloji) + K5b null (homolog-null + reseptör-bağlantısızlık) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 kod-kriteri; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-155; çapraz-chunk iddia-no takibi (1749+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va155-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (coğrafya-serisi) + Z2/Z4 (müdahale + doz) + Z5 (rescue-doğal-deney + sulkus) ayrı ayaklarda; WFA-yoğunluğu sülfasyon-kodu sayılmayacak.
- **Yanlış varsayımlar:** (a) WFA=sülfasyon-özgüllüğü (agnostik-tavanı); (b) akut-kronik-aynı (pencere-tavanı); (c) hayvan=insan (tür-tavanı); (d) Sun-açılmadı=açılabilir (erişim-tavanı — borca yazıldı). Ucuz alternatif: Kuczynski-Fig3 + Huang-Fig4 + Beddows-Fig2 önce okunur.
- **Revizyon:** K5c'ye Sun-kapalı-borcu eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Fig taraması; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Agrecan/PNN × ARC/AgRP × coğrafya (Fig-düzeyi) | harita-avı (kısmi) |
| L2 | Kuczynski + Mirzadeh + Beddows (+Sun-TASLAK) | panel-4 (3-Fig) |
| L3 | Huang-hCA2-null + reseptör-köprü-YOK | K5-null |
| K5a | En-güçlü-pro (bariyer + olgunlaşma + patoloji) | aleyhte-çekirdek |
| K5b | Null (homolog + bağlantısızlık) | ayrım/tavan |
| K5c | 3-tavan (hayvan + hücre + insan) | konfounder/tavan |

Fig-düzeyinde okuma → `02_LITERATUR/kayitlar/va155-*.md` (4 dosya; 1 TASLAK-av). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: kısmi-coğrafya (agrecan-~%90/NPY + P0-P90 + patoloji; C4S-agnostik); kayıt: va155-harita-avi.md → 1749.
- L2: panel-3/4-Fig (Kuczynski + Mirzadeh + Beddows; Sun-TASLAK-borçlu); kayıt: va155-dortlu-panel.md → 1749-bağlamı.
- L3: K5-null (Huang-CA2-sınırlı + POMC-boş + köprü-YOK); kayıt: va155-k5-null.md → 1750.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va155-k5c-tavan.md → 1750-bağlamı).
- Harita-YOK (C4S/C6S-spesifik-spatial-YOK + CHST11-YOK + MS-bölge-dışı); kayıt: va155-harita-avi.md → 1751.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro coğrafya-kutbu (bariyer + olgunlaşma + patoloji) AMA sülfasyon-agnostik.
- En-güçlü-null homolog-sınır (VMH/DMH/POMC-null) + ChABC-kurtarma-genel + sulkus.
- Falsifikatör: ATEŞLENMEDİ (temel-kol). Killer-yok (kod-haritası-YOK). → **VA-155 AÇIK (COĞRAFYA-VAR + KOD-YOK; KAPANMADI)** (1752). Revival: AgRP-spesifik-C4S-antikor/MS + reseptör-bağlantısı.

## 6. K13 SONCU

| Ö1 (harita-yok) | ✅ **TUTTU-kısmi** | coğrafya-VAR + kod-YOK |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 3-panel-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | — |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | null-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — kısmi-çıktı |
| Kendi hatam | Ö2-iyimserdim | Haritayı-tam-bekledim; agnostik-ayrımı-korundu |

## 7. YENİ İDDİALAR (1749+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1749 | Agrecan/PNN-kısmi (Kuczynski + Mirzadeh + Beddows; Sun-borçlu) | D1/E2 | katkılı (kısmi) | kanıtlı (Fig; tavanlı) |
| 1750 | K5-null (Huang-CA2-sınırlı + POMC-boş + köprü-YOK) | D1/E2 | korele (null) | kanıtlı |
| 1751 | Harita-YOK (C4S/C6S-sülfasyon-kodu spatial-YOK) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1752 | T442 ara-hüküm: VA-155 AÇIK (coğrafya + kod-YOK) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-155'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** 02_LITERATUR/iddia-defteri.md (canonical, 1749+, ÖNCE-YAZILDI) · `01_SORULAR/tur-442-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va155-*.md` (4 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** WFA-agnostik-tavanı; hayvan-tavanı; Sun-kapalı-borcu; insan-YOK-tavanı.
