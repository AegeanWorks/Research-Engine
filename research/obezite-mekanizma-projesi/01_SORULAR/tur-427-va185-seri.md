# TUR 427: VA-185 — PESTİSİT-KARIŞIM-ZAMAN-SERİSİ TURU (SERİ-0 + KARIŞIM-6 + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-YİRMİÜÇÜNCÜ)

`#VA-185` `#pestisit` `#time-series` `#karışım` `#DDE`

**Tarih:** 2026-11-06
**Hedef:** VA-185 (pestisit-karışımı: DDE/HCB/PCB/OP; time-series kolu yirmi-üçüncü turu): ortak-seri-avı + 6-kohort-karışımı + K5-null + 3-tavan. Birinci VA-185 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + karışım-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + karışım-tutarlı-pozitif → GÜÇLENİR; heterojenite-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1692+ (disk-doğrulamalı: 1687 tekil, max 1687).
**Sıra-güvenliği:** max-id + VA-185-yeni-dosya-yokluğu (va185-*) yazım-ÖNCESİ diskten doğrulandı (T340–T426 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T427-satırı K0-T428-birleştirme-kuralıyla (T392-T426 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Karışım-seri-kriteri-1
- **Operasyonel tanım:** DDE/HCB/PCB/OP-karışımı + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; kohort-tekil + joint-seri-ayrı).
- **Ölçüm:** joint-0/25-taraması + 6-kohort-karışımı (CHDS/INMA/SELMA/MCS/Teen/MIREC).

### Karışım-kuralı-1
- **Operasyonel tanım:** BKMR/BWQS-ayrışması (HCB-ağırlıklı + DDE-sürücü-değil + PCB-null); Rouxel-kapalı-borcu.
- **Ölçüm:** OC-BWQS-β + grup-ağırlığı + kuartil-OR.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-karışım-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: joint-0/25-taraması
### Ö2 — Karışım-6-paneli çıkar (BKMR/WQS + kohort) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: heterojenite + tek-spot + ters-nedensellik · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — karışım-tutarlı-çıkar (heterojen-çıktı).
### Taban-oran tahmini: time-series-sınıfı (yirmi-üçüncü); Ö4-kalibrasyonu %60 (T426'da açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + karışım-tutarlı → GÜÇLENİR; heterojenite-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Warner-BKMR + HELIX-BWQS) + K5b null (Warner-kız-null + Tang-PCB-null + Díaz-ters) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-185; çapraz-chunk iddia-no takibi (1692+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va185-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (biyomonitoring-serisi) + Z2/Z4 (karışım + doz) + Z5 (seçim-doğal-deney + PAF) ayrı ayaklarda; tek-kohort-pozitif karışım-kanıtı sayılmayacak.
- **Yanlış varsayımlar:** (a) karışım-pozitif=tutarlı (heterojenite-tavanı); (b) BKMR-ağırlık=nedensellik (yöntem-tavanı); (c) kesit=dizi (zaman-tavanı); (d) kapalı-kayıt=kanıt (erişim-tavanı). Ucuz alternatif: Warner-Fig1 + Tang-Tab2 + Díaz-Tab2 önce okunur.
- **Revizyon:** K5c'ye Rouxel-kapalı-borcu eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Karışım × trend × obesity (joint-0/25) | seri-avı (0) |
| L2 | Warner-BKMR + HELIX-BWQS + 6-kohort | karışım-6 (Fig) |
| L3 | Warner-kız-null + Tang-PCB-null + Díaz-ters | K5-null |
| K5a | En-güçlü-pro (HCB-ağırlıklı + DDE-sürücü-değil) | aleyhte-çekirdek |
| K5b | Null (kız-null + PCB-null + ters-yön) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + bileşen + ters) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va185-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (joint-0/25; CHDS/INMA/SELMA/MCS/Teen/MIREC-karışık; longitudinal-kohort-VAR); kayıt TASLAK → 1692-bağlamı.
- L2: karışım-6 (Warner-BKMR + HELIX-BWQS-β-+0.22 + Rouxel-borçlu); kayıt: va185-karisim-kohort.md → 1693.
- L3: K5-null (Warner-kız-null + Tang-ΣPCB-β-+0.03-ns + Díaz-ters; bariatrik-mobilizasyon); kayıt: va185-k5-null.md → 1694.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va185-k5c-tavan.md → 1694-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro HCB-ağırlıklı-kutup (BWQS-0.51 + OC-β-+0.22) AMA DDE-sürücü-değil + PCB-null + Rouxel-kapalı.
- En-güçlü-null kız-null + PCB-null + ters-yön (mobilizasyon/seyreltme).
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + karışım-tutarlı-YOK). → **VA-185 AÇIK-SÜRER (HCB-ağırlıklı + heterojenite; KAPANMADI)** (1695). Revival: eklemli-seri + BKMR-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | joint-0/25 + kohort-VAR |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | Warner + HELIX-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | joint-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | heterojenite + ters-yön |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — heterojen-çıktı |
| Kendi hatam | Ö2-iyimserdim | Karışım-tutarlılığı-bekledim; bileşen-ayrımı-korundu |

## 7. YENİ İDDİALAR (1692+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1692 | Seri-0 (joint-0/25; 6-kohort-karışık; longitudinal-VAR) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1693 | Karışım-6 (Warner-BKMR + HELIX-BWQS + Rouxel-borçlu) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1694 | K5-null (kız-null + PCB-null + ters-yön; bariatrik-mobilizasyon) | D3/E1 | korele (null/ters) | kanıtlı |
| 1695 | T427 ara-hüküm: VA-185 AÇIK-SÜRER (HCB + heterojenite) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-185'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-427-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va185-*.md` (4 yeni) · `02_LITERATUR/iddia-defteri.md` (1692+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** bileşen-heterojenite-tavanı; kapalı-kayıt-borcu; ters-nedensellik-açığı; kesit-tavanı.
