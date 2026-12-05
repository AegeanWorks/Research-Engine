# TUR 433: VA-185 (GERÇEK) — BMR/REE-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-4 + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-YİRMİDOKUZUNCU)

`#VA-185` `#BMR` `#time-series` `#DLW` `#organ`

**Tarih:** 2026-11-06
**Hedef:** GERÇEK VA-185 (BMR/REE: Speakman-DLW + Elia-organ + prospektif-RMR; H32 kapıları; registry-verified; time-series kolu yirmi-dokuzuncu turu): kesintisiz-seri-avı + kohort-dörtlüsü + K5-null + 3-tavan. Birinci GERÇEK VA-185 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + REE-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + tekrarlı-pozitif → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + va185-PFAA yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1716+ (disk-doğrulamalı: 1715 tekil, max 1715).
**Sıra-güvenliği:** max-id + VA-185s-yeni-dosya-yokluğu (va185s-*) yazım-ÖNCESİ diskten doğrulandı (T340–T432 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T433-satırı K0-T434-birleştirme-kuralıyla (T392-T432 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### BMR-seri-kriteri-1
- **Operasyonel tanım:** BMR/REE + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; K8'li: mutlak+baz+payda+dönem+n).
- **Ölçüm:** hitCount-101/8/532/584-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### REE-null-kuralı-1
- **Operasyonel tanım:** Prospektif-null-merdiveni (Anthanont-p0.16 + Fothergill-öngörü-null + Rosenbaum/TRE-null) + ters-yön-köprüsü; tiroid-elendi.
- **Ölçüm:** Tab-null + Fig-ters + kompozisyon-ayarı.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-BMR-eş-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-101-taraması
### Ö2 — Kohort-dörtlüsü çıkar (Pontzer + Speakman + Wang + Cheveldayoff) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: null-merdiveni + tiroid-elendi + proje-ayrışması-geçersiz · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — BEE-düşüşü-kompozisyonla-açıklanır (kısmi-çıktı).
### Taban-oran tahmini: time-series-sınıfı (yirmi-dokuzuncu); Ö4-kalibrasyonu %60 (T432'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + tekrarlı-pozitif → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Speakman-BEE + Wang-organ + Cheveldayoff-soğuk) + K5b null (Anthanont + Fothergill + Rosenbaum/TRE) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-185-gerçek; çapraz-chunk iddia-no takibi (1716+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va185s-*; ayrı yollar, paylaşılan dosya yok; va185-ile-çakışma-YOK).
- **Trigger-vs-background:** Z1 (serum-trendi) + Z2/Z4 (kohort + doz) + Z5 (kompozisyon-doğal-ayırma + MR) ayrı ayaklarda; kesitsel-korelasyon prospektif-sanılmayacak.
- **Yanlış varsayımlar:** (a) BEE-düşüşü=aktivite-düşüşü (kompozisyon-tavanı); (b) kesit=dizi (zaman-tavanı); (c) ham-BMR=ayarlı-BMR (kompozisyon-tavanı); (d) soğuk-RKÇ=serbest-yaşam (ölçek-tavanı). Ucuz alternatif: Speakman-Tab1 + Anthanont-Fig1 + Wang-Fig1 önce okunur.
- **Revizyon:** K5c'ye proje-150-200-geçersiz-notu eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | BMR × trend/time-series × obesity (hitCount-101/8/532/584) | seri-avı (0) |
| L2 | Pontzer + Speakman + Wang + Cheveldayoff | kohort-dörtlü (Fig) |
| L3 | Anthanont + Fothergill + Rosenbaum/TRE | K5-null |
| K5a | En-güçlü-pro (BEE-düşüş + organ + soğuk) | aleyhte-çekirdek |
| K5b | Null (prospektif-null + öngörü-null) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + kompozisyon + ölçüm) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va185s-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-101/8/532/584; K8'li-eş-seri-YOK; Luo/Zhuang-müdahale-seri-değil); kayıt TASLAK → 1716-bağlamı.
- L2: kohort-dörtlüsü (n6421/n4799/n131/n41; BEE-düşüşü + REEm-REEp + soğuk-+%14.7); kayıt: va185s-kohort-organ.md → 1717.
- L3: K5-null (Anthanont-p0.16 + Fothergill-öngörü-null + Rosenbaum/TRE-null); kayıt: va185s-k5-null.md → 1718.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va185s-k5c-tavan.md → 1718-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro BEE-düşüşü (erkek-−0.96MJ/gün + Wang-Ki + soğuk-BAT) AMA kompozisyon-karışık + kesitsel-ağırlıklı.
- En-güçlü-null prospektif-null-merdiveni (p0.16 + öngörü-null + REE-null) + ters-yön.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-tutarlı-YOK). → **VA-185 AÇIK-SÜRER (BEE-düşüşlü + null-merdiven; KAPANMADI)** (1719). Revival: tekrarlı-DLW + Ki-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-101 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 4-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | null-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-kısmen-gerçekleşti — kompozisyon-karışık |
| Kendi hatam | Ö2-iyimserdim | BEE-düşüşünü-tutarlı-sandım; Ki-ayrımı-korundu |

## 7. YENİ İDDİALAR (1716+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1716 | Seri-0 (hitCount-101/8/532/584; K8'li-seri-YOK) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1717 | Kohort-dörtlüsü (n6421/n4799/n131/n41; DLW + organ + soğuk) | D1/D3 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1718 | K5-null (Anthanont-p0.16 + Fothergill + Rosenbaum/TRE) | D3/D1 | korele (null) | kanıtlı |
| 1719 | T433 ara-hüküm: VA-185 AÇIK-SÜRER (BEE + null-merdiven) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-185'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + va185-PFAA yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `02_LITERATUR/iddia-defteri.md` (canonical, 1716+, ≤400 krk, ÖNCE) · `01_SORULAR/tur-433-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va185s-*.md` (4 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · va185-* (T427-PFAA).
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** kompozisyon-tavanı; kesit-tavanı; soğuk-ölçek-tavanı; Ki-model-tavanı.
