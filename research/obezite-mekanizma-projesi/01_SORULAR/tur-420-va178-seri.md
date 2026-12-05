# TUR 420: VA-178 — SİGARA-ZAMAN-SERİSİ TURU (SERİ-0 + BIRAKMA-KİLO + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-ONALTINCI)

`#VA-178` `#sigara` `#time-series` `#bırakma` `#nikotin`

**Tarih:** 2026-11-06
**Hedef:** VA-178 (sigara prevalansı zaman serisi; time-series kolu on-altıncı turu): kesintisiz-seri-avı + bırakma-kilo-RKÇ + K5-null + 3-tavan. Birinci VA-178 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + bırakma-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + doz-yanıt → GÜÇLENİR; sağlıklı-bırakan-seçimi-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1664+ (disk-doğrulamalı: 1663 tekil, max 1663).
**Sıra-güvenliği:** max-id + VA-178-yeni-dosya-yokluğu (va178-*) yazım-ÖNCESİ diskten doğrulandı (T340–T419 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T420-satırı K0-T421-birleştirme-kuralıyla (T392-T419 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Sigara-seri-kriteri-1
- **Operasyonel tanım:** Sigara-prevalans/bırakma + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; prevalans-tekil + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-20298-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Bırakma-kuralı-1
- **Operasyonel tanım:** Bırakma-sonrası-kilo-artışı (Aubin-+4.67kg/12ay) + nikotin-ikame-atenüasyonu (NRT-ns) + doz-null-kolu (EC-RKÇ-sönümü).
- **Ölçüm:** Tab-2/3 + Fig-2/3-sönümü + kotinin-doz-NS.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-sigara-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-20298-taraması
### Ö2 — Bırakma-kilo-RKÇ-paneli çıkar (Aubin + Dale + Russo) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: EC-do-null + NRT-ns + sağlıklı-seçim · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — bırakma-pro-çıkar (doz-null-çıktı).
### Taban-oran tahmini: time-series-sınıfı (on-altıncı); Ö4-kalibrasyonu %60 (T419'da açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + doz-yanıt → GÜÇLENİR; seçim-sönümü-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Aubin-+4.67kg + Dale-doz-eğimi) + K5b null (Russo-sönüm + NRT-ns + kotinin-NS) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-178; çapraz-chunk iddia-no takibi (1664+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va178-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (prevalans-trendi) + Z2/Z4 (bırakma + nikotin-doz) + Z5 (seçim-doğal-deney + PAF) ayrı ayaklarda; bırakma-kilosu prevalans-kanıtı sayılmayacak.
- **Yanlış varsayımlar:** (a) bireysel-kilo-artışı=popülasyon-PAF (PAF-tavanı); (b) akut-nikotin=uzun-dönem (kinetik-tavanı); (c) kesit=dizi (zaman-tavanı); (d) EC-RKÇ=genel-popülasyon (örneklem-tavanı). Ucuz alternatif: Aubin-Tab2/3 + Russo-Fig2/3 + Dale-Fig2 önce okunur.
- **Revizyon:** K5c'ye PAF-küçük-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Sigara × trend/cessation × obesity (hitCount-20298) | seri-avı (0) |
| L2 | Aubin-meta + Dale-doz + Russo-EC | bırakma-kilo (Fig) |
| L3 | Russo-sönüm + NRT-ns + kotinin-NS | K5-null |
| K5a | En-güçlü-pro (bırakma-+4.67 + doz-eğimi) | aleyhte-çekirdek |
| K5b | Null (EC-sönüm + ikame-ns) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + bırakma + nikotin) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va178-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-20298; üç-kavramlı-seri-YOK; PATH/Tobacco-21/BUP-kol-seri-değil); kayıt TASLAK → 1664-bağlamı.
- L2: bırakma-kilo (Aubin-+4.67kg + Dale-doz-eğimi + Russo-EC-kohortu); kayıt: va178-birakma-nikotin.md → 1665.
- L3: K5-null (Russo-52hf-sönüm + NRT-12ay-ns + kotinin-NS); kayıt: va178-k5-null.md → 1666.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va178-k5c-tavan.md → 1666-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro bırakma-kilosu (+4.67kg + doz-eğimi) AMA PAF-küçük (2.3/9.6pp) + NRT-atenüasyon-ns.
- En-güçlü-null zaman-sönümü (12/24hf-pozitif→52hf-null) + doz-kolu-dışı-NS.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + PAF-büyük-YOK). → **VA-178 AÇIK-SÜRER (bırakma-VAR + seri-YOK; KAPANMADI)** (1667). Revival: eklemli-seri + PAF-büyük-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-20298 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | Aubin + Dale + Russo-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | sönüm + ns + seçim |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — doz-null-çıktı |
| Kendi hatam | Ö2-iyimserdim | Bırakma-proyu-seri-sandım; sönüm-ayrımı-korundu |

## 7. YENİ İDDİALAR (1664+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1664 | Seri-0 (hitCount-20298; üç-kavramlı-seri-YOK; PATH-kohort-seri-değil) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1665 | Bırakma-kilo (Aubin-+4.67 + Dale-eğim + Russo-EC) | D2/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1666 | K5-null (Russo-sönüm + NRT-ns + kotinin-NS) | D2/E1 | korele (null/sönüm) | kanıtlı |
| 1667 | T420 ara-hüküm: VA-178 AÇIK-SÜRER (bırakma + seri-YOK) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-178'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-420-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va178-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1664+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** PAF-küçük-tavanı; akut/uzun-dönem-kinetik-ayrımı; EC-örneklem-tavanı; kesit-tavanı.
