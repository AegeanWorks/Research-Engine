# TUR 434: VA-186 (GERÇEK) — LA-AKISI-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-4 + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-OTUZUNCU)

`#VA-186` `#LA-akısı` `#time-series` `#OXLAM` `#kohort`

**Tarih:** 2026-11-06
**Hedef:** GERÇEK VA-186 (LA akısı/oksilipin: serum-LA, OXLAM, adipoz-LA, tohum-yağı-RKÇ; registry-verified veri-aciklari.md:81; H02 kapıları; time-series kolu otuzuncu turu): kesintisiz-seri-avı + kohort-4-paneli + K5-null + 3-tavan. Birinci GERÇEK VA-186 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + akı-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + akı-tutarlı-pozitif → GÜÇLENİR; ters-yön-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + va186-triklosan yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1720+ (disk-doğrulamalı: 1719 tekil, max 1719).
**Sıra-güvenliği:** max-id + VA-186s-yeni-dosya-yokluğu (va186s-*) yazım-ÖNCESİ diskten doğrulandı (T340–T433 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T434-satırı K0-T435-birleştirme-kuralıyla (T392-T433 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### LA-seri-kriteri-1
- **Operasyonel tanım:** Serum-LA/OXLAM/adipoz-LA + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; Lai/UKB-tekil + diyet-kohort-ayrı).
- **Ölçüm:** hitCount-104/158/164-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Akı-kuralı-1
- **Operasyonel tanım:** Stok≠akış (Lai-ters + adipoz-+1.36% + RKÇ-null); OXLAM-köprüsü-açık (insan-prospektif-YOK).
- **Ölçüm:** Tab-OR + kuartil-merdiven + engraftman-ayrımı.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-LA-akısı-eş-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-104-taraması
### Ö2 — Kohort-4-paneli çıkar (Lai + Wolfs/Umeda + Vaittinen) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: UKB-ters + RKÇ-null + hipotalamik-null · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-karışık-çıkar (ters-ağırlıklı-çıktı).
### Taban-oran tahmini: time-series-sınıfı (otuzuncu); Ö4-kalibrasyonu %60 (T433'te açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + akı-tutarlı → GÜÇLENİR; ters-yön-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Wolfs-süt + OXLAM-köprü) + K5b null (Lai-ters + Yang-RKÇ-null + Fosch-hipotalamik) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-186-gerçek; çapraz-chunk iddia-no takibi (1720+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va186s-*; ayrı yollar, paylaşılan dosya yok; va186-ile-çakışma-YOK).
- **Trigger-vs-background:** Z1 (serum-trendi) + Z2/Z4 (akı + doz) + Z5 (kompozisyon-doğal-deney + PAF) ayrı ayaklarda; kesitsel-ters prospektif-sanılmayacak.
- **Yanlış varsayımlar:** (a) stok=akı (stok-tavanı); (b) kesit=dizi (zaman-tavanı); (c) OXLAM-köprü=kanıt (köprü-tavanı); (d) RKÇ-kısa=uzun-dönem (süre-tavanı). Ucuz alternatif: Lai-Tab2 + Wolfs-Fig1 + Yang-Tab2 önce okunur.
- **Revizyon:** K5c'ye hipotalamik-null eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | LA/OXLAM × trend/cohort × obesity (hitCount-104/158/164) | seri-avı (0) |
| L2 | Lai-UKB + Wolfs-süt + Umeda-kord + Vaittinen-RKÇ | kohort-4 (Fig) |
| L3 | Lai-ters + Yang-null + Fosch-null | K5-null |
| K5a | En-güçlü-pro (süt-OXLAM + akı-karışık) | aleyhte-çekirdek |
| K5b | Null/ters (UKB-ters + RKÇ-null + santral-null) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + stok + ölçüm) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va186s-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-104/158/164; üç-kavramlı-seri-YOK; kesit/RKÇ-seri-değil); kayıt TASLAK → 1720-bağlamı.
- L2: kohort-4 (n331292; Lai-ters-ağırlıklı + Wolfs-süt + Umeda-kord + Vaittinen-RKÇ); kayıt: va186s-aki-kohort.md → 1721.
- L3: K5-null (Lai-−0.05-ters + Yang-null + Fosch-santral-null); kayıt: va186s-k5-null.md → 1722.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va186s-k5c-tavan.md → 1722-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro OXLAM-süt-kutbu (Wolfs + Umeda) + stok-artışı (+1.36%) AMA akı-null/ters.
- En-güçlü-null ters-merdiven (UKB-−11.77 + RKÇ-null + hipotalamik-null).
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + akı-tutarlı-YOK). → **VA-186 AÇIK-SÜRER (stok-artışlı + akı-ters; KAPANMADI)** (1723). Revival: akı-ölçümlü-kohort + OXLAM-prospektif.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-104 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 4-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | ters-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — ters-ağırlıklı-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-karışıklığı-bekledim; ters-yön-korundu |

## 7. YENİ İDDİALAR (1720+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1720 | Seri-0 (hitCount-104/158/164; üç-kavramlı-seri-YOK) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1721 | Kohort-4 (n331292; Lai-ters-ağırlıklı + Wolfs-süt + RKÇ) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1722 | K5-null (Lai-ters + Yang-null + Fosch-santral-null) | D3/E1 | korele (null/ters) | kanıtlı |
| 1723 | T434 ara-hüküm: VA-186 AÇIK-SÜRER (stok + akı-ters) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-186'ya betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + va186-triklosan yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `02_LITERATUR/iddia-defteri.md` (canonical, 1720+, ≤400 krk, ÖNCE) · `01_SORULAR/tur-434-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va186s-*.md` (4 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · va186-triklosan (yeniden-okuma-yok).
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** stok/akış-ayrımı-tavanı; kesit-tavanı; OXLAM-köprü-tavanı; RKÇ-süre-tavanı.
