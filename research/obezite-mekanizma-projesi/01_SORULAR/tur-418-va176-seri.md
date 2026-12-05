# TUR 418: VA-176 — MNP-BİYOMONİTORİNG-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-MATRİKS + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-ONDÖRDÜNCÜ)

`#VA-176` `#MNP` `#time-series` `#biyomonitoring` `#matriks`

**Tarih:** 2026-11-06
**Hedef:** VA-176 (standart MNP biyomonitoringi + prospektif BMI; time-series kolu on-dördüncü turu): kesintisiz-seri-avı + kohort-matriks-uyumu + K5-null + 3-tavan. Birinci VA-176 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + matriks-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + doz-yanıt → GÜÇLENİR; matriks-uyumsuzluk-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. T341/T365-omurgası yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1656+ (disk-doğrulamalı: 1655 tekil, max 1655).
**Sıra-güvenliği:** max-id + VA-176-yeni-dosya-yokluğu (va176-*) yazım-ÖNCESİ diskten doğrulandı (T340–T417 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T418-satırı K0-T419-birleştirme-kuralıyla (T392-T417 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### MNP-seri-kriteri-1
- **Operasyonel tanım:** Standart-MNP-biyomonitoring + prospektif-BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; kan/idrar/dışkı-tekil-ayrı).
- **Ölçüm:** hitCount-7-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Matriks-kuralı-1
- **Operasyonel tanım:** Kan/idrar/dışkı-matriks-uyumu (birim+boyut+LOD+blank-dörtlüsü); dışkı-atılım≠iç-doz.
- **Ölçüm:** 10-kohort-karşılaştırması + blank-kontrol + LOD-tablosu.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-MNP-BMI-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-7-taraması
### Ö2 — Kohort-matriks-paneli çıkar (10-kohort) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: matriks-karışması + LOD-körlüğü + davranış-null · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-pozitif-çıkar (matriks-karışık-çıktı).
### Taban-oran tahmini: time-series-sınıfı (on-dördüncü); Ö4-kalibrasyonu %60 (T417'de açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + doz-yanıt → GÜÇLENİR; matriks-uyumsuzluk-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Zhen-kesit + Xu-RKÇ) + K5b null (Castrogiovanni + Toxics + davranış-null) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-176; çapraz-chunk iddia-no takibi (1656+; T341/T365-ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va176-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (biyomonitoring-serisi) + Z2/Z4 (kohort + matriks + LOD) + Z5 (ambalaj-doğal-karışma + blank) ayrı ayaklarda; idrar-sayısı birikim sayılmayacak.
- **Yanlış varsayımlar:** (a) idrar-sayısı=birikim (matriks-tavanı); (b) kesit=dizi (zaman-tavanı); (c) LOD-altı=sıfır (LOD-tavanı); (d) hayvan-gavaj=insan-maruziyeti (doz-tavanı). Ucuz alternatif: Zhen-Tab + Castrogiovanni-Tab1/2 + Toxics-Tab önce okunur.
- **Revizyon:** K5c'ye NCT-registry-köprüsü eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | MNP × biomonitoring × obesity (hitCount-7) | seri-avı (0) |
| L2 | 10-kohort-matriks + Xu-RKÇ + NCT-köprü | kohort-matriks (Fig) |
| L3 | Castrogiovanni-null + davranış-null + blank | K5-null |
| K5a | En-güçlü-pro (Zhen-kesit + Xu-RKÇ) | aleyhte-çekirdek |
| K5b | Null (idrar-null + davranış-null) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + matriks + LOD) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va176-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-7; üç-kavramlı-seri-YOK; Zhen-tek-zamanlı + Castrogiovanni-null); kayıt TASLAK → 1656-bağlamı.
- L2: kohort-matriks-10 (kan/idrar/dışkı; birim/boyut/LOD-uyumsuz; Xu-null+pozitif-eş-raporlu); kayıt: va176-kohort-matriks.md → 1657.
- L3: K5-null (rho-0.33-ns + Wilcoxon-p1.00 + BMI-z-null); kayıt: va176-k5-null.md → 1658.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va176-k5c-tavan.md → 1658-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro kesitsel-kutup (Zhen-cinsiyet-ayrımlı + Xu-eş-raporlu) AMA prospektif-YOK + matriks-uyumsuz.
- En-güçlü-null idrar-matriks-null (rho-ns + p1.00 + BMI-z-null) + blank-kontrollü.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + kohort-pozitif-tutarlı-YOK). → **VA-176 AÇIK-SÜRER (matriks-karışık + seri-YOK; KAPANMADI)** (1659). Revival: matriks-uyumlu-kohort + tekrarlı-seri.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-7 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | 10-kohort-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | matriks-null + blank |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — matriks-karışık-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-pozitifi-seri-sandım; matriks-ayrımı-korundu |

## 7. YENİ İDDİALAR (1656+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1656 | Seri-0 (hitCount-7; üç-kavramlı-seri-YOK; Zhen-tek-zamanlı) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1657 | Kohort-matriks-10 (kan/idrar/dışkı; birim/boyut/LOD-uyumsuz) | D0/E4 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1658 | K5-null (rho-0.33-ns + p1.00 + BMI-z-null; blank-kontrollü) | D3/E1 | korele (null) | kanıtlı |
| 1659 | T418 ara-hüküm: VA-176 AÇIK-SÜRER (matriks + seri-YOK) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-176'ya betik YOK (ölçülmüyor-kolu; stale borcu yok); T341/T365 yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-418-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va176-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1656+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları · T341/T365 (yeniden-okuma-yok).
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** matriks-uyumsuzluğu; LOD-körlüğü; tek-zaman-tavanı; hayvan-doz-tavanı.
