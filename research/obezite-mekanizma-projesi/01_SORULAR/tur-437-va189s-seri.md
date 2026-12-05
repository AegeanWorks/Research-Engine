# TUR 437: VA-189 (GERÇEK) — PROTEİN-ZAMAN-SERİSİ TURU (SERİ-0 + FGF21-KOHORT + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-OTUZYEDİNCİ)

`#VA-189` `#protein` `#time-series` `#FGF21` `#izokalorik`

**Tarih:** 2026-11-06
**Hedef:** GERÇEK VA-189 (protein oranı: PLH/FGF21/izokalorik-RKÇ; registry-verified veri-aciklari.md VA-189; H04 kapıları; time-series kolu otuz-yedinci turu): kesintisiz-seri-avı + kohort-üçlüsü + K5-null + 3-tavan. Birinci GERÇEK VA-189 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + protein-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + kohort-tutarlı-pozitif → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + va189-PFAA yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1732+ (disk-doğrulamalı: 1731 tekil, max 1731; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-189s-yeni-dosya-yokluğu (va189s-*) yazım-ÖNCESİ diskten doğrulandı (T340–T436 dersi: tur-dosyası-numarası da diskten; LEDGER-ÖNCE kuralı uygulandı).
**K0-güvenliği:** 36.0 KB sınırda; T437-satırı K0-T438-birleştirme-kuralıyla (T392-T436 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Protein-seri-kriteri-1
- **Operasyonel tanım:** Protein-oranı/FGF21 + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; NHANES-tekil + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-1358-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Protein-kuralı-1
- **Operasyonel tanım:** İzokalorik-protein-RKÇ-null + PLH-asimetrisi + FGF21-mekanizması (Lyster/Nicolaisen + Sacks + Gosby).
- **Ölçüm:** Tab-Δ + Fig-null + mekanizma-odaklılık.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-protein-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-1358-taraması
### Ö2 — Kohort-üçlüsü çıkar (Lyster + Nicolaisen + Yancy/Austin) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: izokalorik-tam-null + PLH-asimetrisi + ters-nedensellik · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-karışık-çıkar (null-ağırlıklı-çıktı).
### Taban-oran tahmini: time-series-sınıfı (otuz-yedinci); Ö4-kalibrasyonu %60 (T436'da açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + kohort-tutarlı → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Lyster-FGF21 + Yancy/Austin-seri) + K5b null (Sacks + Gosby + Vergnaud) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-189-gerçek; çapraz-chunk iddia-no takibi (1732+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va189s-*; ayrı yollar, paylaşılan dosya yok; va189-ile-çakışma-YOK).
- **Trigger-vs-background:** Z1 (protein-trendi) + Z2/Z4 (izokalorik + FGF21) + Z5 (UPF-seyreltme-doğal-karışma + H01) ayrı ayaklarda; kohort-pozitif izokalorik-null-ile-birlikte-okunacak.
- **Yanlış varsayımlar:** (a) mekanizma=sonlanım (FGF21-tavanı); (b) kesit=dizi (zaman-tavanı); (c) PLH-nokta=tutarlı-kanıt (nokta-tavanı); (d) UPF-ayarsız=katkı-kanıtı (karışma-tavanı). Ucuz alternatif: Lyster-Fig2 + Sacks-Fig1 + Gosby-Tab2 önce okunur.
- **Revizyon:** K5c'ye kayıt-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Protein/FGF21 × trend/cohort × obesity (hitCount-1358) | seri-avı (0) |
| L2 | Lyster + Nicolaisen + Yancy/Austin | FGF21-kohort (Fig) |
| L3 | Sacks + Gosby + Vergnaud | K5-null |
| K5a | En-güçlü-pro (FGF21 + Revheim-tekil) | aleyhte-çekirdek |
| K5b | Null (izokalorik-tam) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + izokalorik + H01) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va189s-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-1358; üç-kavramlı-seri-YOK; uzunlamasına-tekil-seri-değil); kayıt TASLAK → 1732-bağlamı.
- L2: kohort-üçlüsü (n17/n24/n9267; Lyster-FGF21 + Nicolaisen-eukalorik + Yancy/Austin-seri); kayıt: va189s-fgf21-kohort.md → 1733.
- L3: K5-null (Sacks-−0.6-ns + Gosby-asimetri + Vergnaud-ters); kayıt: va189s-k5-null.md → 1734.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va189s-k5c-tavan.md → 1734-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro FGF21-mekanizma-kutbu (Lyster/Nicolaisen) + Revheim-tekil AMA izokalorik-sonlanım-null.
- En-güçlü-null izokalorik-tam-null (Sacks + Gosby) + prospektif-ters + kayıt-borcu.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-tutarlı-YOK). → **VA-189 AÇIK-SÜRER (mekanizma-açık + null-merdiven; KAPANMADI)** (1735). Revival: eklemli-seri + H01-ayarlı-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-1358 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 3-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | tam-null-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — null-ağırlıklı-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-pozitifi-beklemişim; null-ayrımı-korundu |

## 7. YENİ İDDİALAR (1732+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1732 | Seri-0 (hitCount-1358; üç-kavramlı-seri-YOK) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1733 | Kohort-üçlüsü (n17/n24/n9267; FGF21-mekanizma + Revheim-tekil) | D1/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1734 | K5-null (Sacks-null + Gosby-asimetri + Vergnaud-ters) | D1/E1 | korele (null) | kanıtlı |
| 1735 | T437 ara-hüküm: VA-189 AÇIK-SÜRER (mekanizma + null-merdiven) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-189'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + va189-PFAA yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** 02_LITERATUR/iddia-defteri.md (canonical, 1732+, ÖNCE-YAZILDI) · `01_SORULAR/tur-437-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va189s-*.md` (4 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · va189-PFAA (yeniden-okuma-yok).
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** FGF21-mekanizma/sonlanım-ayrımı; kesit-tavanı; kayıt-tavanı; H01-karışması-tavanı.
