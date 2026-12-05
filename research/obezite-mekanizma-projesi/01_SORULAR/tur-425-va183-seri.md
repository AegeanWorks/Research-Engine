# TUR 425: VA-183 — AĞIR-METAL-ZAMAN-SERİSİ TURU (SERİ-0 + KOHORT-3 + K5-NULL + 3-TAVAN; TIME-SERIES-KOLU-YİRMİBİRİNCİ)

`#VA-183` `#ağır-metal` `#time-series` `#kurşun` `#kadmiyum`

**Tarih:** 2026-11-06
**Hedef:** VA-183 (ağır-metal zaman serisi: kurşun/kadmiyum/cıva; time-series kolu yirmi-birinci turu): kesintisiz-seri-avı + kohort-üçlüsü + K5-null + 3-tavan. Birinci VA-183 turu (time-series-kolu; AJAR-değil).
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ; tur-içi seri-kriteri + metal-kuralı).
**Kapsam kilidi:** Yeni VA açılmayacak. Time-series-kuralı: kesintisiz-seri + metal-tutarlı-pozitif → GÜÇLENİR; ters-yön-sürer → SÜRER; yeni-veri-YOK → SÜRER. H-kartı/envanter satırı YALNIZ Z-değişirse. Omurga yeniden okunmaz; aynı Fig'e yeni iddia numarası yazılmaz. **TASLAK-kuralı:** seri-avı D4/E3-tavanlı. Peer dosya/kayıtlarına dokunulmadı.
**İlgili iddialar:** H-kartı bloğu · yeni 1684+ (disk-doğrulamalı: 1683 tekil, max 1683).
**Sıra-güvenliği:** max-id + VA-183-yeni-dosya-yokluğu (va183-*) yazım-ÖNCESİ diskten doğrulandı (T340–T424 dersi: tur-dosyası-numarası da diskten).
**K0-güvenliği:** 36.0 KB sınırda; T425-satırı K0-T426-birleştirme-kuralıyla (T392-T424 satırı genişletilir).

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Metal-seri-kriteri-1
- **Operasyonel tanım:** Pb/Cd/Hg + obezite/BMI-eş-serisi (≥2 zaman-noktası Fig/Tab; biyomonitoring-tekil + kohort-tekil-ayrı).
- **Ölçüm:** hitCount-644-taraması + uygun-seri-sayımı (0-bulgu=yokluk-hükmü).

### Metal-kuralı-1
- **Operasyonel tanım:** Prospektif-doğum-kohortu-null (Braun-β-0.0) + kesitsel-ters-köprü (Harley-9y-pozitif vs prenatal-ters); metal/pestisit-kovaryet-tavanı.
- **Ölçüm:** Tab-2-null + OR-ters-gradyanı + yazar-verbatim-limiti.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ)

### Ö1 — Kesintisiz-metal-obezite-serisi BULUNMAZ (0-sürer) · güven: yüksek (%85) · doğrulama ölçütü: hitCount-644-taraması
### Ö2 — Kohort-üçlüsü çıkar (Smith + Shin + Li) · güven: yüksek (%80) · doğrulama ölçütü: Fig-kaydı
### Ö3 — Ekolojik-korelasyon-kanıt-değil hükmü sürer · güven: yüksek (%80) · doğrulama ölçütü: metodoloji-kaydı
### Ö4 — Aleyhte BULUNACAK: inversiyon-merdiveni + tek-spot + ters-nedensellik · güven: orta-yüksek (%65) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — 3-tavan karakterize edilir · güven: yüksek (%70) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö2-yönü — kohort-pozitif-çıkar (inversiyon-çıktı).
### Taban-oran tahmini: time-series-sınıfı (yirmi-birinci); Ö4-kalibrasyonu %60 (T424'te açık-sürdü).
### FALSİFİKATÖR (çift-yönlü): Kesintisiz-seri + metal-tutarlı → GÜÇLENİR; ters-yön-sürer → SÜRER; yeni-veri-YOK → SÜRER.

---

## 2. STAGE-2 PLAN-DOĞRULAMA (GUIDELINE + INDEX §A'ya karşı)

- **K5 ayrı geçiş mi:** evet — K5a en-güçlü-pro (Padilla-overlay + Li-inversiyon) + K5b null (Braun + Buser + Scinicariello) + K5c 3-tavan; lehte-geçişten bağımsız.
- **Operasyonel tanım var mı:** evet — §0 iki tanım; tanımsız terim yok.
- **Chunk planı:** indeks-önce; yalnız hedef VA-183; çapraz-chunk iddia-no takibi (1684+; ikinci-sayı-YOK).
- **Paralel batch'ler bağımsız mı:** evet — 4 kayıt-dosya (va183-*; ayrı yollar, paylaşılan dosya yok).
- **Trigger-vs-background:** Z1 (biyomonitoring-serisi) + Z2/Z4 (kohort + metal + matriks) + Z5 (seçim-doğal-deney + PAF) ayrı ayaklarda; kesitsel-inversiyon prospektif-sanılmayacak.
- **Yanlış varsayımlar:** (a) düşüş-trendi=sürücü-düşüşü (ekolojik-tavanı); (b) BPA-null=metal-null (analit-tavanı); (c) kesit=dizi (zaman-tavanı); (d) tek-maruziyet=karışım (karışım-tavanı). Ucuz alternatif: Smith-Tab2 + Braun-Tab2 + Buser-Tab2 önce okunur.
- **Revizyon:** K5c'ye pestisit-ortak-maruziyet eklendi. Plan revize edildi, swarm'a hazır.

---

## 3. ARAMA DALGALARI (Europe PMC + web; 2026-11-06 damgalı — Stage-3'te koşuldu)

| # | Sorgu | Dalgası |
|---|---|---|
| L1 | Metal × trend/NHANES × obesity (hitCount-644) | seri-avı (0) |
| L2 | Smith-viva + Shin-KoNEHS + Li-NHANES | kohort-üçlü (Fig) |
| L3 | Braun-null + Buser-ters + Scinicariello-invers | K5-null |
| K5a | En-güçlü-pro (ekolojik-overlay + Li-invers) | aleyhte-çekirdek |
| K5b | Null (prospektif-null + ters-köprü) | ayrım/tavan |
| K5c | 3-tavan (ekolojik + matriks + ters) | konfounder/tavan |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va183-*.md` (4 dosya; 1 D4/E3-tavan). Chat özeti kayıt değildir.

## 5. LİTERATÜR SONUCU (swarm dönüşü — Stage 3)

### 5.1 Arama kaydı sonucu
- L1: seri-0 (hitCount-644; üç-kavramlı-seri-YOK; NCHS-düşüş-kilosuz + Padilla-overlay); kayıt TASLAK → 1684-bağlamı.
- L2: kohort-üçlüsü (n999/n1458/n15959 + log2 + matriks; Smith-pro + Shin/Li-karışık); kayıt: va183-metal-kohort.md → 1685.
- L3: K5-null (Braun-β-0.0-ns + Buser-ters-köprü + Scinicariello-invers); kayıt: va183-k5-null.md → 1686.
- K5c: 3-tavan → aleyhte-sütunlarda (kayıt: va183-k5c-tavan.md → 1686-bağlamı).

### 5.2 K5 aleyhte + falsifikatör hükmü
- En-güçlü-pro ekolojik-overlay (Pb-düşüş × obezite-artış) + Shin/Li-kesitsel AMA temporallik-ters + matriks-karışık.
- En-güçlü-null prospektif-null (Braun-889-vizit) + ters-köprü + inversiyon-merdiveni.
- Falsifikatör: ATEŞLENMEDİ (time-series-kol). Killer-yok (kesintisiz-seri-YOK + metal-tutarlı-YOK). → **VA-183 AÇIK-SÜRER (inversiyon + seri-YOK; KAPANMADI)** (1687). Revival: tekrarlı-biyomonitoring + karışım-ölçümlü-kohort.

## 6. K13 SONCU

| Ö1 (seri-0) | ✅ **TUTTU** | hitCount-644 + eş-seri-0 |
| Ö2 (panel-çıktı) | ✅ **TUTTU** | Smith + Shin + Li-Fig-düzeyinde |
| Ö3 (ekolojik-hüküm) | ✅ **TUTTU** | seri-YOK |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | inversiyon + ters-köprü |
| Ö5 (tavan-karakterizasyonu) | ✅ **TUTTU** | 3-tavan |
| En çok yanlış çıkmasını beklediğim | Ö2-yönü | Korku-gerçekleşti — inversiyon-çıktı |
| Kendi hatam | Ö2-iyimserdim | Kohort-pozitifi-bekledim; ters-yön-korundu |

## 7. YENİ İDDİALAR (1684+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1684 | Seri-0 (hitCount-644; üç-kavramlı-seri-YOK; NCHS-düşüş-kilosuz) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1685 | Kohort-üçlüsü (n999/n1458/n15959; Smith-pro + karışık) | D3/E1 | katkılı (tavanlı) | kanıtlı (Fig; tavanlı) |
| 1686 | K5-null (Braun-β-0.0-ns + ters-köprü + inversiyon) | D3/E1 | korele (null/ters) | kanıtlı |
| 1687 | T425 ara-hüküm: VA-183 AÇIK-SÜRER (inversiyon + seri-YOK) | D9 | korele (açık) | belirsiz (tavanlı) |

Stale-check: VA-183'ye betik YOK (ölçülmüyor-kolu; stale borcu yok); omurga yeniden-okunmadı. Peer kayıtlarına dokunulmadı.

## 4. DOSYALAR + VERIFY + RİSK (Stage-3/4)

- **Dokunulacak:** `01_SORULAR/tur-425-*.md` (bu dosya) · `02_LITERATUR/kayitlar/va183-*.md` (4 yeni; 1 D4/E3-tavan) · `02_LITERATUR/iddia-defteri.md` (1684+, ≤400 krk) · `INDEX.md` DURUM (K0-birleştirme) · `AI-START-HERE.md` §2 (2 hücre).
- **Dokunmayacak:** chunk'lar (uret.py üretir) · `00_ARSIV/` · tuzak dosyalar · peer kayıtları.
- **Verify (sırayla):** `python 08_ARACLAR/uret.py` → `python 08_ARACLAR/sentez_uret.py` → `python -m pytest tests/ -q` → `kontrol.ps1 --max-id-doğrulamalı` → `aikit.py check` (AIKit klasöründen).
- **Riskler:** tek-maruziyet/karışım-ayrımı; prenatal/pediatrik-pencere-karışması; BPA-köprü-tavanı; kesit-tavanı.
