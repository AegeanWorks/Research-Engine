# TUR 421: VA-179 — DOĞUM-AĞIRLIĞI-ZAMAN-SERİSİ TURU (SERİ-0 + U-EĞRİSİ + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-ONYEDİNCİ)

`#VA-179` `#doğum-ağırlığı` `#time-series` `#makrozomi` `#maternal-yaş`

**Tarih:** 2026-11-06
**Hedef:** VA-179 (doğum-ağırlığı/maternal-yaş zaman serisi; time-series kolu on-yedinci turu): kesintisiz-seri-avı + U-eğrisi-kohortu + K5-null + 3-tavan. Birinci VA-179 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + büyüme-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + kohort-pozitif → GÜÇLENİR; U-null-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1668+ (disk-doğrulamalı: 1667 tekil, max 1667).
**Sıra-güvenliği:** max-id + VA-179-yeni-dosya-yokluğu (va179-*) yazım-ÖNCESİ diskten doğrulandı (T340–T420 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T421-satırı K0-T422-birleştirme-kuralıyla (T392-T420 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Doğum-seri-kriteri-1
- **Operasyonel tanım:** Doğum-ağırlığı/makrozomi/maternal-yaş + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; kohort-tekil + trend-tekil-ayrı).
- **Ölçüm:** hitCount-101-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Büyüme-kuralı-1
- **Operasyonel tanım:** U-eğrisi (LBW-null + makrozomi-pozitif) + maternal-yaş-null + 7y-lineer-büyüme-kanalı (Parsons).
- **Ölçüm:** Tab3b-OR + Fig2-sönüm + maternal-ayar-sönümü.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-doğum-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-101-taraması
### Ö2 — U-eğrisi-kohortu çıkar (Liu + Parsons-7y) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: maternal-yaş-null + LBW-null + gestasyonel-karışma · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — makrozomi-simetrik-çıkar (U-asimetrik-çıktı).
### Taban-oran tahmini: time-series-sınıfı (on-yedinci); Ö4-kalibrasyonu %60 (T420'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + kohort-pozitif → GÜÇLENİR; U-null-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Liu-makrozomi + Schellong-sağ-kol) + K5b null (U-asimetrisi + maternal-yaş-null + ROLO-null) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-179; çapraz-chunk iddia-no takibi (1668+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va179-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (doğum-trendi) + Z2/Z4 (büyüme + maternal-yaş + GWG) + Z5 (aile-doğal-kontrol + IADPSG) ayrı ayaklarda; makrozomi-pozitif LBW-ile-birlikte-okunacak.
- **Yanlış varsayımlar:** (a) makrozomi=LBW-simetrisi (U-tavanı); (b) kesit=dizi (zaman-tavanı); (c) maternal-yaş=nedensel (konfounder-tavanı); (d) gestasyonel-yaş-nötr (tanım-tavanı). Ucuz alternatif: Liu-Tab2/3 + Parsons-Fig2 + Carslake-Tab2 önce okunur.
- **Revizyon:** K5c'ye IADPSG-kırılımı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Doğum-ağırlığı × trend × offspring-obezite (hitCount-101) | seri-avı (0) |
| L2 | Liu-U-eğrisi + Parsons-7y + Carslake-yaş | kohort (Fig) |
| L3 | LBW-null + maternal-yaş-null + ROLO-null | K5-null |
| K5a | En-güçlü-pro (makrozomi-U + Schellong) | aleyhte-çekirdek |
| K5b | Null (U-asimetrisi + yaş-null) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + gestasyonel + kayıt) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va179-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-101; üç-kavramlı-seri-YOK; VanderWal/Kim/kesit-seri-değil); kayıt TASLAK → 1668-bağlamı.
- L2: U-eğrisi (n23.362; makrozomi-OR-2.35 + LBW-null + 7y-kanal; maternal-yaş-DOB-ayrışmalı); kayıt: va179-u-egrisi.md → 1669.
- L3: K5-null (ROLO-BMI-null + Parsons-maternal-sönüm + Carslake-0.00); kayıt: va179-k5-null.md → 1670.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va179-k5c-tavan.md → 1670-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro U-asimetrik-kutup (makrozomi-pozitif + LBW-null + 7y-kanal) AMA kesitsel + maternal-konfounderli.
- En-güçlü-null yaş-trajektori-null (ROLO + 1958 + 1.58M-DOB-ayrışması).
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-pozitif-tutarlı-YOK). → **VA-179 AÇIK-SÜRER (U-asimetrik + yaş-null; KAPANMADI)** (1671). Revival: serolojik-değil-antropometrik-tekrarlı-kohort + maternal-ayarlı-seri.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-101 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | n23.362-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | null-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — U-asimetrik-çıktı |
| Kendi hatam | Ö2-iyimserdim | Simetrik-U-bekledim; LBW-ayrımı-korundu |

## 7. YENİ İDDİALAR (1668+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1668 | Seri-0 (hitCount-101; üç-kavramlı-seri-YOK; VanderWal-tekil) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1669 | U-eğrisi (n23.362; makrozomi-OR-2.35 + LBW-null) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1670 | K5-null (ROLO-null + maternal-sönüm + Carslake-0.00) | D3/E1 | korele (null) | kanıtlı |
| 1671 | T421 ara-hüküm: VA-179 AÇIK-SÜRER (U + yaş-null) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-179'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-421-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va179-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1668+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** U-asimetri-tavanı; maternal-konfounder-tavanı; gestasyonel-tanım-karışması; kesit-tavanı.
