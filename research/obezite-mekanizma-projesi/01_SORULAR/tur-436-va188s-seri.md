# TUR 436: VA-188 (GERÇEK) — FRUKTOZ-ZAMAN-SERİSİ TURU (SERİ-0 + İZOKALORİK-SSB + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-OTUZİKİNCİ)

`#VA-188` `#fruktoz` `#time-series` `#SSB` `#izokalorik`

**Tarih:** 2026-11-06
**Hedef:** GERÇEK VA-188 (fruktoz-spesifik: izokalorik-null + SSB-sıvı-yönü + HFCS-makası; registry-verified veri-aciklari.md VA-188; H03 kapıları; time-series kolu otuz-ikinci turu): kesintisiz-seri-avı + izokalorik-SSB-paneli + K5-null + 3-tavan. Birinci GERÇEK VA-188 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + izokalorik-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + kohort-tutarlı-pozitif → GÜÇLENİR; matris-sönümü-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + va188-pestisit yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1728+ (disk-doğrulamalı: 1727 tekil, max 1727; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-188s-yeni-dosya-yokluğu (va188s-*) yazım-ÖNCESİ diskten doğrulandı (T340–T435 dersi: tur-dosyası-numarası da diskten; LEDGER-ÖNCE kuralı uygulandı).
**K0-güvenliği:** 36.0 KB sınırda; T436-satırı K0-T437-birleştirme-kuralıyla (T392-T435 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Fruktoz-seri-kriteri-1
- **Operasyonel tanım:** Fruktoz/SSB + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; kohort-tekil + RCT-tekil-ayrı).
- **Ölçüm:** hitCount-675-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### İzokalorik-kuralı-1
- **Operasyonel tanım:** İzokalorik-substitüsyon-null (MD-+0.04-ns) + SSB-sıvı-yönü (+0.22/yıl) + DRINK-matris (−1.02kg); eş-enerjide-kaybolur.
- **Ölçüm:** Tab-MD + kohort-gradyanı + RKÇ-farkı.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-fruktoz-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-675-taraması
### Ö2 — İzokalorik-SSB-paneli çıkar (Sievenpiper + DRINK + Malik) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: Chiavaroli-tam-null + HFCS-makas + Stanhope-benzerlik · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — SSB-yönü-çıkar (matrisle-birlikte-çıktı).
### Taban-oran tahmini: time-series-sınıfı (otuz-ikinci); Ö4-kalibrasyonu %60 (T435'te açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + kohort-tutarlı → GÜÇLENİR; matris-sönümü-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (SSB-yön + DRINK) + K5b null (Chiavaroli-tam + HFCS-makas + Stanhope) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-188-gerçek; çapraz-chunk iddia-no takibi (1728+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va188s-*; ayrı yollar, paylaşılan dosya yok; va188-ile-çakışma-YOK).
- **Trigger-vs-background:** Z1 (SSB-trendi) + Z2/Z4 (izo/hiper + matriks) + Z5 (ikame-doğal-deney + PAF) ayrı ayaklarda; eş-enerji-null hiperkalorik-ile-birlikte-okunmayacak.
- **Yanlış varsayımlar:** (a) SSB-pozitif=fruktoz-pozitif (matris-tavanı); (b) akut-CBF=kronik (süre-tavanı); (c) kesit=dizi (zaman-tavanı); (d) FRUKTOZ/K5-karışması (konu-tavanı — brifingde kapatıldı). Ucuz alternatif: Sievenpiper-Fig2 + DRINK-Fig1 + Chiavaroli-Fig2 önce okunur.
- **Revizyon:** K5c'ye fruktokinaz-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Fruktoz/SSB × trend/cohort × obesity (hitCount-675) | seri-avı (0) |
| L2 | Sievenpiper + DRINK + Malik-kohortu | izokalorik-SSB (Fig) |
| L3 | Chiavaroli-tam + White-makas + Stanhope | K5-null |
| K5a | En-güçlü-pro (SSB-yön + matriks-karışık) | aleyhte-çekirdek |
| K5b | Null (tavanlı) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + izokalorik + H01) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va188s-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-675; üç-kavramlı-seri-YOK; kohort/RKÇ-tekil-seri-değil); kayıt TASLAK → 1728-bağlamı.
- L2: izokalorik-SSB (n10250/n174252/n477; MD-+0.04-ns + SSB-+0.22/yıl + DRINK-−1.02); kayıt: va188s-izokalorik-ssb.md → 1729.
- L3: K5-null (Chiavaroli-tam-null + White-makas + Stanhope-benzerlik); kayıt: va188s-k5-null.md → 1730.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va188s-k5c-tavan.md → 1730-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro sıvı-yön-kutbu (SSB-gradyan + DRINK-matris) AMA eş-enerjide-kaybolur + H01-tavanlı.
- En-güçlü-null izokalorik-tam-null (169-deneme + matriks-tersinme) + HFCS-makas.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-tutarlı-YOK). → **VA-188 AÇIK-SÜRER (izo-null + sıvı-yön; KAPANMADI)** (1731). Revival: eklemli-seri + matris-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-675 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 3-kaynak-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | tam-null-matris |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-kısmen-gerçekleşti — matrisle-birlikte-çıktı |
| Kendi hatam | Ö2-iyimserdim | SSB-yönünü-izokalorik-sandım; matris-ayrımı-korundu |

## 7. YENİ İDDİALAR (1728+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1728 | Seri-0 (hitCount-675; üç-kavramlı-seri-YOK) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1729 | İzokalorik-SSB (n10250/n174252/n477; MD-ns + SSB-yön + DRINK) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1730 | K5-null (Chiavaroli-tam-null + White-makas + Stanhope) | D1/E1 | korele (null) | kanıtlı |
| 1731 | T436 ara-hüküm: VA-188 AÇIK-SÜRER (izo-null + sıvı-yön) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-188'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + va188-pestisit yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** 02_LITERATUR/iddia-defteri.md (canonical, 1728+, ÖNCE-YAZILDI) · `01_SORULAR/tur-436-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va188s-*.md` (4 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · va188-pestisit (yeniden-okuma-yok).
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** matris-tavanı; eş-enerji-tavanı; kesit-tavanı; fruktokinaz-tavanı.
