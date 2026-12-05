# TUR 417: VA-175 — AD36-SEROPREVALANS-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-7 + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-ONÜÇÜNCÜ)

`#VA-175` `#Ad36` `#time-series` `#seroprevalans` `#kohort`

**Tarih:** 2026-11-06
**Hedef:** VA-175 (Ad-36 seroprevalans zaman serisi; time-series kolu on-üçüncü turu): kesintisiz-seri-avı + 7-kohort-karşılaştırması + titrasyon + K5-null + 3-tavan. Birinci VA-175 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + seroloji-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + kohort-pozitif → GÜÇLENİR; çapraz-tutarsızlık-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1652+ (disk-doğrulamalı: 1647 tekil, max 1647).
**Sıra-güvenliği:** max-id + VA-175-yeni-dosya-yokluğu (va175-*) yazım-ÖNCESİ diskten doğrulandı (T340–T416 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T417-satırı K0-T418-birleştirme-kuralıyla (T392-T416 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Ad36-seri-kriteri-1
- **Operasyonel tanım:** Ad36-seroprevalans + obezite/BMI-eş-serisi (≥3 zaman-noktası Fig/Tab; aynı-popülasyon/yöntem; tek-izlem-ayrı).
- **Ölçüm:** hitCount-74/186-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Seroloji-kuralı-1
- **Operasyonel tanım:** SNA/ELISA/ICC-saptama-eşiği-karşılaştırması (tavşan + insan-paneli); prospektif-RKÇ-etik-dışı (gözlemsel-zorunlu).
- **Ölçüm:** titre-eğrisi + cutoff-uyumu + kohort-içi-fark.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-Ad36-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-74/186-taraması
### Ö2 — Kohort-paneli çıkar (7-kohort + titrasyon) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: çapraz-tutarsızlık + etnik-karışma + PCR-negatif · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-pozitif-çıkar (karışık-çıktı).
### Taban-oran tahmini: time-series-sınıfı (on-üçüncü); Ö4-kalibrasyonu %60 (T416'da açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + kohort-pozitif → GÜÇLENİR; tutarsızlık-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Lin-longitudinal + Almgren + Na-pozitif) + K5b null (Brito + Goossens + Broderick) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-175; çapraz-chunk iddia-no takibi (1652+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va175-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (seroprevalans-serisi) + Z2/Z4 (kohort + titre + doz) + Z5 (enfeksiyon-doğal-maruziyet + etnik) ayrı ayaklarda; seropozitiflik enfeksiyon-zamanı sayılmayacak.
- **Yanlış varsayımlar:** (a) seropozitiflik=nedensellik (zaman-tavanı); (b) tek-kesit=seri (tasarım-tavanı); (c) ELISA=SNA (saptama-tavanı); (d) etnik-grup=genel (genelleme-tavanı). Ucuz alternatif: Lin-Tab1 + Brito-Tab1/2 + Chappell-Fig2 önce okunur.
- **Revizyon:** K5c'ye prospektif-RKÇ-etik-tavanı eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Ad36 × trend/seroprevalence × obesity (hitCount-74/186) | seri-avı (0) |
| L2 | Lin/Almgren/Chappell/Dubuisson + 7-kohort | kohort-titrasyon (Fig) |
| L3 | Brito-null + Goossens/Broderick-null | K5-null |
| K5a | En-güçlü-pro (Lin + Almgren + Na) | aleyhte-çekirdek |
| K5b | Null (Brito + Goossens + Broderick) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + kesit + etnik) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va175-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-74/186; BMI-kırılımlı-≥3-nokta-seri-YOK; VanderWal/Kim/Karachaliou-seri-değil); kayıt TASLAK → 1652-bağlamı.
- L2: kohort-7 (n5744 + titrasyon-n367; SNA/ELISA/ICC; Bonferroni-48-test); kayıt: va175-kohort-titrasyon.md → 1653.
- L3: K5-null (Brito-BMI-z-ns + ters-gradyan + 7/7-lipid-glisemi-null); kayıt: va175-k5-null.md → 1654.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va175-k5c-tavan.md → 1654-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro longitudinal-kutup (Lin-10y + Almgren + Na-pozitif) AMA Bonferroni-kırılgan + kesitsel-karışık.
- En-güçlü-null tutarsızlık-dörtlüsü (seroprevalans-null + BMI-z-null + PCR-negatif + obez-lean-ters).
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-pozitif-YOK-tutarlı). → **VA-175 AÇIK-SÜRER (kohort-karışık + seri-YOK; KAPANMADI)** (1655). Revival: seroloji-tekrarlı-kohort + etnik-tabakalı-seri.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-74/186 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 7-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | tutarsızlık-dörtlüsü |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — kohort-karışık-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-pozitifi-seri-sandım; tutarsızlık-ayrımı-korundu |

## 7. YENİ İDDİALAR (1652+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1652 | Seri-0 (hitCount-74/186; BMI-kırılımlı-≥3-nokta-seri-YOK) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1653 | Kohort-7 + titrasyon (n5744 + n367; SNA/ELISA/ICC; Bonferroni-48) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1654 | K5-null (Brito-BMI-z-ns + ters-gradyan + PCR-negatif) | D3/E1 | korele (null) | kanıtlı |
| 1655 | T417 ara-hüküm: VA-175 AÇIK-SÜRER (karışık + seri-YOK) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-175'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-417-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va175-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1652+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** seroloji-saptama-tavanı; kesit/zaman-karışması; etnik-genelleme-tavanı; prospektif-RKÇ-etik-tavanı.
