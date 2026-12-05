# TUR 408: VA-163 — SEZARYEN-ZAMAN-SERİSİ TURU (SERİ-1 + SIBLING-PANEL + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-DÖRDÜNCÜ)

`#VA-163` `#sezaryen` `#time-series` `#sibling` `#endikasyon`

**Tarih:** 2026-11-06
**Hedef:** VA-163 (sezaryen zaman serisi; time-series kolu dördüncü turu): Mekonnen-seri + 8-kaynak-sibling-paneli + K5-null + 3-tavan. Birinci VA-163 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + sibling-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + sibling-pozitif → GÜÇLENİR; sibling-null-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı (Fig-yeniden-digitize-YOK). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1616+ (disk-doğrulamalı: 1615 tekil, max 1615).
**Sıra-güvenliği:** max-id + VA-163-yeni-dosya-yokluğu (va163-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T408-satırı K0-T409-birleştirme-kuralıyla (T392-T407 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Sezaryen-seri-kriteri-1
- **Operasyonel tanım:** Sezaryen-hızı + obezite/BMI-eş-ölçümü (≥2 zaman-noktası Fig/Tab; perinatal-registry/ulusal-kayıt; tek-pencere-kohort-ayrı).
- **Ölçüm:** hitCount-1281-taraması + Mekonnen-PAF-ayrışması (yıl-etkisi-BMI-ayarlı-sabit).

### Sibling-kuralı-2
- **Operasyonel tanım:** Within/between-ayrışımlı + family-FE + elektif/acil-sınıfı (Rifas-βw + Ahlqvist-RRR + MCS-tam-sıfır).
- **Ölçüm:** Tab-2/Tab-4-sayıları; between→within-sönmesi.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-sezaryen-obezite-serisi BULUNUR (1-aday) · güven: orta (%55) · doğrulama ölçütü: hitCount-1281-taraması
### Ö2 — Sibling-paneli çıkar (8-kaynak) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: sibling-null + elektif/acil-çift-null · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1-yönü — seri-BMI-eş-ölçümsüz-çıkar (ayrışma-borcu).
### Taban-oran tahmini: time-series-sınıfı (dördüncü); Ö4-kalibrasyonu %60 (T407'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + sibling-pozitif → GÜÇLENİR; sibling-null-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Mekonnen-serisi + Yuan-pop + Mínguez-planlı) + K5b null (sibling-panel + elektif/acil-çift-null + MCS-tam-sıfır) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-163; çapraz-chunk iddia-no takibi (1616+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va163-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (registry-serisi) + Z2/Z4 (sibling + elektif/acil + doz) + Z5 (aile-doğal-kontrol + endikasyon) ayrı ayaklarda; between-pozitif within-null-ile-birlikte-okunacak.
- **Yanlış varsayımlar:** (a) pop-pozitif=nedensellik (sibling-tavanı); (b) sezaryen-tekil-seri=eş-seri (BMI-tavanı); (c) PAF-birleşik=ayrışmış (PAF-tavanı); (d) MCS-tam-sıfır=genel-null (tek-kohort-tavanı). Ucuz alternatif: Mekonnen-Tab1-4 + Rifas-Tab2 + Ahlqvist-Tab2 önce okunur.
- **Revizyon:** K5c'ye PAF-birleşik-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Sezaryen × trend/rate × obesity/BMI (hitCount-1281) | seri-avı (1) |
| L2 | 8-kaynak-sibling-paneli (Yuan/Rifas/Hawkins/Ahlqvist/...) | sibling (Fig) |
| L3 | MCS-tam-sıfır + elektif/acil-çift-null + endikasyon | K5-null |
| K5a | En-güçlü-pro (Mekonnen + Yuan-pop + Mínguez) | aleyhte-çekirdek |
| K5b | Null (sibling + çift-null + tam-sıfır) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + endikasyon + elektif/acil) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va163-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-1 (Mekonnen-Victoria; sezaryen-%27.6→%33.2 + BMI-tabaka + PAF-%14.8-birleşik; yıl-etkisi-BMI-ayarlı-sabit); kayıt TASLAK → 1616.
- L2: sibling-panel-8 (within/between + FE + DXA/BIA; Rifas-βw + Ahlqvist-RRR); kayıt: va163-sibling-kohort.md → 1617.
- L3: K5-null (MCS-planlı-+0.00-tam-sıfır + elektif/acil-çift-null + endikasyon-gradyanı); kayıt: va163-k5-null.md → 1618.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va163-k5c-tavan.md → 1618-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro registry-serisi AMA yıl-etkisi-BMI-ayarında-sabit (obezite-artışı-trendi-açıklamaz) + PAF-birleşik-ayrışmaz.
- En-güçlü-null sibling-sönmesi (between→within) + çift-null + tam-sıfır + endikasyon-gradyanı.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (sibling-pozitif-YOK). → **VA-163 AÇIK-SÜRER (seri-VAR + sibling-NULL; KAPANMADI)** (1619). Revival: BMI-ayarlı-PAF-ayrışması + sibling-pozitif.

## 6. K13 SONCU

| Ö1 (seri-1) | ✅ **TUTTU** | Mekonnen-Tab1-4-Fig-düzeyinde |
| Ö2 (sibling-paneli) | ✅ **TUTTU** | 8-kaynak-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | yıl-etkisi-sabit |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | üçlü-null + gradyan |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö1-yönü | Korku-gerçekleşti — BMI-eş-ölçüm-ayrışmadı |
| Kendi hatam | Ö1-iyimserdim | Eş-seriyi-nedensel-sandım; PAF-ayrışması-korundu |

## 7. YENİ İDDİALAR (1616+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1616 | Seri-1 (Mekonnen-Victoria; sezaryen-%27.6→%33.2 + PAF-%14.8; yıl-etkisi-sabit) | D9/E4 | korele (seri/tavanlı) | kanıtlı (yokluk-dahil) |
| 1617 | Sibling-panel-8 (within/between + FE + DXA; Rifas-βw + Ahlqvist-RRR) | D4/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1618 | K5-null (MCS-tam-sıfır + elektif/acil-çift-null + endikasyon) | D3/E1 | korele (null) | kanıtlı |
| 1619 | T408 ara-hüküm: VA-163 AÇIK-SÜRER (seri + sibling-null) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-163'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-408-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va163-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1616+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** PAF-birleşik-tavanı; between/within-gerilimi; endikasyon-körlüğü; tek-kohort-null.
