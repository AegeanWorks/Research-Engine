# TUR 439: VA-191 (GERÇEK) — NİASİN-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-3 + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-KIRKDOKUZUNCU)

`#VA-191` `#niasin` `#time-series` `#NNMT` `#1-MNA`

**Tarih:** 2026-11-06
**Hedef:** GERÇEK VA-191 (niasin/NNMT: Kannt-adipoz + Liu-1-MNA + You-RKÇ + Carbone-DXA; registry-verified veri-aciklari.md VA-191; H34 kapıları; time-series kolu kırk-dokuzuncu turu): kesintisiz-seri-avı + kohort-üçlüsü + K5-null + 3-tavan. Birinci GERÇEK VA-191 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + niasin-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + kohort-tutarlı-pozitif → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + va191-* PFAA yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1740+ (disk-doğrulamalı: 1739 tekil, max 1739; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-191s-yeni-dosya-yokluğu (va191s-*) yazım-ÖNCESİ diskten doğrulandı (T340–T438 dersi: tur-dosyası-numarası da diskten; LEDGER-ÖNCE kuralı uygulandı).
**K0-güvenliği:** 36.0 KB sınırda; T439-satırı K0-T440-birleştirme-kuralıyla (T392-T438 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Niasin-seri-kriteri-1
- **Operasyonel tanım:** Niasin/NNMT/1-MNA + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; VA-17b-null + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-59/52/38/64-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Niasin-kuralı-1
- **Operasyonel tanım:** Kohort-üçlüsü + RKÇ-null-merdiveni + H35-paketi-ayrışması (Kannt-adipoz + Liu-1-MNA + You-RKÇ + Carbone-DXA).
- **Ölçüm:** Tab-OR + WMD-null + FDC-sönümü.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-niasin-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-59-taraması
### Ö2 — Kohort-üçlüsü çıkar (Kannt + Liu + You) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: BMI-null + FDC-sönümü + H35-paketi · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-karışık-çıkar (null-ağırlıklı-çıktı).
### Taban-oran tahmini: time-series-sınıfı (kırk-dokuzuncu); Ö4-kalibrasyonu %60 (T438'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + kohort-tutarlı → GÜÇLENİR; null-merdiveni-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Kannt-adipoz + Liu-1-MNA + You-RKÇ) + K5b null (Carbone-sönüm + VA-17b-null + Kraus-paket) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-191-gerçek; çapraz-chunk iddia-no takibi (1740+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va191s-*; ayrı yollar, paylaşılan dosya yok; va191-ile-çakışma-YOK).
- **Trigger-vs-background:** Z1 (niasin-trendi) + Z2/Z4 (kohort + doz) + Z5 (H35-paket-doğal-karışma + FDC) ayrı ayaklarda; tek-nokta-korelasyon prospektif-sanılmayacak.
- **Yanlış varsayımlar:** (a) kesit=dizi (zaman-tavanı); (b) NNT/1-MNA=niasin-etkisi (aracı-tavanı); (c) UL-dışı=güvenli (doz-tavanı); (d) Mayo-ters-yön=koruma (seçim-tavanı). Ucuz alternatif: Kannt-Tab2 + Liu-Tab2 + Carbone-Tab3 önce okunur.
- **Revizyon:** K5c'ye H35-paketi-ayrışması eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Niasin/NNMT × trend/cohort × obesity (hitCount-59/52/38/64) | seri-avı (0) |
| L2 | Kannt + Liu + You-RKÇ + Kraus-yolak | kohort-üçlü (Fig) |
| L3 | Carbone-sönüm + VA-17b-null + Mayo-ters | K5-null |
| K5a | En-güçlü-pro (adipoz-NNMT + 1-MNA) | aleyhte-çekirdek |
| K5b | Null (BMI-null + FDC-sönüm) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + paket + UL) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va191s-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-59/52/38/64 + NNMT-kohort-38 + 1-MNA-64; üç-kavramlı-seri-YOK); kayıt TASLAK → 1740-bağlamı.
- L2: kohort-üçlüsü (n199/n1160/n5144; Kannt-adipoz + Liu-1-MNA + You-RKÇ-null); kayıt: va191s-nnmt-kohort.md → 1741.
- L3: K5-null (Carbone-FDC-sönümü + VA-17b-null + Kraus-paket-tavanı); kayıt: va191s-k5-null.md → 1742.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va191s-k5c-tavan.md → 1742-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro adipoz-NNMT-kutbu (Kannt + Liu) AMA ters-nedensellik-açık + kohort-null-ağırlıklı.
- En-güçlü-null FDC-sönümü (Carbone) + prospektif-null-band + H35-paketi.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-tutarlı-YOK). → **VA-191 AÇIK-SÜRER (mekanizma-açık + null-merdiven; KAPANMADI)** (1743). Revival: eklemli-seri + H35-ayarlı-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-59 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 3-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | tam-null-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — null-ağırlıklı-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-pozitifi-beklemişim; FDC-ayrımı-korundu |

## 7. YENİ İDDİALAR (1740+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1740 | Seri-0 (hitCount-59; üç-kavramlı-seri-YOK; VA-17b-null) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1741 | Kohort-üçlüsü (n199/n1160/n5144; adipoz-NNMT + 1-MNA + RKÇ) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1742 | K5-null (Carbone-sönüm + VA-17b-null + Kraus-paket) | D3/E1 | korele (null) | kanıtlı |
| 1743 | T439 ara-hüküm: VA-191 AÇIK-SÜRER (mekanizma + null-merdiven) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-191'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** 02_LITERATUR/iddia-defteri.md (canonical, 1740+, ÖNCE-YAZILDI) · `01_SORULAR/tur-439-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va191s-*.md` (4 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** NNMT-aracı-tavanı; kesit-tavanı; FDC-karışması-tavanı; yaşlı-kohort-tavanı.
