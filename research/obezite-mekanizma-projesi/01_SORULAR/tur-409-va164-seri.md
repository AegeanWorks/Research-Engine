# TUR 409: VA-164 — EMZİRME-ZAMAN-SERİSİ TURU (SERİ-0 + SİBLİNG-PROTEİN + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-BEŞİNCİ)

`#VA-164` `#emzirme` `#time-series` `#protein` `#sibling`

**Tarih:** 2026-11-06
**Hedef:** VA-164 (emzirme/formül-protein zaman serisi; time-series kolu beşinci turu): kesintisiz-seri-avı + sibling-protein-paneli + K5-null + 3-tavan. Birinci VA-164 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + eksklüzivite-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + sibling-pozitif → GÜÇLENİR; sibling-null-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. T248/T326-omurgası yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1620+ (disk-doğrulamalı: 1619 tekil, max 1619).
**Sıra-güvenliği:** max-id + VA-164-yeni-dosya-yokluğu (va164-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T409-satırı K0-T410-birleştirme-kuralıyla (T392-T408 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Emzirme-seri-kriteri-1
- **Operasyonel tanım:** Emzirme/formül-protein + kilo/BMI/obezite-eş-serisi (≥2 zaman-noktası Fig/Tab; protein-RCT-tekil + Han-tekil-seri-ayrı).
- **Ölçüm:** hitCount-2254-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Eksklüzivite-kuralı-1
- **Operasyonel tanım:** EKSKLÜZİV-vs-parsiyel ayrımı-YOKSA doz-hükmü-kurulamaz (any-BF ever/never + süre-karışık; tek-gerçek-eksklüziv Huus-2008).
- **Ölçüm:** kohort-soru-formu; PROBIT-deneysel-eksklüzivite-ayrı-satırda.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-emzirme-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-2254-taraması
### Ö2 — Sibling-protein-paneli çıkar (RCT + kohort) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: sibling-sönümü + PROBIT-null · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — protein-RCT-pozitif-çıkar (CHOP-merdiveni).
### Taban-oran tahmini: time-series-sınıfı (beşinci); Ö4-kalibrasyonu %60 (T408'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + sibling-pozitif → GÜÇLENİR; sibling-null-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (CHOP-protein + PROBIT-deneysel) + K5b null (sibling-sönümü + Hawkins-FE + Brion-heterojenite) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-164; çapraz-chunk iddia-no takibi (1620+; T248/T326-ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va164-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (emzirme-trendi) + Z2/Z4 (sibling + protein + doz) + Z5 (PROBIT-doğal-deney + SES) ayrı ayaklarda; any-BF-korelasyonu eksklüziv-kanıt sayılmayacak.
- **Yanlış varsayımlar:** (a) any-BF=eksklüziv (eksklüzivite-tavanı); (b) protein-RCT=emzirme-kanıtı (maruziyet-tavanı); (c) kesit=dizi (zaman-tavanı); (d) Vad-SES'siz=ağırlıklı (kapı-tavanı). Ucuz alternatif: Weber-Tab2 + Hawkins-Tab2/3 + Colen-Tab önce okunur.
- **Revizyon:** K5c'ye Huus-tek-gerçek-eksklüziv eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Emzirme/formül × trend/protein × obesity/BMI (hitCount-2254) | seri-avı (0) |
| L2 | CHOP-protein-RCT + sibling-kohortlar + PROBIT-çapa | protein-sibling (Fig) |
| L3 | Hawkins-FE-null + Brion-heterojenite + SES | K5-null |
| K5a | En-güçlü-pro (protein-RCT + PROBIT-deneysel) | aleyhte-çekirdek |
| K5b | Null (sibling-sönümü + işaret-dönmesi) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + SES + protein-ölçüm) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va164-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-2254; üç-kavramlı-seri-YOK; Han-tekil-kilosuz + Weber/ToMI-tekil-RCT); kayıt TASLAK → 1620-bağlamı.
- L2: sibling-protein (CHOP-OR-2.43 + Totzauer-rebound + PROBIT-deneysel + sibling-sönümü); kayıt: va164-sibling-protein.md → 1621.
- L3: K5-null (Hawkins-FE-OR-0.97 + β-−0.04; between→within-sönümü; eksklüzivite-YOK); kayıt: va164-k5-null.md → 1622.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va164-k5c-tavan.md → 1622-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro protein-RCT-kutbu (OR-2.43 + rebound + deneysel-eksklüzivite) AMA emzirme-maruziyeti-değil (formül-proteini); sibling-any-BF-söner/işaret-döner.
- PROBIT-deneysel-küçük-etki (BMI-+0.19 + OR-1.18) + Huus-tek-gerçek-eksklüziv-null.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + sibling-pozitif-YOK). → **VA-164 AÇIK-SÜRER (protein-PRO + emzirme-NULL; KAPANMADI)** (1623). Revival: eksklüziv-sibling + protein-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-2254 + eş-seri-0 |
| Ö2 (protein-pro) | ✅ **TUTTU** | OR-2.43-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | sibling-sönümü + PROBIT |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — protein-RCT-pozitif-çıktı |
| Kendi hatam | Ö2-iyimserdim | Protein-RCT'yi-emzirme-kanıtı-sandım; maruziyet-ayrımı-korundu |

## 7. YENİ İDDİALAR (1620+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1620 | Seri-0 (hitCount-2254; üç-kavramlı-seri-YOK; Han/Weber-tekil) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1621 | Protein-sibling (CHOP-OR-2.43 + PROBIT-deneysel + sibling-sönümü) | D2/D3 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1622 | K5-null (Hawkins-FE-OR-0.97 + β-−0.04; between→within-sönümü) | D3/E1 | korele (null) | kanıtlı |
| 1623 | T409 ara-hüküm: VA-164 AÇIK-SÜRER (protein-PRO + emzirme-NULL) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-164'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); T248/T326 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-409-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va164-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1620+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · T248/T326 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** any-BF/eksklüziv-karışması; protein/emzirme-maruziyet-ayrımı; SES-rezidüeli; tek-gerçek-eksklüziv.
