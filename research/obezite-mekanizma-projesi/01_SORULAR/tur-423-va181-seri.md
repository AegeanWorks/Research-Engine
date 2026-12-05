# TUR 423: VA-181 — AKTİVİTE-ZAMAN-SERİSİ TURU (SERİ-3 + KOHORT-3 + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-ONDOKUZUNCU)

`#VA-181` `#aktivite` `#time-series` `#NEAT` `#akselerometre`

**Tarih:** 2026-11-06
**Hedef:** VA-181 (fiziksel-aktivite/NEAT zaman serisi; time-series kolu on-dokuzuncu turu): KNHANES/Vigitel-seri + Davies/Shiroma/Martin-kohortu + Kang-null + 3-tavan. Birinci VA-181 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + telafi-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + telafi-YOK → GÜÇLENİR; telafi-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı (3-aday-özet-düzeyli). Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1676+ (disk-doğrulamalı: 1675 tekil, max 1675).
**Sıra-güvenliği:** max-id + VA-181-yeni-dosya-yokluğu (va181-*) yazım-ÖNCESİ diskten doğrulandı (T340–T422 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T423-satırı K0-T424-birleştirme-kuralıyla (T392-T422 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Aktivite-seri-kriteri-1
- **Operasyonel tanım:** Aktivite/NEAT/sedanter + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; KNHANES/Vigitel-tekil-ayrı).
- **Ölçüm:** KNHANES/Vigitel-Fig + Han/Wahrhaftig/DosSantos; NEAT-üçlüsü-YOK-tavanı-ayrı.

### Telafi-kuralı-1
- **Operasyonel tanım:** Egzersiz-telafisi (%46-69 / −308±158 / %82.6-kompanzasyon) + BEE-sürücülüğü (−0.93/−0.51) + plato (~230-ns).
- **Ölçüm:** Speakman/Pontzer/Martin-Fig + Kang-doz-null.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-aktivite-eş-serisi BULUNUR (3-aday) · güven: orta (%55) · doğrulama ölçütü: KNHANES/Vigitel-taraması
### Ö2 — Kohort-üçlüsü çıkar (Davies + Shiroma + Martin) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%75) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: telafi + Kang-null + sedanter-alan-karışması · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö1-yönü — seri-BMI-eş-ölçer (özet-düzeyli-çıkar).
### Taban-oran tahmini: time-series-sınıfı (on-dokuzuncu); Ö4-kalibrasyonu %60 (T422'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + telafi-YOK → GÜÇLENİR; telafi-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Han-KNHANES + Vigitel + Davies) + K5b null (Kang + Hu/Hsueh + Speakman/Pontzer) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-181; çapraz-chunk iddia-no takibi (1676+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va181-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (aktivite-trendi) + Z2/Z4 (telafi + doz) + Z5 (kompanzasyon-doğal-deney + akselerometre) ayrı ayaklarda; öz-bildirim objektif-sanılmayacak.
- **Yanlış varsayımlar:** (a) öz-bildirim=akselerometre (ölçüm-tavanı); (b) özet-seri=Fig-seri (tavan); (c) kesit=dizi (zaman-tavanı); (d) NEAT-tanımı=ölçümü (tanım-tavanı). Ucuz alternatif: Davies-Fig1/2 + Martin-Fig1/2 + Kang-Fig3 önce okunur.
- **Revizyon:** K5c'ye Brezilya-ayrışması eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Aktivite/NEAT × trend × obesity (hitCount-2220) | seri-avı (3-aday) |
| L2 | Davies-akselerometre + Shiroma + Martin-RKÇ | kohort-üçlü (Fig) |
| L3 | Kang-null + Hu/Hsueh + Speakman/Pontzer | K5-null |
| K5a | En-güçlü-pro (KNHANES + Vigitel + Davies) | aleyhte-çekirdek |
| K5b | Null (telafi + doz-YOK + alan-karışması) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + ölçüm + sedanter) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va181-*.md` (4 dosya; 1 TASLAK-ağırlıklı). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-3-aday (Han-KNHANES + Wahrhaftig-Vigitel + DosSantos-patern; özet-düzeyli + NEAT-0); kayıt TASLAK → 1676-bağlamı.
- L2: kohort-üçlü (Davies-akselerometre-null + Shiroma-öz-bildirim + Martin-telafi-RKÇ); kayıt: va181-aktivite-kohort.md → 1677.
- L3: K5-null (Kang-+0.12-ns + Hu/Hsueh-alan + Speakman-BEE + Pontzer-plato); kayıt: va181-k5-null.md → 1678.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va181-k5c-tavan.md → 1678-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro aktivite-ilişkisi (KNHANES/Vigitel + Davies-kohort) AMA telafi-kutbu (Martin + BEE + plato) + öz-bildirim-tavanı.
- En-güçlü-null telafi-merdiveni (%46-69 + −308±158 + %82.6 + doz-YOK) + sedanter-alan-karışması.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (telafi-ölçümsüz-seri-YOK + kohort-pozitif-tutarlı-YOK). → **VA-181 AÇIK-SÜRER (seri-3-aday + telafi-merdivenli; KAPANMADI)** (1679). Revival: akselerometre-serisi + telafi-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-3-aday) | ✅ **TUTTU-kısmi** | özet-düzeyli + NEAT-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 3-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | eklemli-analiz-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | telafi-merdiveni |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö1-yönü | Korku-gerçekleşti — eş-ölçüm-özet-düzeyli |
| Kendi hatam | Ö1-iyimserdim | Özet-seriyi-Fig-sandım; ölçüm-ayrımı-korundu |

## 7. YENİ İDDİALAR (1676+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1676 | Seri-3-aday (Han/Vigitel/DosSantos; özet-düzeyli; NEAT-0) | D9/E4 | korele (kısmi) | kanıtlı (tavanlı) |
| 1677 | Kohort-üçlü (Davies-null + Shiroma + Martin-telafi) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1678 | K5-null (Kang-+0.12-ns + telafi-merdiveni + alan-karışması) | D1/E1 | korele (null) | kanıtlı |
| 1679 | T423 ara-hüküm: VA-181 AÇIK-SÜRER (seri + telafi) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-181'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-423-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va181-*.md` (4 yeni) · `02_LITERATUR/iddia-defteri.md` (1676+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** öz-bildirim/akselerometre-ayrımı; özet/Fig-seri-ayrımı; telafi-karışması; sedanter-alan-tavanı.
