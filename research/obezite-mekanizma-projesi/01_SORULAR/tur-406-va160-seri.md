# TUR 406: VA-160 — H2RA-KİLO-SERİSİ TURU (SERİ-0 + REÇETE-KİLO + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-İKİNCİ)

`#VA-160` `#H2RA` `#time-series` `#reçete` `#endikasyon`

**Tarih:** 2026-11-06
**Hedef:** VA-160 (yetişkin H2RA kilo verisi; time-series kolu ikinci turu): kesintisiz-H2RA-kilo-seri-avı + reçete-trendi + kilo-izlemi + K5-null + 3-tavan. Birinci VA-160 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + endikasyon-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + doz-yanıt → GÜÇLENİR; null-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. T243/T329-omurgası yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1608+ (disk-doğrulamalı: 1607 tekil, max 1607).
**Sıra-güvenliği:** max-id + VA-160-yeni-dosya-yokluğu (va160-*) yazım-ÖNCESİ diskten doğrulandı.
**K0-güvenliği:** 36.0 KB sınırda; T406-satırı K0-T407-birleştirme-kuralıyla (T392-T405 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### H2RA-seri-kriteri-1
- **Operasyonel tanım:** Yetişkin-H2RA + reçete/kullanım-trendi + kilo/BMI-eş-ölçümü (≥2 zaman-noktası Fig/Tab; reçete-VAR-kilo-YOK-ayrı-satırda).
- **Ölçüm:** hitCount-16-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Endikasyon-kuralı-1
- **Operasyonel tanım:** GERD/obezite-endikasyon-karışması + OTC-körlüğü; reçete-maruziyeti≠kullanım-maruziyeti (OTC-dışı).

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-H2RA-kilo-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-16-taraması
### Ö2 — H2RA-reçete-trendi çıkar (Kanada-1996-2019) · güven: orta (%60) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: kilo-null (Balouch-famotidin) + endikasyon-karışması · güven: orta (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2 — reçete-serisi-kilo-kolu-taşır (taşımadı).
### Taban-oran tahmini: time-series-sınıfı (ikinci); Ö4-kalibrasyonu %60 (T405'te açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + doz-yanıt → GÜÇLENİR; null-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (reçete-trendi + Ratliff/Saad-kilo) + K5b null (Balouch + Rasmussen/Poyurovsky) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-160; çapraz-chunk iddia-no takibi (1608+; T243/T329-ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va160-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (reçete-serisi) + Z2/Z4 (kilo + doz) + Z5 (OTC-doğal-körlük + endikasyon) ayrı ayaklarda; reçete-artışı kullanım-artışı sayılmayacak.
- **Yanlış varsayımlar:** (a) reçete=kullanım (OTC-tavanı); (b) H1-etkisi=H2-etkisi (ajan-tavanı); (c) kesit=dizi (zaman-tavanı); (d) COVID-kohortu=kilo-kohortu (sonlanım-tavanı). Ucuz alternatif: Levy-Tab1 + Balouch-Tab4 + Ratliff-Tab1 önce okunur.
- **Revizyon:** K5c'ye COVID-kohort-sonlanım-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | H2RA × trend/prescription × weight/BMI (hitCount-16) | seri-avı (0) |
| L2 | Levy-reçete + Ratliff-kilo + Saad-kilo tam-metin | reçete-kilo (3-Fig) |
| L3 | Balouch-famotidin + PPI-kontrol + endikasyon | K5-null |
| K5a | En-güçlü-pro (reçete-trendi + kilo-kohortları) | aleyhte-çekirdek |
| K5b | Null (Balouch-OR-0.735 + Rasmussen/Poyurovsky) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + endikasyon + OTC) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va160-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-16; üç-kavramlı-seri-YOK; Ranjbar-RKÇ-seri-değil); kayıt TASLAK → 1608-bağlamı.
- L2: reçete-trendi (Levy-1996-2019 + Ratliff-kesit + Saad-retrospektif; reçete-VAR-kilo-seri-YOK); kayıt: va160-recete-kilo.md → 1609.
- L3: K5-null (Balouch-famotidin-OR-0.735-ns + PPI-kontrol; kilo-delta-DEĞİL-farmakolojik-null); kayıt: va160-k5-null.md → 1610.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va160-k5c-tavan.md → 1610-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro reçete-trendi + kilo-kohortları AMA reçete≠kilo-serisi (eş-ölçüm-YOK); Ratliff-H1-karışık + Saad-pediatrik-küçük.
- Null-kutup farmakolojik-null + endikasyon-mekanik-köprüsü (kilo-delta-DEĞİL).
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK). → **VA-160 AÇIK-SÜRER (reçete-VAR + kilo-seri-YOK; KAPANMADI)** (1611). Revival: H2RA-kilo-kohortu + doz-yanıt.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-16 + eş-ölçüm-0 |
| Ö2 (reçete-trendi) | ✅ **TUTTU-kısmi** | reçete-VAR-kilo-YOK |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | reçete≠kullanım |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Balouch-null + endikasyon |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korku-gerçekleşti — kilo-kolu-taşınmadı |
| Kendi hatam | Ö2-iyimserdim | Reçete-serisini-kilo-vekil-sandım; eş-ölçüm-kuralı-korundu |

## 7. YENİ İDDİALAR (1608+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1608 | Seri-0 (hitCount-16; üç-kavramlı-seri-YOK; Ranjbar-seri-değil) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1609 | Reçete-kilo (Levy-1996-2019 + Ratliff + Saad; eş-ölçüm-YOK) | D9/D3z | korele (ayrı) | kanıtlı (Fig; tavanlı) |
| 1610 | K5-null (Balouch-OR-0.735-ns; farmakolojik-null; endikasyon-köprüsü) | D3z/E1 | korele (null/tavanlı) | kanıtlı (Fig; tavanlı) |
| 1611 | T406 ara-hüküm: VA-160 AÇIK-SÜRER (reçete + seri-YOK) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-160'ya betik YOK (ölçülmüyor-kolu; stale borcu yok); T243/T329 yeniden-okunmadı; Ç-34-taşınmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-406-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va160-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1608+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · T243/T329 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** reçete=kullanım-karışması; H1/H2-ajan-karışması; COVID-sonlanım-tavanı; OTC-körlüğü.
