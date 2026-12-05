# TUR 426: VA-184 — BİSFENOL-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-ÜÇLÜ + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-YİRMİİKİNCİ)

`#VA-184` `#bisfenol` `#time-series` `#BPA` `#kohort`

**Tarih:** 2026-11-06
**Hedef:** VA-184 (BPA/bisfenol zaman serisi; time-series kolu yirmi-ikinci turu): kesintisiz-seri-avı + kohort-üçlüsü + K5-null + 3-tavan. Birinci VA-184 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + kohort-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + kohort-tutarlı-pozitif → GÜÇLENİR; heterojenite-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. **K5-düzeltmesi:** İlk K5-swarm çıktısı konu-dışı (stres/kortizol) yazıldı; T426-K5-DÜZELTME turu aynı tur-içinde koşuldu (va184-k5-bpa-null.md); stres-kaydı ledger-id ALMADI (tavan-bağlamı). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1688+ (disk-doğrulamalı: 1687 tekil, max 1687).
**Sıra-güvenliği:** max-id + VA-184-yeni-dosya-yokluğu (va184-*) yazım-ÖNCESİ diskten doğrulandı (T340–T425 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T426-satırı K0-T427-birleştirme-kuralıyla (T392-T425 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Bisfenol-seri-kriteri-1
- **Operasyonel tanım:** BPA/bisfenol + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; kohort-tekil + trend-tekil-ayrı).
- **Ölçüm:** hitCount-88-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Kohort-kuralı-1
- **Operasyonel tanım:** Hoepner-prospektif + Trasande-kesitsel + Lee-çocuk-üçlüsü (doz-yanıt Fig; prenatal/eşzamanlı-çocuk-pencereleri).
- **Ölçüm:** Tab-doz + kuartil-OR + yeniden-okuma-YOK.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-BPA-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-88-taraması
### Ö2 — Kohort-üçlüsü çıkar (Hoepner + Trasande + Lee) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: heterojenite + tek-spot + ters-nedensellik · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö4-yönü — K5-konusu (stres-çıktı; düzeltme-gerekti).
### Taban-oran tahmini: time-series-sınıfı (yirmi-ikinci); Ö4-kalibrasyonu %60 (T425'te açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + kohort-tutarlı → GÜÇLENİR; heterojenite-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Hoepner/Trasande/Lee) + K5b null (Braun + Harley-ters + Buser-BPA-YOK) + K5c 3-tavan; lehte-geçişten bağımsız. K5-düzeltme tur-içi koşuldu.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-184; çapraz-chunk iddia-no takibi (1688+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 5 kayıt-dosya (va184-*; ayrı yollar, paylaşılan dosya yok; K5-düzeltme ayrı-dosya).
- **Trigger-vs-background:** Z1 (biyomonitoring-serisi) + Z2/Z4 (kohort + doz) + Z5 (seçim-doğal-deney + PAF) ayrı ayaklarda; kesitsel-pozitif prospektif-sanılmayacak.
- **Yanlış varsayımlar:** (a) K5-brifingi=konu (brifing-kayması — düzeltildi); (b) kohort-pozitif=nedensellik (tasarım-tavanı); (c) kesit=dizi (zaman-tavanı); (d) tek-spot=kronik-maruziyet (pencere-tavanı). Ucuz alternatif: Hoepner-Tab2 + Braun-Tab2 + Trasande-Tab2 önce okunur.
- **Revizyon:** K5c'ye brifing-kayması-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | BPA × trend/NHANES × obesity (hitCount-88) | seri-avı (0) |
| L2 | Hoepner-prospektif + Trasande-kesitsel + Lee-çocuk | kohort-üçlü (Fig) |
| L3 | Braun-null + Harley-ters + Buser-BPA-YOK | K5-null (düzeltmeli) |
| K5a | En-güçlü-pro (kohort-paneli) | aleyhte-çekirdek |
| K5b | Null (prospektif-null + ters-köprü) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + tek-spot + ters) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va184-*.md` (5 dosya; 1 D4/E3-tavan + 1 konu-dışı-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-88; üç-kavramlı-seri-YOK; Okubo-tekil + Knox-trend-kilosuz); kayıt TASLAK → 1688-bağlamı.
- L2: kohort-üçlüsü (Hoepner-pro + Trasande-kesit + Lee-çocuk; doz-yanıt Fig); kayıt: va184-kohort-uclu.md → 1689.
- L3: K5-null (Braun-β-0.0-ns + Harley-ters-köprü + Buser-BPA-YOK; stres-kaydı-konu-dışı); kayıt: va184-k5-bpa-null.md → 1690.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va184-k5c-tavan.md → 1690-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro kohort-kutbu (prospektif + kesitsel + çocuk) AMA tek-spot + tasarım-karışık.
- En-güçlü-null prospektif-null (Braun-889-vizit) + ters-köprü + BPA-YOK-kontrolü.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-tutarlı-YOK). → **VA-184 AÇIK-SÜRER (kohort-karışık + seri-YOK; KAPANMADI)** (1691). Revival: tekrarlı-idrar + doz-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-88 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | Hoepner + Trasande + Lee-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU-kısmi** | null-merdiveni (düzeltme-sonrası) |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö4-yönü | Korku-gerçekleşti — K5-konusu-kaydı (stres) |
| Kendi hatam | Ö4-iyimsersiz | Brifing-kaymasını-öngöremedim; düzeltme-tur-içi-koşuldu |

## 7. YENİ İDDİALAR (1688+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1688 | Seri-0 (hitCount-88; üç-kavramlı-seri-YOK; Okubo-tekil) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1689 | Kohort-üçlüsü (Hoepner + Trasande + Lee; doz-yanıt Fig) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1690 | K5-null (Braun-β-0.0-ns + ters-köprü + BPA-YOK-kontrol) | D3/E1 | korele (null) | kanıtlı |
| 1691 | T426 ara-hüküm: VA-184 AÇIK-SÜRER (karışık + seri-YOK) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-184'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-426-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va184-*.md` (5 yeni; 1 D4/E3-tavan + 1 konu-dışı) · `02_LITERATUR/iddia-defteri.md` (1688+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** brifing-kayması-tavanı; tek-spot-pencere-tavanı; kesit-tavanı; BPA-YOK-kontrol-karışması.
