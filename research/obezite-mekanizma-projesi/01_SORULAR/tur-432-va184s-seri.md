# TUR 432: VA-184 (GERÇEK) — STRES/KORTİZOL-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-6 + K5-NULL + 4-TAVAN; TIME-SERIES-KOLU-YİRMİSEKİZİNCİ)

`#VA-184` `#stres` `#kortizol` `#time-series` `#kohort`

**Tarih:** 2026-11-06
**Hedef:** GERÇEK VA-184 (kronik stres/kortizol: saç-kortizol + iş-gerginliği + DXA; registry-verified veri-aciklari.md:79; time-series kolu yirmi-sekizinci turu): kesintisiz-seri-avı + kohort-6-paneli + K5-null + 4-tavan. Birinci GERÇEK VA-184 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + kortizol-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + tekrarlı-pozitif → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. T426-BPA-kayıtları (va184-*) yeniden okunmaz, atıf-dışıdır (DUZELTME-2026-11-06). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1712+ (disk-doğrulamalı: 1711 tekil, max 1711).
**Sıra-güvenliği:** max-id + VA-184s-yeni-dosya-yokluğu (va184s-*) yazım-ÖNCESİ diskten doğrulandı (T340–T431 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T432-satırı K0-T433-birleştirme-kuralıyla (T392-T431 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Stres-seri-kriteri-1
- **Operasyonel tanım:** Kronik-stres/kortizol + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; hair-cortisol + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-96/290-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Kortizol-kuralı-1
- **Operasyonel tanım:** Prospektif-tekrarlı-kohort + DXA-null-merdiveni (Kivimäki-OR-1.00 + Viva-β-0.00 + Jackson-ters-köprü); tek-pencere-tavanı-ayrı.
- **Ölçüm:** Tab-OR + β-merdiveni + HCC-penceresi.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-stres-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-96/290-taraması
### Ö2 — Kohort-6-paneli çıkar (Jackson + meta + Sidote + IPD + Vesterlund) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: iş-gerginliği-null + Viva-null + ters-köprü · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 4-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-pozitif-çıkar (karışık-çıktı).
### Taban-oran tahmini: time-series-sınıfı (yirmi-sekizinci); Ö4-kalibrasyonu %60 (T431'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + tekrarlı-pozitif → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Jackson + Stalder-meta + Sidote-DXA) + K5b null (Kivimäki-sönüm + Viva-null + Jackson-ters) + K5c 4-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-184-gerçek; çapraz-chunk iddia-no takibi (1712+; T426-BPA-ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va184s-*; ayrı yollar, paylaşılan dosya yok; va184-*-ile-çakışma-YOK).
- **Trigger-vs-background:** Z1 (stres-serisi) + Z2/Z4 (kortizol + doz) + Z5 (iş-seçim-doğal-deney + PAF) ayrı ayaklarda; tek-pencere-HCC kronik-sanılmayacak.
- **Yanlış varsayımlar:** (a) öz-bildirim=objektif (ölçüm-tavanı); (b) kesit=dizi (zaman-tavanı); (c) tek-HCC=kronik (pencere-tavanı); (d) Carslake=stres (konu-tavanı — elendi). Ucuz alternatif: Kivimäki-Fig1 + Jackson-Tab1 + Petimar-Tab2 önce okunur.
- **Revizyon:** K5c'ye Carslake-eleme-notu eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Stres/kortizol × trend/prevalence × obesity (hitCount-96/290) | seri-avı (0) |
| L2 | Jackson + meta + Sidote + IPD + Vesterlund + Brunner/NHIS | kohort-6 (Fig) |
| L3 | Kivimäki-null + Viva-null + Jackson-ters | K5-null |
| K5a | En-güçlü-pro (saç-küçük-pozitif + IPD-küçük) | aleyhte-çekirdek |
| K5b | Null (havuz-null + HCC-null + ters-köprü) | ayrım/tavan |
| K5c | 4-tavan (ekolojik + tek-örnek + öz-bildirim + ters) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va184s-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-96/290; üç-kavramlı-seri-YOK; NoHoW-prospektif-seri-değil); kayıt TASLAK → 1712-bağlamı.
- L2: kohort-6 (n205258; Jackson + meta + Sidote-DXA + IPD + Vesterlund-tekrarlı + Brunner/NHIS); kayıt: va184s-kohort-panel.md → 1713.
- L3: K5-null (Kivimäki-OR-1.00 + Viva-β-0.00 + Jackson-ters; Carslake-elendi); kayıt: va184s-k5-null.md → 1714.
- K5c: 4-tavan → aleyhte-sütunlarda (kayıt: va184s-k5c-tavan.md → 1714-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro saç-küçük-kutup (r≈0.10/%1 + IPD-küçük-adım) + Sidote-DXA (beyaz-ergen-özgü).
- En-güçlü-null iş-gerginliği-sıfırı (OR-1.00/1.04 + Viva-HCC-null + ters-köprü).
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + tekrarlı-pozitif-YOK). → **VA-184 AÇIK-SÜRER (küçük-pozitif + null-merdiven; KAPANMADI)** (1715). Revival: tekrarlı-HCC + DXA-kohortu.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-96/290 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 6-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | null-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 4-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşmedi — küçük-pozitif-çıktı |
| Kendi hatam | Ö2-kötümserdim | Kohort-null-bekledim; küçük-etki-korundu |

## 7. YENİ İDDİALAR (1712+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1712 | Seri-0 (hitCount-96/290; üç-kavramlı-seri-YOK; NoHoW-seri-değil) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1713 | Kohort-6 (n205258; Jackson + meta + Sidote-DXA + IPD) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1714 | K5-null (Kivimäki-1.00 + Viva-0.00 + Jackson-ters) | D3/E1 | korele (null) | kanıtlı |
| 1715 | T432 ara-hüküm: VA-184 AÇIK-SÜRER (küçük + null-merdiven) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-184'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); T426-BPA yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `02_LITERATUR/iddia-defteri.md` (canonical, 1712+, ≤400 krk, ÖNCE) · `01_SORULAR/tur-432-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va184s-*.md` (4 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · va184-* (T426-BPA).
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** tek-pencere-HCC-tavanı; öz-bildirim-tavanı; kesit-tavanı; beyaz-ergen-özgüllüğü.
