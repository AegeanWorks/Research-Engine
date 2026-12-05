# TUR 438: VA-190 (GERÇEK) — DEMİR-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-3 + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-OTUZSEKİZİNCİ)

`#VA-190` `#demir` `#ferritin` `#time-series` `#hepsidin`

**Tarih:** 2026-11-06
**Hedef:** GERÇEK VA-190 (demir durumu/ferritin: NDNS-CRP + hepsidin + flebotomi-RKÇ + Zhou-MR; registry-verified veri-aciklari.md VA-190; H35 kapıları; time-series kolu otuz-sekizinci turu): kesintisiz-seri-avı + kohort-üçlüsü + K5-null + 3-tavan. Birinci GERÇEK VA-190 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + demir-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + kohort-tutarlı-pozitif → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + va190-PFAA yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1736+ (disk-doğrulamalı: 1735 tekil, max 1735; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-190s-yeni-dosya-yokluğu (va190s-*) yazım-ÖNCESİ diskten doğrulandı (T340–T437 dersi: tur-dosyası-numarası da diskten; LEDGER-ÖNCE kuralı uygulandı).
**K0-güvenliği:** 36.0 KB sınırda; T438-satırı K0-T439-birleştirme-kuralıyla (T392-T437 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Demir-seri-kriteri-1
- **Operasyonel tanım:** Ferritin/hepsidin + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; Shields-kohort-tekil-ayrı).
- **Ölçüm:** hitCount-1310-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Demir-kuralı-1
- **Operasyonel tanım:** CRP-tam-sönümü + ileri-null/geri-pozitif-MR + hepsidin-null-üçgeni (NDNS + Stoffel + flebotomi).
- **Ölçüm:** Tab-β + OR-merdiven + RKÇ-adipozite-satırı.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-demir-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-1310-taraması
### Ö2 — Kohort-üçlüsü çıkar (NDNS + Stoffel + flebotomi) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: CRP-sönümü + ters-yön + H34-paketi · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-karışık-çıkar (null-ağırlıklı-çıktı).
### Taban-oran tahmini: time-series-sınıfı (otuz-sekizinci); Ö4-kalibrasyonu %60 (T437'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + kohort-tutarlı → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Yanoff-paralel + Shields-trend) + K5b null (Zhou-ikiyönlü + Davis-tam-sönüm + STRIDE) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-190-gerçek; çapraz-chunk iddia-no takibi (1736+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va190s-*; ayrı yollar, paylaşılan dosya yok; va190-ile-çakışma-YOK).
- **Trigger-vs-background:** Z1 (serum-trendi) + Z2/Z4 (kohort + doz) + Z5 (CRP-doğal-karışma + assay) ayrı ayaklarda; ham-ferritin-pozitif CRP-ile-birlikte-okunacak.
- **Yanlış varsayımlar:** (a) ham-korelasyon=nedensellik (CRP-tavanı); (b) kesit=dizi (zaman-tavanı); (c) tek-spot=kronik (pencere-tavanı); (d) flebotomi-kilo=ferritin-kilo (sonlanım-tavanı). Ucuz alternatif: Zhou-Fig2 + Davis-Tab3 + Demirdjian-Tab1 önce okunur.
- **Revizyon:** K5c'ye H34-paketi-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Demir/ferritin/hepsidin × trend/cohort × obesity (hitCount-1310) | seri-avı (0) |
| L2 | NDNS + Stoffel + flebotomi-RKÇ | kohort-üçlü (Fig) |
| L3 | Zhou-MR + Davis-sönüm + STRIDE | K5-null |
| K5a | En-güçlü-pro (paralel-trend + kohort) | aleyhte-çekirdek |
| K5b | Null (ikiyönlü-null + tam-sönüm) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + CRP + assay) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va190s-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-1310; üç-kavramlı-seri-YOK; Shields-CRP-sert-seri-kilosuz); kayıt TASLAK → 1736-bağlamı.
- L2: kohort-üçlüsü (n1098/n83/n64; CRP-ayarlı-null + hepsidin-null + RKÇ-adipozite-YOK); kayıt: va190s-hepsidin-kohort.md → 1737.
- L3: K5-null (Zhou-ikiyönlü-null + Davis-tam-sönüm + STRIDE-null); kayıt: va190s-k5-null.md → 1738.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va190s-k5c-tavan.md → 1738-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro paralel-trend-kutbu (Yanoff +%41 + NSCH + STRIDE) AMA CRP-eş-yürüyüşlü + knockdown-tersi.
- En-güçlü-null MR-merdiveni (ikiyön-null + geri-pozitif + CRP-tam-sönüm) + kohort-üçlü-null.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-tutarlı-YOK). → **VA-190 AÇIK-SÜRER (null-merdiven + ters-yön; KAPANMADI)** (1739). Revival: tekrarlı-biyomonitoring + assay-standart-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-1310 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 3-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | null-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — null-ağırlıklı-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-pozitifi-beklemişim; CRP-ayrımı-korundu |

## 7. YENİ İDDİALAR (1736+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1736 | Seri-0 (hitCount-1310; üç-kavramlı-seri-YOK; Shields-CRP-sert) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1737 | Kohort-üçlüsü (n1098/n83/n64; CRP-ayarlı-null + hepsidin-null) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1738 | K5-null (Zhou-ikiyönlü-null + Davis-tam-sönüm + STRIDE) | D2/E1 | korele (null) | kanıtlı |
| 1739 | T438 ara-hüküm: VA-190 AÇIK-SÜRER (null + ters-yön) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-190'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** 02_LITERATUR/iddia-defteri.md (canonical, 1736+, ÖNCE-YAZILDI) · `01_SORULAR/tur-438-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va190s-*.md` (4 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** CRP-tavanı; ters-yön-açığı; assay-tavanı; gestasyonel-özel-tavanı.
