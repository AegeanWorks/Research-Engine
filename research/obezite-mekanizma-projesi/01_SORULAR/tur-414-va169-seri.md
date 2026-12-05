# TUR 414: VA-169 — VARDİYA-SİRKADİYEN-ZAMAN-SERİSİ TURU (SERİ-0 + UYKU-KRONOTİP + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-ONUNCU)

`#VA-169` `#vardiya` `#time-series` `#uyku` `#kronotip`

**Tarih:** 2026-11-06
**Hedef:** VA-169 (vardiya/sirkadiyen zaman serisi; time-series kolu onuncu turu): kesintisiz-seri-avı + uyku-kronotip-ışık-paneli + K5-null + 3-tavan. Birinci VA-169 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + seçim-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + doz-yanıt → GÜÇLENİR; sağlıklı-çalışan-sönümü-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. T253/T308-omurgası yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1640+ (disk-doğrulamalı: 1639 tekil, max 1639).
**Sıra-güvenliği:** max-id + VA-169-yeni-dosya-yokluğu (va169-*) yazım-ÖNCESİ diskten doğrulandı (T340–T413 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T414-satırı K0-T415-birleştirme-kuralıyla (T392-T413 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Vardiya-seri-kriteri-1
- **Operasyonel tanım:** Vardiya/sirkadiyen + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; maruziyet-tekil + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-1025-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Seçim-kuralı-1
- **Operasyonel tanım:** Sağlıklı-çalışan-giriş/çıkış-seçimi (Kivimäki-çıkış + Nabe-Nielsen-giriş + Daghlas-MR) + güncel/süre-ters-yönü.
- **Ölçüm:** Tab-3-sönümü + eşik-kırılganlığı + MR-seçim-notu.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-vardiya-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-1025-taraması
### Ö2 — Uyku-kronotip-ışık-paneli çıkar (3-kohort/meta) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: vardiya-null + sağlıklı-çalışan-sönümü · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — uyku-pro-çıkar (Patel-kısmi-çıktı).
### Taban-oran tahmini: time-series-sınıfı (onuncu); Ö4-kalibrasyonu %60 (T413'te açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + doz-yanıt → GÜÇLENİR; seçim-sönümü-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Patel-uyku + Park-ışık + Zhang-kronotip) + K5b null (Kim-güncel-null + Buchvold-doz-YOK + Elshaer-santral-null) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-169; çapraz-chunk iddia-no takibi (1640+; T253/T308-ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va169-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (vardiya-trendi) + Z2/Z4 (uyku + kronotip + ışık) + Z5 (seçim-doğal-deney + MR) ayrı ayaklarda; öz-bildirim-uyku objektif-sanılmayacak.
- **Yanlış varsayımlar:** (a) kesit=dizi (zaman-tavanı); (b) uyku-korelasyonu=nedensellik (tasarım-tavanı); (c) meta-kesitsel=prospektif (havuz-tavanı); (d) vardiya=sirkadiyen-bozukluk (vekil-tavanı). Ucuz alternatif: Patel-Tab2 + Kim-Tab2/3 + Zhang-Fig önce okunur.
- **Revizyon:** K5c'ye ışık-ölçüm-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Vardiya/sirkadiyen × trend/prevalence × obesity (hitCount-1025) | seri-avı (0) |
| L2 | Patel-uyku + Zhang-kronotip + Park-ışık | uyku-paneli (Fig) |
| L3 | Kim-güncel-null + Buchvold-doz + Elshaer-santral | K5-null |
| K5a | En-güçlü-pro (uyku-kısalığı + ışık-RR + kronotip-WMD) | aleyhte-çekirdek |
| K5b | Null (güncel-null + doz-YOK + seçim) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + seçim + uyku-ölçüm) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va169-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-1025; üç-kavramlı-seri-YOK; Cho/Wong/DaSilva-maruziyet-tekil); kayıt TASLAK → 1640-bağlamı.
- L2: uyku-kronotip-ışık (Patel-n68.183 + Zhang-meta-164k + Park-RR-1.33; tasarım-karışık); kayıt: va169-uyku-kronotip.md → 1641.
- L3: K5-null (Kim-güncel-ns + Buchvold-doz-YOK + Elshaer-santral-null; süre-ters-yönlü); kayıt: va169-k5-null.md → 1642.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va169-k5c-tavan.md → 1642-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro uyku-kısa + ışık + kronotip-kutbu AMA tasarım-karışık (kesit/meta-kesitsel + öz-bildirim).
- En-güçlü-null vardiya-güncel-null + doz-YOK + sağlıklı-çalışan-seçimi + eşik-kırılganlığı.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + vardiya-pozitif-YOK). → **VA-169 AÇIK-SÜRER (uyku-karışık + vardiya-NULL; KAPANMADI)** (1643). Revival: vardiya-kohort-serisi + objektif-uyku.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-1025 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU-kısmi** | Patel-kısmi + meta-kesitsel |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | güncel-null + seçim |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-kısmen-gerçekleşti — uyku-kısmi-pro-çıktı |
| Kendi hatam | Ö2-iyimserdim | Uyku-panelini-vardiya-kanıtı-sandım; tasarım-ayrımı-korundu |

## 7. YENİ İDDİALAR (1640+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1640 | Seri-0 (hitCount-1025; üç-kavramlı-seri-YOK; Cho/Wong-tekil) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1641 | Uyku-kronotip-ışık (Patel-n68k + Zhang-164k + Park-RR-1.33) | D3z/D0 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1642 | K5-null (Kim-güncel-ns + Buchvold-doz-YOK + Elshaer-santral-null) | D3z/E1 | korele (null) | kanıtlı |
| 1643 | T414 ara-hüküm: VA-169 AÇIK-SÜRER (uyku-karışık + vardiya-null) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-169'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); T253/T308 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-414-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va169-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1640+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · T253/T308 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** öz-bildirim-uyku-tavanı; kesit/meta-karışması; sağlıklı-çalışan-seçimi; vardiya-vekil-tavanı.
