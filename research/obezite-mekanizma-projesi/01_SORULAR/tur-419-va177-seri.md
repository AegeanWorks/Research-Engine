# TUR 419: VA-177 — EMÜLGATÖR-ZAMAN-SERİSİ TURU (SERİ-0 + UPF-KOHORT + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-ONBEŞİNCİ)

`#VA-177` `#emülgatör` `#time-series` `#UPF` `#kohort`

**Tarih:** 2026-11-06
**Hedef:** VA-177 (emülgatör zaman serisi; time-series kolu on-beşinci turu): kesintisiz-seri-avı + Beslay-UPF-kohortu + doz-paneli + K5-null + 3-tavan. Birinci VA-177 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + katkı-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + doz-yanıt → GÜÇLENİR; UPF-karışması-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1660+ (disk-doğrulamalı: 1659 tekil, max 1659).
**Sıra-güvenliği:** max-id + VA-177-yeni-dosya-yokluğu (va177-*) yazım-ÖNCESİ diskten doğrulandı (T340–T418 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T419-satırı K0-T420-birleştirme-kuralıyla (T392-T418 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Emülgatör-seri-kriteri-1
- **Operasyonel tanım:** Emülgatör-tüketim + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; tüketim-tekil + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-26-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Katkı-kuralı-1
- **Operasyonel tanım:** FFQ-katkı-tahmini + UPF-pay-ayrışması (Atary-4-model-null; Beslay-UPF-pozitif); doz ADI-altı.
- **Ölçüm:** Tab-2/3-null + HR-gradyanı + doz-makası (fare≈50-100×).

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-emülgatör-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-26-taraması
### Ö2 — Tüketim-kohort-paneli çıkar (Beslay + Chassaing + Hall) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: UPF-karışması + karragenan-tam-null + doz-makası · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-pro-çıkar (UPF-katkı-ayrıştı).
### Taban-oran tahmini: time-series-sınıfı (on-beşinci); Ö4-kalibrasyonu %60 (T418'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + doz-yanıt → GÜÇLENİR; UPF-karışması-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Beslay-UPF + Chassaing-doz) + K5b null (Atary-karragenan + FOAM + Wagner) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-177; çapraz-chunk iddia-no takibi (1660+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va177-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (tüketim-trendi) + Z2/Z4 (UPF + katkı + doz) + Z5 (UPF-doğal-karışma + fare) ayrı ayaklarda; katkı-sinyali UPF-vekilinden-ayrıştırılacak.
- **Yanlış varsayımlar:** (a) UPF-pozitif=katkı-pozitif (karışma-tavanı); (b) fare-%1=insan-dozu (doz-tavanı); (c) kesit=dizi (zaman-tavanı); (d) Shah-kapalı=kanıt (erişim-tavanı). Ucuz alternatif: Beslay-Tab2/3 + Atary-Tab2/3 + Chassaing-Fig3 önce okunur.
- **Revizyon:** K5c'ye FOAM-kapalı-borcu eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Emülgatör × trend/intake/consumption × obesity (hitCount-26) | seri-avı (0) |
| L2 | Beslay-UPF + Chassaing-doz + Hall-çapraz + Shah-trend | tüketim-kohort (Fig) |
| L3 | Atary-null + FOAM-kapalı + Wagner | K5-null |
| K5a | En-güçlü-pro (UPF-gradyan + fare-doz) | aleyhte-çekirdek |
| K5b | Null (karragenan-tam-null) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + UPF + doz) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va177-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-26; üç-kavramlı-seri-YOK; Laster-derleme + Um-kesit); kayıt TASLAK → 1660-bağlamı.
- L2: tüketim-kohort (Beslay-n110260-HR-1.26 + Chassaing-doz + Hall-çapraz; Shah-kapalı-borç); kayıt: va177-tuketim-kohort.md → 1661.
- L3: K5-null (Atary-karragenan-tam-null + FOAM-kapalı + Wagner-borç); kayıt: va177-k5-null.md → 1662.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va177-k5c-tavan.md → 1662-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro UPF-gradyanı (HR-1.26 + eğim-katkısı) AMA katkı-ayrışması-null + fare-dozu-insan-dışı.
- En-güçlü-null katkı-tam-null (4-model-sebat + UPF-ayrışmalı).
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + katkı-doz-YOK). → **VA-177 AÇIK-SÜRER (UPF-pro + katkı-null; KAPANMADI)** (1663). Revival: eklemli-seri + katkı-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-26 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | Beslay + Chassaing-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | katkı-null + doz-makası |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — UPF-katkı-ayrıştı |
| Kendi hatam | Ö2-iyimserdim | UPF-proyu-katkı-sanmışım; ayrım-korundu |

## 7. YENİ İDDİALAR (1660+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1660 | Seri-0 (hitCount-26; üç-kavramlı-seri-YOK; Laster-derleme) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1661 | Tüketim-kohort (Beslay-HR-1.26 + Chassaing-doz + Hall-çapraz) | D3z/D6 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1662 | K5-null (Atary-karragenan-tam-null; FOAM-kapalı) | D3z/E1 | korele (null) | kanıtlı |
| 1663 | T419 ara-hüküm: VA-177 AÇIK-SÜRER (UPF-pro + katkı-null) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-177'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-419-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va177-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1660+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** UPF/katkı-karışması; fare-doz-makası; kapalı-kayıt-borcu; kesit-tavanı.
