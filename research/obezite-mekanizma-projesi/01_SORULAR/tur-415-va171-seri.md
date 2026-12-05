# TUR 415: VA-171 — PSİKOTROP-REÇETE-ZAMAN-SERİSİ TURU (SERİ-0 + SINIF-AYRIMI + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-ONBİRİNCİ)

`#VA-171` `#psikotrop` `#time-series` `#reçete` `#endikasyon`

**Tarih:** 2026-11-06
**Hedef:** VA-171 (psikotrop-reçete zaman serisi; time-series kolu on-birinci turu): kesintisiz-seri-avı + sınıf-ayrımı + K5-null + 3-tavan. Birinci VA-171 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + endikasyon-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + sınıf-doz-yanıt → GÜÇLENİR; endikasyon-sönümü-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1644+ (disk-doğrulamalı: 1643 tekil, max 1643).
**Sıra-güvenliği:** max-id + VA-171-yeni-dosya-yokluğu (va171-*) yazım-ÖNCESİ diskten doğrulandı (T340–T414 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T415-satırı K0-T416-birleştirme-kuralıyla (T392-T414 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Psikotrop-seri-kriteri-1
- **Operasyonel tanım:** Psikotrop/antipsikotik/antidepresan-reçete + kilo/BMI/obezite-eş-serisi (≥2 zaman-noktası Fig/Tab; reçete-tekil + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-422-taraması + eklemli-seri-sayımı (0-bulgu=yokluk-hükmü).

### Endikasyon-kuralı-1
- **Operasyonel tanım:** Endikasyon/polifarmasi-karışması (Gafoor-RR + Correll-kontrolsüz + Heald-sönüm/flip); reçete≠nedensel-doz.
- **Ölçüm:** ayarlı-null + polifarmasi-sayısı + tanı-heterojenitesi.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-psikotrop-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-422-taraması
### Ö2 — Sınıf-paneli çıkar (Gafoor + Correll) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: endikasyon-sönümü + flupentiksol-tam-null · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — sınıf-pro-çıkar (heterojen-çıktı).
### Taban-oran tahmini: time-series-sınıfı (on-birinci); Ö4-kalibrasyonu %60 (T414'te açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + sınıf-doz → GÜÇLENİR; endikasyon-sönümü-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Correll-SGA + Gafoor-ad) + K5b null (Heald-sönüm + flupentiksol-tam-null + Serretti-kapalı) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-171; çapraz-chunk iddia-no takibi (1644+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va171-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (reçete-serisi) + Z2/Z4 (sınıf + doz + polifarmasi) + Z5 (endikasyon-doğal-karışma + tedavi-kümesi) ayrı ayaklarda; reçete-pozitif nedensellik sayılmayacak.
- **Yanlış varsayımlar:** (a) reçete=kullanım (adherans-tavanı); (b) SGA-hepsi-aynı (sınıf-tavanı); (c) kesit=dizi (zaman-tavanı); (d) kapalı-kayıt=kanıt (erişim-tavanı). Ucuz alternatif: Gafoor-Fig1 + Correll-Tab2 + Heald-Tab6 önce okunur.
- **Revizyon:** K5c'ye antidepresan-kol-borcu eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Psikotrop × trend/prescription × obesity (hitCount-422) | seri-avı (0) |
| L2 | Gafoor-ad + Correll-SGA + reçete-trendi | sınıf (Fig) |
| L3 | Heald-sönüm + flupentiksol-null + Serretti-kapalı | K5-null |
| K5a | En-güçlü-pro (SGA-kilo + ad-RR) | aleyhte-çekirdek |
| K5b | Null (Heald-sönüm + tam-null) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + endikasyon + polifarmasi) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va171-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-422; eklemli-seri-YOK; Bazo-ITS-birey-düzeyli); kayıt TASLAK → 1644-bağlamı.
- L2: sınıf-ayrımı (Gafoor-ad-RR + Correll-SGA-+8.6kg-kontrolsüz + tedavi-kümesi); kayıt: va171-sinif-kilo.md → 1645.
- L3: K5-null (Heald-sönüm/flip + flupentiksol-OR-1.00-tam-null; Serretti-kapalı-borç); kayıt: va171-k5-null.md → 1646.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va171-k5c-tavan.md → 1646-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro sınıf-heterojen (SGA-kilo + ad-RR) AMA kontrolsüz/endikasyonlu + doz-YOK.
- En-güçlü-null tedavi-kümesi-sönümü (polifarmasi + klinisyen-seçimi + tanı-heterojenitesi).
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + sınıf-doz-YOK). → **VA-171 AÇIK-SÜRER (sınıf-heterojen + endikasyonlu; KAPANMADI)** (1647). Revival: eklemli-seri + doz-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-422 + eklemli-0 |
| Ö2 (sınıf-paneli) | ✅ **TUTTU** | Gafoor + Correll-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | sönüm + tam-null |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — heterojen-çıktı |
| Kendi hatam | Ö2-iyimserdim | Sınıf-proyu-seri-sandım; endikasyon-ayrımı-korundu |

## 7. YENİ İDDİALAR (1644+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1644 | Seri-0 (hitCount-422; eklemli-seri-YOK; Bazo-ITS-birey) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1645 | Sınıf-ayrımı (Gafoor-ad + Correll-SGA + tedavi-kümesi) | D3 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1646 | K5-null (Heald-sönüm + flupentiksol-tam-null + Serretti-kapalı) | D3/E1 | korele (null) | kanıtlı |
| 1647 | T415 ara-hüküm: VA-171 AÇIK-SÜRER (heterojen + endikasyonlu) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-171'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-415-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va171-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1644+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** endikasyon-karışması; sınıf-heterojenitesi; adherans-körlüğü; kapalı-kayıt-borcu.
