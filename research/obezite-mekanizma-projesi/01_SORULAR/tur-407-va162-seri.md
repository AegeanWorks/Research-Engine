# TUR 407: VA-162 — ANTİBİYOTİK-ZAMAN-SERİSİ TURU (SERİ-0 + CANTARUTTI + LEONG-NULL + 3-TAVAN; TIME-SERIES-KOLU-ÜÇÜNCÜ)

`#VA-162` `#antibiyotik` `#time-series` `#sibling` `#mikrobiyota`

**Tarih:** 2026-11-06
**Hedef:** VA-162 (antibiyotik zaman serisi; time-series kolu üçüncü turu): kesintisiz-seri-avı + Cantarutti-kohortu + Leong-sibling-null + 3-tavan. Birinci VA-162 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + sibling-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + doz-yanıt → GÜÇLENİR; sibling-null-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1612+ (disk-doğrulamalı: 1611 tekil, max 1611).
**Sıra-güvenliği:** max-id + VA-162-yeni-dosya-yokluğu (va162-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T407-satırı K0-T408-birleştirme-kuralıyla (T392-T406 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Antibiyotik-seri-kriteri-1
- **Operasyonel tanım:** Antibiyotik-reçete/kullanım + kilo/BMI/obezite-eş-serisi (≥2 zaman-noktası Fig/Tab; reçete-tekil + kohort-tek-pencere-ayrı-satırda).
- **Ölçüm:** hitCount-1414-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Sibling-kuralı-1
- **Operasyonel tanım:** Discordant-kardeş/ikiz-sabit-etkide popülasyon-sinyalinin sönmesi (Leong-aOR-1.02 + maternal-0.95 + ikiz-0.91 → üçlü-null).
- **Ölçüm:** Tab-3-pop vs Tab-4-aile-içi; mikrobiyota-ölçüm-YOK-tavanı-ayrı.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-antibiyotik-kilo-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-1414-taraması
### Ö2 — Erken-yaşam-kohortu çıkar (Cantarutti-aHR-1.06) · güven: orta (%60) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: sibling-null + endikasyon-karışması · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — Cantarutti-doz-merdiveni-pozitif-çıkar (aile-kontrolü-yok).
### Taban-oran tahmini: time-series-sınıfı (üçüncü); Ö4-kalibrasyonu %60 (T406'da açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + doz-yanıt → GÜÇLENİR; sibling-null-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Cantarutti + Goodwin/Sing/Heyman) + K5b null (Leong-sibling + Gerber-ikiz + Jess) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-162; çapraz-chunk iddia-no takibi (1612+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va162-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (reçete-serisi) + Z2/Z4 (erken-pencere + doz + sibling) + Z5 (aile-doğal-kontrol + mikrobiyota) ayrı ayaklarda; popülasyon-pozitif aile-null-ile-birlikte-okunacak.
- **Yanlış varsayımlar:** (a) pop-pozitif=nedensellik (aile-tavanı); (b) reçete-tekil-seri=eş-seri (eş-ölçüm-tavanı); (c) mikrobiyota-iddiası=ölçüm (aracılık-tavanı); (d) Feil-kapalı=kanıt (erişim-tavanı). Ucuz alternatif: Cantarutti-Tab2 + Leong-Tab3/Tab4 önce okunur.
- **Revizyon:** K5c'ye Feil-kapalı-erişim-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Antibiyotik × trend/prescription × obesity/BMI (hitCount-1414) | seri-avı (0) |
| L2 | Cantarutti-Pedianet + Goodwin/Sing/Heyman-kohort | erken-yaşam (D3/E1) |
| L3 | Leong-sibling + Gerber/Jess-null + Feil-kapalı | K5-null |
| K5a | En-güçlü-pro (Cantarutti-aHR-1.06 + doz-merdiveni) | aleyhte-çekirdek |
| K5b | Null (aOR-1.02 + maternal-0.95 + ikiz-0.91) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + endikasyon + aracılık) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va162-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-1414; üç-kavramlı-seri-YOK; Elli/Trinh-kilo-kolsuz); kayıt TASLAK → 1612-bağlamı.
- L2: Cantarutti-pro (n121.540; aHR-1.06; doz-1.00/1.04/1.06/1.14-monoton; ilk-reçete-ters-gradyan); kayıt: va162-erken-yasam.md → 1613.
- L3: Leong-üçlü-null (per-kurs-aOR-1.02 + maternal-0.95 + ikiz-0.91; Feil-kapalı-borç); kayıt: va162-k5-null.md → 1614.
- K5c: 3-tavan (ekolojik/endikasyon/aracılık; 12/12-ölçüm-YOK); kayıt: va162-k5c-tavan.md → 1614-bağlamı.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro doz-merdivenli (monoton + ters-gradyan) AMA aile-kontrolü-YOK + endikasyon/maternal-BMI/diyet-ölçülmedi.
- En-güçlü-null aile-içi-sönme (pop-1.04-11 → 0.95/1.02/0.91) + Gerber-ikiz-null + mikrobiyota-ölçüm-0/12.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK). → **VA-162 AÇIK-SÜRER (pop-PRO + aile-NULL; KAPANMADI)** (1615). Revival: doz + sibling + mikrobiyota-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-1414 + eş-seri-0 |
| Ö2 (Cantarutti-pro) | ✅ **TUTTU** | aHR-1.06-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | reçete≠kullanım-serisi |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | üçlü-null + endikasyon |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — doz-merdiveni-pozitif-çıktı |
| Kendi hatam | Ö2-iyimserdim | Aile-kontrolsüz-pozu-abarttım; sibling-düzeltmesi-korundu |

## 7. YENİ İDDİALAR (1612+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1612 | Seri-0 (hitCount-1414; üç-kavramlı-seri-YOK; Elli/Trinh-kilo-kolsuz) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1613 | Cantarutti-pro (n121.540; aHR-1.06; doz-monoton; ters-gradyan) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1614 | Leong-üçlü-null (aOR-1.02 + maternal-0.95 + ikiz-0.91) | D3/E1 | korele (null) | kanıtlı |
| 1615 | T407 ara-hüküm: VA-162 AÇIK-SÜRER (pop-PRO + aile-NULL) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-162'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-407-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va162-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1612+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** pop-vs-aile-gerilimi; endikasyon-körlüğü; mikrobiyota-ölçülmedi; Feil-kapalı.
