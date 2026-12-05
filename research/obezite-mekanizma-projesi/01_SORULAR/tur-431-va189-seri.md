# TUR 431: VA-189 — PFAA-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-3 + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-YİRMİYEDİNCİ)

`#VA-189` `#PFAA` `#time-series` `#PFAS` `#kohort`

**Tarih:** 2026-11-06
**Hedef:** VA-189 (PFAA/PFAS: legacy + yeni-nesil; time-series kolu yirmi-yedinci turu): kesintisiz-seri-avı + kohort-üçlüsü + K5-null + 3-tavan. Birinci VA-189 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + kohort-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + kohort-tutarlı-pozitif → GÜÇLENİR; ikame-makası-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1708+ (disk-doğrulamalı: 1703 tekil, max 1703).
**Sıra-güvenliği:** max-id + VA-189-yeni-dosya-yokluğu (va189-*) yazım-ÖNCESİ diskten doğrulandı (T340–T430 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T431-satırı K0-T432-birleştirme-kuralıyla (T392-T430 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### PFAA-seri-kriteri-1
- **Operasyonel tanım:** PFAA/PFAS + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; NHANES + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-69/101-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Kohort-kuralı-1
- **Operasyonel tanım:** Liu-geri-alım + Cardenas-plasebo + Zhang-prenatal-üçlüsü (doz-yanıt Fig; yeni-nesil-boş).
- **Ölçüm:** Tab-doz + HR-merdiveni + ikame-makası.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-PFAA-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-69/101-taraması
### Ö2 — Kohort-üçlüsü çıkar (Liu + Cardenas + Zhang) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: ikame-makası + GenX-boşluğu + prospektif-null · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-pozitif-çıkar (karışık-çıktı).
### Taban-oran tahmini: time-series-sınıfı (yirmi-yedinci); Ö4-kalibrasyonu %60 (T430'da açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + kohort-tutarlı → GÜÇLENİR; makas-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Liu-geri-alım + Cardenas + Zhang) + K5b null (Stratakis-null + ikame-makas + GenX-boş) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-189; çapraz-chunk iddia-no takibi (1708+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va189-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (serum-trendi) + Z2/Z4 (kohort + ikame + doz) + Z5 (yerine-koyma-doğal-deney + PAF) ayrı ayaklarda; serum-düşüşü maruziyet-düşüşü-ile-birlikte-okunacak.
- **Yanlış varsayımlar:** (a) serum-düşüşü=etki-düşüşü (makas-tavanı); (b) kesit=dizi (zaman-tavanı); (c) GenX-bilinmiyor=güvenli (bilgi-tavanı); (d) karışım-tekil (karışım-tavanı). Ucuz alternatif: Liu-Tab3 + Stratakis-Fig3 + Botelho-Tab1 önce okunur.
- **Revizyon:** K5c'ye GenX-boşluk-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | PFAA × trend/NHANES × obesity (hitCount-69/101) | seri-avı (0) |
| L2 | Liu + Cardenas + Zhang + Botelho-köprü | kohort-üçlü (Fig) |
| L3 | Stratakis-null + ikame-makas + GenX-boş | K5-null |
| K5a | En-güçlü-pro (geri-alım + karışım) | aleyhte-çekirdek |
| K5b | Null (sıkı-sıfır + makas) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + ikame + karışım) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va189-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-69/101; üç-kavramlı-seri-YOK; yarılanma-seri-değil; GenX-tam-boş); kayıt TASLAK → 1708-bağlamı.
- L2: kohort-üçlüsü (n308/n2044/n1036; doz-yanıt Fig; Botelho-köprü); kayıt: va189-kohort-panel.md → 1709.
- L3: K5-null (Stratakis-+0.00-sıkı + makas + GenX-0/68); kayıt: va189-k5-null.md → 1710.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va189-k5c-tavan.md → 1710-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro geri-alım-kutbu (Liu + karışım-tutarsız) + serum-trendi; yeni-nesil-boş.
- En-güçlü-null sıkı-sıfır (Stratakis) + makas (düşüş × artış) + GenX-boşluğu.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-tutarlı-YOK). → **VA-189 AÇIK-SÜRER (makas + GenX-boş; KAPANMADI)** (1711). Revival: eklemli-seri + GenX-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-69/101 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 3-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | null-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — karışık-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-pozitifi-bekledim; makas-ayrımı-korundu |

## 7. YENİ İDDİALAR (1708+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1708 | Seri-0 (hitCount-69/101; üç-kavramlı-seri-YOK; yarılanma-seri-değil) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1709 | Kohort-üçlüsü (n308/n2044/n1036; doz-yanıt Fig; Botelho-köprü) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1710 | K5-null (Stratakis-+0.00 + makas + GenX-boş) | D3/E1 | korele (null) | kanıtlı |
| 1711 | T431 ara-hüküm: VA-189 AÇIK-SÜRER (makas + GenX-boş) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-189'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-431-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va189-*.md` (4 yeni) · `02_LITERATUR/iddia-defteri.md` (1708+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** ikame-makas-tavanı; GenX-bilgi-tavanı; yeni-nesil-borcu; karışım-tavanı.
