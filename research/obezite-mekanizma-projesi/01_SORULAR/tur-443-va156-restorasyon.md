# TUR 443: VA-156 — RETİNOİD-RESTORASYON-PROTOTİP TURU (SERİ-0 + FREN-PANELİ + K5-NULL; AÇIK-KALDI)

`#VA-156` `#retinoid` `#ATRA` `#desülfasyon` `#intranazal`

**Tarih:** 2026-11-06
**Hedef:** VA-156 (tanisitik/retinoid restorasyon kapasitesi: fren + inducer-boşluğu + intranazal-protokol; registry-verified; time-series-dışı deneysel-tasarım turu): kesintisiz-seri-avı + Stoney/Wagner + K5-null + 3-tavan. Birinci VA-156 turu (deneysel-tasarım kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + restorasyon-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Restorasyon-kuralı: in-vivo-agonist + C4S-desülfasyon → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı; Wagner-kolu-Fig-borçlu. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1753+ (disk-doğrulamalı: 1752 tekil, max 1752; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-156-yeni-dosya-yokluğu (va156-*) yazım-ÖNCESİ diskten doğrulandı (T340–T442 dersi: tur-dosyası-numarası da diskten; LEDGER-ÖNCE kuralı uygulandı).
**K0-güvenliği:** 36.0 KB sınırda; T443-satırı K0-T444-birleştirme-kuralıyla (T392-T442 satırı genişletilir).

---

## 0. TUR-KAPSAMLI RESTORASYON TANIMI (okuma öncesi)

### Restorasyon-kriteri-1
- **Operasyonel tanım:** İn-vivo-retinoid-restorasyon-prototipi (intranazal-agonist + C4S-desülfasyon + gıda/kilo-sonlanımı); Kai-advers + Alonge-tersle-birlikte.
- **Ölçüm:** hitCount-14-taraması + in-vivo-null-merdiveni (0-prototip = yokluk-hükmü).

### Fren-kuralı-1
- **Operasyonel tanım:** T3-uyarımlı-retinoid-sentez-freni (Raldh1-4.0x + Agrp-1.7x + Cyp26b1-2.0x); ALDH1A-inducer-YOK-tavanı-ayrı.
- **Ölçüm:** Tab-qPCR + agonist-boşluğu + kesit-tavanı.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — İn-vivo-restorasyon-prototipi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-14-taraması
### Ö2 — Fren-paneli çıkar (Stoney + Wagner-TASLAK) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%75) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: in-vivo-null + intranazal-boşluğu · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — fren-pozitif-çıkar (karışık-çıktı).
### Taban-oran tahmini: deneysel-sınıf (birinci); Ö4-kalibrasyonu %60 (T442'de açık-kaldı).
### FALSİFİKATÖR (çift-yönlü): İn-vivo-agonist + desülfasyon → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Stoney-fren + ALDH1A-boşluğu) + K5b null (Schlotawa-tarayici + Alonge-kilosuz) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-156; çapraz-chunk iddia-no takibi (1753+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va156-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (restorasyon-serisi) + Z2/Z4 (fren + doz) + Z5 (intranazal-doğal-yol + sham) ayrı ayaklarda; in-vitro-rescue in-vivo-sanılmayacak.
- **Yanlış varsayımlar:** (a) in-vitro-rescue=in-vivo (ölçek-tavanı); (b) fren=restorasyon (yön-tavanı); (c) kesit=dizi (zaman-tavanı); (d) Wagner-açık=açılabilir (erişim-tavanı — borca yazıldı). Ucuz alternatif: Stoney-Fig3/5 + Alonge-Fig4 + Schlotawa-Fig1 önce okunur.
- **Revizyon:** K5c'ye Kai-advers-yönü eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Fig taraması; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Retinoid-restorasyon × obezite (hitCount-14) | seri-avı (0) |
| L2 | Stoney + Wagner + ALDH1A-boşluğu | fren-paneli (Fig) |
| L3 | Schlotawa + Alonge-ters | K5-null |
| K5a | En-güçlü-pro (fren + tamir-tavanlı) | aleyhte-çekirdek |
| K5b | Null (in-vivo-null-merdiveni) | ayrım/tavan |
| K5c | 3-tavan (in-vivo + intranazal + set-point) | konfounder/tavan |

Fig-düzeyinde okuma → `02_LITERATUR/kayitlar/va156-*.md` (4 dosya; 1 D4/E3-tavan + 1 Fig-borcu). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-14; üç-kavramlı-seri-YOK; Kai-advers + Alonge-ters); kayıt TASLAK → 1753-bağlamı.
- L2: fren-paneli (Raldh1-4.0x + Agrp-1.7x + Cyp26b1-2.0x; Wagner-borçlu); kayıt: va156-stoney-wagner.md → 1754.
- L3: K5-null (Schlotawa-tarayici + Alonge-kilosuz-sürer); kayıt: va156-k5-null.md → 1755.
- K5c: 3-tavan (in-vivo-YOK + intranazal-boş + set-point-ters); kayıt: va156-k5c-tavan.md → 1755-bağlamı.

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro fren-kutbu (T3-sentez + tamir-mekanizması) AMA in-vivo-restorasyon-YOK + intranazal-agonist-YOK.
- En-güçlü-null prototip-boşluğu (0-prototip + adversarial-yön + ters-yön).
- Falsifikatör: ATEŞLENMEDİ (deneysel-kol). Killer-yok (prototip-YOK). → **VA-156 AÇIK (FREN-VAR + RESTORASYON-YOK; KAPANMADI)** (1756). Revival: intranazal-agonist + desülfasyon-ölçümü.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-14 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | Stoney-Fig-düzeyinde (Wagner-borçlu) |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | null-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-kısmen-gerçekleşti — fren-karışık |
| Kendi hatam | Ö2-iyimserdim | Freni-restorasyon-sandım; boşluk-ayrımı-korundu |

## 7. YENİ İDDİALAR (1753+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1753 | Seri-0 (hitCount-14; üç-kavramlı-seri-YOK; Kai-advers + Alonge-ters) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1754 | Fren-paneli (Raldh1-4.0x + Agrp-1.7x + Cyp26b1-2.0x; Wagner-borçlu) | D1/E2 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1755 | K5-null (Schlotawa-tarayici + Alonge-kilosuz-sürer) | D8/D6/E3 | korele (null) | kanıtlı |
| 1756 | T443 ara-hüküm: VA-156 AÇIK (fren + restorasyon-YOK) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-156'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** 02_LITERATUR/iddia-defteri.md (canonical, 1753+, ÖNCE-YAZILDI) · `01_SORULAR/tur-443-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va156-*.md` (4 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** in-vitro/in-vivo-ayrımı-tavanı; Wagner-kapalı-borcu; intranazal-boşluk-tavanı; de-connect-tavanı.
