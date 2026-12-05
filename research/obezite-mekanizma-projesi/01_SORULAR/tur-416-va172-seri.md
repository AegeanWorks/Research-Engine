# TUR 416: VA-172 — NNS-TATLANDIRICI-ZAMAN-SERİSİ TURU (SERİ-0 + RCT-KOHORT + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-ONİKİNCİ)

`#VA-172` `#NNS` `#time-series` `#tatlandırıcı` `#RCT`

**Tarih:** 2026-11-06
**Hedef:** VA-172 (NNS/tatlandırıcı zaman serisi; time-series kolu on-ikinci turu): kesintisiz-seri-avı + RCT-kohort-paneli + K5-null + 3-tavan. Birinci VA-172 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + ikame-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + doz-yanıt → GÜÇLENİR; ters-nedensellik-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1648+ (disk-doğrulamalı: 1647 tekil, max 1647).
**Sıra-güvenliği:** max-id + VA-172-yeni-dosya-yokluğu (va172-*) yazım-ÖNCESİ diskten doğrulandı (T340–T415 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T416-satırı K0-T417-birleştirme-kuralıyla (T392-T415 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### NNS-seri-kriteri-1
- **Operasyonel tanım:** NNS/tatlandırıcı + obezite/BMI/kilo-eş-serisi (≥2 zaman-noktası Fig/Tab; trend-tekil + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-29-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### İkame-kuralı-1
- **Operasyonel tanım:** LES-vs-şeker/su-ikame-üçgeni (Rogers: şeker-pozitif + su-null + LES-ara); ikame-yönü-sonlanıma-göre-değişir.
- **Ölçüm:** meta-Fig4 + kohort-kolu + RCT-kısalığı.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-NNS-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-29-taraması
### Ö2 — RCT-kohort-paneli çıkar (Rogers/Sylvetsky + Suez-mikrobiyota) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: RCT-null + tat-karışması + ters-nedensellik · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-pro-çıkar (RCT-null-çıktı).
### Taban-oran tahmini: time-series-sınıfı (on-ikinci); Ö4-kalibrasyonu %60 (T415'te açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + doz-yanıt → GÜÇLENİR; ters-nedensellik-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Rogers-şeker-kolu + Suez-glisemi) + K5b null (Daher + Stamataki + Higgins-kapalı) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-172; çapraz-chunk iddia-no takibi (1648+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va172-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (NNS-trendi) + Z2/Z4 (RCT + ikame + tat) + Z5 (ters-nedensellik-doğal-karışma + glisemi) ayrı ayaklarda; kohort-pozitif RCT-ile-birlikte-okunacak.
- **Yanlış varsayımlar:** (a) kohort-pozitif=nedensellik (ters-tavanı); (b) glisemi=kilo (sonlanım-tavanı); (c) LES-tek-sınıf (bileşim-tavanı); (d) kapalı-kayıt=kanıt (erişim-tavanı). Ucuz alternatif: Rogers-Fig4 + Daher-Tab4 + Stamataki-Tab2 önce okunur.
- **Revizyon:** K5c'ye Higgins-kapalı-borcu eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | NNS × trend/time-series × obesity (hitCount-29) | seri-avı (0) |
| L2 | Rogers-meta + Sylvetsky-DRINK + Suez-RCT + Kalin/Wulandari | RCT-kohort (Fig) |
| L3 | Daher + Stamataki-null + Higgins-kapalı | K5-null |
| K5a | En-güçlü-pro (şeker-kolu + glisemi-mikrobiyota) | aleyhte-çekirdek |
| K5b | Null (RCT-null-üçlü) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + ters + tat) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va172-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-29; üç-kavramlı-seri-YOK; Sylvetsky/Drewnowski-trend-kilosuz); kayıt TASLAK → 1648-bağlamı.
- L2: RCT-kohort (n2102-Fig; Rogers-LES-üçgeni + Sylvetsky-DRINK + Suez-glisemi-mikrobiyota + Kalin/Wulandari); kayıt: va172-rct-kohort.md → 1649.
- L3: K5-null (Daher-sukraloz-stevia-null + Stamataki-tam-null; Higgins-kapalı-borç); kayıt: va172-k5-null.md → 1650.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va172-k5c-tavan.md → 1650-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro ikame-üçgeni (LES-vs-şeker-pozitif + LES-vs-su-null) + Suez-glisemi AMA sonlanım-glisemi≠kilo; kohort-ters-nedensellikli.
- En-güçlü-null RCT-üçlü-null (Daher + Stamataki + Wulandari-havuzu) + tat-kompanzasyonu.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + sınıf-doz-YOK). → **VA-172 AÇIK-SÜRER (ikame-üçgenli + RCT-null; KAPANMADI)** (1651). Revival: eş-ölçümlü-seri + doz-ölçümlü-RCT.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-29 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | n2102-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | null-üçlü + tat |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — RCT-null-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-proyu-RCT-sanmışım; ikame-ayrımı-korundu |

## 7. YENİ İDDİALAR (1648+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1648 | Seri-0 (hitCount-29; üç-kavramlı-seri-YOK; Sylvetsky-trend-kilosuz) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1649 | RCT-kohort (n2102; Rogers-üçgeni + DRINK + Suez-mikrobiyota) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1650 | K5-null (Daher-null + Stamataki-tam-null; Higgins-kapalı) | D2/E1 | korele (null) | kanıtlı |
| 1651 | T416 ara-hüküm: VA-172 AÇIK-SÜRER (üçgen + null) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-172'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-416-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va172-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1648+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** ikame-yön-karışması; glisemi/kilo-sonlanım-ayrımı; kapalı-kayıt-borcu; tat-kompanzasyonu.
