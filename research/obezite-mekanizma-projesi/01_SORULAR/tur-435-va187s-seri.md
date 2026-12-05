# TUR 435: VA-187 (GERÇEK) — RAFİNE-TAHIL-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-ÜÇLÜ + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-OTUZBİRİNCİ)

`#VA-187` `#rafine-tahıl` `#time-series` `#GI` `#kohort`

**Tarih:** 2026-11-06
**Hedef:** GERÇEK VA-187 (rafine-tahıl/glisemik-yük: SUN-kohortu + Cochrane-RKÇ + insülin-clamp; registry-verified veri-aciklari.md VA-187; H05 kapıları; time-series kolu otuz-birinci turu): kesintisiz-seri-avı + kohort-üçlüsü + K5-null + 3-tavan. Birinci GERÇEK VA-187 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + GI-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + kohort-tutarlı-pozitif → GÜÇLENİR; heterojenite-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga + va187-alev yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1724+ (disk-doğrulamalı: 1723 tekil, max 1723; LEDGER ÖNCE YAZILDI).
**Sıra-güvenliği:** max-id + VA-187s-yeni-dosya-yokluğu (va187s-*) yazım-ÖNCESİ diskten doğrulandı (T340–T434 dersi: tur-dosyası-numarası da diskten; LEDGER-ÖNCE kuralı uygulandı).
**K0-güvenliği:** 36.0 KB sınırda; T435-satırı K0-T436-birleştirme-kuralıyla (T392-T434 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Tahıl-seri-kriteri-1
- **Operasyonel tanım:** Rafine-tahıl/glisemik + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; kohort-tekil + trend-tekil-ayrı).
- **Ölçüm:** hitCount-50-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### GI-kuralı-1
- **Operasyonel tanım:** SUN-null + Cochrane-null + clamp-ters + çocuk-tam-null-dörtlüsü; Wan-concurrent-H01-tavanlı.
- **Ölçüm:** Tab-OR + MD-null + insülin-ters-merdiveni.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-tahıl-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-50-taraması
### Ö2 — Kohort-üçlüsü çıkar (SUN + Cochrane + clamp) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: çocuk-null + RKÇ-mütevazı + H01-tavanı · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-pro-çıkar (null-ağırlıklı-çıktı).
### Taban-oran tahmini: time-series-sınıfı (otuz-birinci); Ö4-kalibrasyonu %60 (T434'te açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + kohort-tutarlı → GÜÇLENİR; heterojenite-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Wan-concurrent + clamp-ters) + K5b null (Kalaitzopoulou-tam + Ni-mütevazı + SUN-null) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-187-gerçek; çapraz-chunk iddia-no takibi (1724+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va187s-*; ayrı yollar, paylaşılan dosya yok; va187-ile-çakışma-YOK).
- **Trigger-vs-background:** Z1 (tahıl-trendi) + Z2/Z4 (kohort + doz) + Z5 (H01-doğal-karışma + FFQ) ayrı ayaklarda; concurrent-pozitif prospektif-sanılmayacak.
- **Yanlış varsayımlar:** (a) GI-metabolik=GI-kilo (sonlanım-tavanı); (b) kesit=dizi (zaman-tavanı); (c) FFQ-tahmin=ölçüm (ölçüm-tavanı); (d) çocuk-yetişkin-aynı (yaş-tavanı). Ucuz alternatif: SUN-Tab3 + Kalaitzopoulou-Fig2 + Wan-Tab2 önce okunur.
- **Revizyon:** K5c'ye H01-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Tahıl/GI × trend × obesity (hitCount-50) | seri-avı (0) |
| L2 | SUN + Cochrane + clamp-beşlisi + çocuk-meta | kohort-üçlü (Fig) |
| L3 | Kalaitzopoulou-null + Ni-mütevazı + Wan-H01 | K5-null |
| K5a | En-güçlü-pro (concurrent + ters-clamp) | aleyhte-çekirdek |
| K5b | Null (çocuk-tam + SUN + Cochrane) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + GI-metod + H01) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va187s-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-50; üç-kavramlı-seri-YOK; uzunlamasına-tekil + derleme-kilosuz); kayıt TASLAK → 1724-bağlamı.
- L2: kohort-üçlüsü (n9267/n403; SUN-null + Cochrane-null + clamp-ters); kayıt: va187s-kohort-clamp.md → 1725.
- L3: K5-null (Kalaitzopoulou-tam-null + Ni-mütevazı + Wan-H01-tavanlı); kayıt: va187s-k5-null.md → 1726.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va187s-k5c-tavan.md → 1726-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro concurrent-kutup (Wan + clamp-ters) AMA H01-tavanlı + eşzamanlı-tasarım.
- En-güçlü-null çocuk-tam-null + SUN-null + Cochrane-null + RKÇ-kısa-heterojen.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-tutarlı-YOK). → **VA-187 AÇIK-SÜRER (kohort-karışık + seri-YOK; KAPANMADI)** (1727). Revival: eklemli-seri + H01-ayarlı-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-50 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 3-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | üçlü-null-tavanı |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — null-ağırlıklı-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-pozitifi-bekledim; null-ayrımı-korundu |

## 7. YENİ İDDİALAR (1724+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1724 | Seri-0 (hitCount-50; üç-kavramlı-seri-YOK; Revheim-tekil) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1725 | Kohort-üçlüsü (n9267/n403; SUN-null + Cochrane-null + clamp-ters) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1726 | K5-null (Kalaitzopoulou-tam + Ni-mütevazı + Wan-H01) | D3/E1 | korele (null) | kanıtlı |
| 1727 | T435 ara-hüküm: VA-187 AÇIK-SÜRER (karışık + seri-YOK) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-187'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga + va187-alev yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** 02_LITERATUR/iddia-defteri.md (canonical, 1724+, ÖNCE-YAZILDI) · `01_SORULAR/tur-435-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va187s-*.md` (4 yeni) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · va187-alev (yeniden-okuma-yok).
- **Verify (sırayla):** çift-kayıt-kontrolü → `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** FFQ-ölçüm-tavanı; concurrent/prospektif-ayrımı; H01-karışması-tavanı; RKÇ-süre-tavanı.
