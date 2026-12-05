# TUR 430: VA-188 — KALICI-PESTİSİT-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-5 + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-YİRMİALTINCI)

`#VA-188` `#kalıcı-pestisit` `#time-series` `#DDT` `#HCB`

**Tarih:** 2026-11-06
**Hedef:** VA-188 (kalıcı-pestisit: DDT/DDE/HCB; time-series kolu yirmi-altıncı turu): kesintisiz-seri-avı + kohort-5-paneli + K5-null + 3-tavan. Birinci VA-188 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + panel-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + kohort-tutarlı-pozitif → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1704+ (disk-doğrulamalı: 1703 tekil, max 1703).
**Sıra-güvenliği:** max-id + VA-188-yeni-dosya-yokluğu (va188-*) yazım-ÖNCESİ diskten doğrulandı (T340–T429 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T430-satırı K0-T431-birleştirme-kuralıyla (T392-T429 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Pestisit-seri-kriteri-1
- **Operasyonel tanım:** DDT/DDE/HCB + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; NHANES-havuzu + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-41-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Panel-kuralı-1
- **Operasyonel tanım:** 5-kohort-heterojenite-paneli (Warner-null + Valvi-ters-U + Rhea-HCB + INMA + Curtis-bariatrik); tek-spot + seyreltme-tavanlı.
- **Ölçüm:** Tab-doz + ters-U-merdiveni + mobilizasyon-köprüsü.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-pestisit-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-41-taraması
### Ö2 — Kohort-5-paneli çıkar (Warner + Valvi + Rhea + INMA + Curtis) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: null-merdiveni + ters-yön + remobilizasyon · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-pozitif-çıkar (heterojen-çıktı).
### Taban-oran tahmini: time-series-sınıfı (yirmi-altıncı); Ö4-kalibrasyonu %60 (T429'da açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + kohort-tutarlı → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Warner-9y-kız + Rhea-HCB + INMA) + K5b null (Warner-tam-null + Burns-ters + Elobeid-karışık) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-188; çapraz-chunk iddia-no takibi (1704+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va188-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (biyomonitoring-serisi) + Z2/Z4 (kohort + doz) + Z5 (seçim-doğal-deney + PAF) ayrı ayaklarda; tek-spot tekrarlı-sanılmayacak.
- **Yanlış varsayımlar:** (a) kesit=dizi (zaman-tavanı); (b) tek-spot=kronik-maruziyet (pencere-tavanı); (c) ters-yön=koruma (nedensellik-tavanı); (d) Marmara-tekil=genel (örneklem-tavanı). Ucuz alternatif: Warner-Tab2 + Burns-Tab3 + Valvi-Tab3 önce okunur.
- **Revizyon:** K5c'ye Curtis-bariatrik-köprüsü eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Pestisit × trend/NHANES × obesity (hitCount-41) | seri-avı (0) |
| L2 | Warner + Valvi + Rhea + INMA + Curtis-paneli | kohort-5 (Fig) |
| L3 | Warner-null + Burns-ters + Elobeid-karışık | K5-null |
| K5a | En-güçlü-pro (kız-IR + HCB + ters-U) | aleyhte-çekirdek |
| K5b | Null (tam-null + ters-merdiven) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + depo + ters) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va188-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-41; üç-kavramlı-seri-YOK; Kanarya-PREDIMED-ayrı-metabolik + süt/gebe-vekil); kayıt TASLAK → 1704-bağlamı.
- L2: kohort-5 (n270 + ters-U + HCB-dalga + INMA + bariatrik-köprü); kayıt: va188-kohort-panel.md → 1705.
- L3: K5-null (Warner-tam-null + Burns-ters + Elobeid-karışık); kayıt: va188-k5-null.md → 1706.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va188-k5c-tavan.md → 1706-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro heterojen-kutup (Warner-kız + Rhea-HCB + INMA-ters-U) + bariatrik-remobilizasyon.
- En-güçlü-null tam-null + ters-merdiven (Burns −1.37 + Valvi-ters + Marmara-null).
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-tutarlı-YOK). → **VA-188 AÇIK-SÜRER (heterojen + ters-yön; KAPANMADI)** (1707). Revival: tekrarlı-biyomonitoring + depo-ayarlı-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-41 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 5-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | null-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — heterojen-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-pozitifi-bekledim; heterojenite-korundu |

## 7. YENİ İDDİALAR (1704+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1704 | Seri-0 (hitCount-41; üç-kavramlı-seri-YOK; Kanarya-ayrı) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1705 | Kohort-5 (n270 + ters-U + HCB-dalga + INMA + köprü) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1706 | K5-null (Warner-tam-null + Burns-ters + Elobeid-karışık) | D3/E1 | korele (null/ters) | kanıtlı |
| 1707 | T430 ara-hüküm: VA-188 AÇIK-SÜRER (heterojen + ters-yön) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-188'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-430-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va188-*.md` (4 yeni) · `02_LITERATUR/iddia-defteri.md` (1704+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** lipofilik-depo-tavanı; kesit-tavanı; ters-yön-açığı; Marmara-tekil-tavanı.
