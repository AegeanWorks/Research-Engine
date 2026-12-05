# TUR 428: VA-186 — TRİKLOSAN-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-ÜÇLÜ + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-YİRMİDÖRDÜNCÜ)

`#VA-186` `#triklosan` `#time-series` `#paraben` `#kohort`

**Tarih:** 2026-11-06
**Hedef:** VA-186 (triklosan/paraben zaman serisi; time-series kolu yirmi-dördüncü turu): kesintisiz-seri-avı + kohort-üçlüsü + K5-null + 3-tavan. Birinci VA-186 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + kohort-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + kohort-tutarlı-pozitif → GÜÇLENİR; ters-yön-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1696+ (disk-doğrulamalı: 1695 tekil, max 1695).
**Sıra-güvenliği:** max-id + VA-186-yeni-dosya-yokluğu (va186-*) yazım-ÖNCESİ diskten doğrulandı (T340–T427 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T428-satırı K0-T429-birleştirme-kuralıyla (T392-T427 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Triklosan-seri-kriteri-1
- **Operasyonel tanım:** Triklosan/paraben + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; NHANES-havuzu + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-30-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Kohort-kuralı-1
- **Operasyonel tanım:** Kalloo-prospektif + Li-kesitsel-ters + Yu/Deierlein-kohortu (doz-yanıt Fig; prenatal/eşzamanlı-kız-pencereleri).
- **Ölçüm:** Tab-doz + kuartil-OR + tek-spot-tavanı.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-triklosan-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-30-taraması
### Ö2 — Kohort-üçlüsü çıkar (Kalloo + Yu + Deierlein) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: heterojenite + ters-yön + tek-spot · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-pozitif-çıkar (karışık-çıktı).
### Taban-oran tahmini: time-series-sınıfı (yirmi-dördüncü); Ö4-kalibrasyonu %60 (T427'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + kohort-tutarlı → GÜÇLENİR; ters-yön-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Kalloo-null + Li-kesit) + K5b null (ters-yön + Quiros-paraben) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-186; çapraz-chunk iddia-no takibi (1696+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va186-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (biyomonitoring-serisi) + Z2/Z4 (kohort + doz) + Z5 (seçim-doğal-deney + PAF) ayrı ayaklarda; kesitsel-inversiyon prospektif-sanılmayacak.
- **Yanlış varsayımlar:** (a) kesit=dizi (zaman-tavanı); (b) tek-spot=kronik-maruziyet (pencere-tavanı); (c) ters-yön=koruma (nedensellik-tavanı); (d) paraben=triklosan-aynı (analit-tavanı). Ucuz alternatif: Kalloo-Tab2 + Li-Tab2 + Quiros-Tab2 önce okunur.
- **Revizyon:** K5c'ye Hu-pozitif-karşıtı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Triklosan/paraben × trend/NHANES × obesity (hitCount-30) | seri-avı (0) |
| L2 | Kalloo-prospektif + Yu-kesitsel + Deierlein-kız | kohort-üçlü (Fig) |
| L3 | Kalloo-null + Li-ters + Quiros-paraben | K5-null |
| K5a | En-güçlü-pro (kohort-paneli) | aleyhte-çekirdek |
| K5b | Null/ters (prospektif-null + kesitsel-ters) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + tek-spot + ters) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va186-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-30; üç-kavramlı-seri-YOK; Li/Quiros/Lankester-kesit-seri-değil); kayıt TASLAK → 1696-bağlamı.
- L2: kohort-üçlüsü (n220/n1894/n1017; doz-yanıt Fig; paraben-heterojenitesi); kayıt: va186-kohort-uclu.md → 1697.
- L3: K5-null (Kalloo-β-−0.03-ns + Li-ters + Quiros-paraben-ters); kayıt: va186-k5-null.md → 1698.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va186-k5c-tavan.md → 1698-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro kohort-karışık-kutup (Yu-pozitif vs Kalloo-null vs Deierlein-kız) + ters-yön-karışması.
- En-güçlü-null prospektif-null + kesitsel-ters-merdiven (inversiyon-dörtlüsü).
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-tutarlı-YOK). → **VA-186 AÇIK-SÜRER (karışık + ters-yön; KAPANMADI)** (1699). Revival: tekrarlı-idrar + doz-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-30 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 3-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | ters-yön-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — karışık-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-pozitifi-bekledim; heterojenite-korundu |

## 7. YENİ İDDİALAR (1696+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1696 | Seri-0 (hitCount-30; üç-kavramlı-seri-YOK; kesit-seri-değil) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1697 | Kohort-üçlüsü (n220/n1894/n1017; doz-yanıt Fig; paraben-karışık) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1698 | K5-null (Kalloo-ns + Li-ters + Quiros-paraben-ters) | D3/E1 | korele (null/ters) | kanıtlı |
| 1699 | T428 ara-hüküm: VA-186 AÇIK-SÜRER (karışık + ters-yön) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-186'ya betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-428-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va186-*.md` (4 yeni) · `02_LITERATUR/iddia-defteri.md` (1696+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** analit-heterojenite-tavanı; kesit-tavanı; ters-yön-açığı; tek-spot-tavanı.
