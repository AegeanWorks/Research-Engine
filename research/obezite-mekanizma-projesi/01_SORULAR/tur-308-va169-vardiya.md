# TUR 308: VA-169 — VARDİYA/GECE-ÇALIŞMA ZAMAN-SERİSİ + H09 ZAMAN-KAPISI

`#VA-169` `#H09` `#vardiya` `#gece-çalışma`

**Tarih:** 2026-11-04
**Hedef:** VA-169 — T253 H09-kapanışının açık-kalanı: (a) vardiya/gece-çalışma prevalansı ülke/zaman-serisi (işgücü-anketleri + sektör-ve killeri), (b) prospektif vardiya→kilo kohortları (işe-giriş-BMI'li, ayrılma-yönlü), (c) H09 popülasyon-atfedilebilir-riski kurulabilirliği. Z1/Z2 zaman-kapısı turu (tetikleyici adayı sınanmaz).
**Kullanılan operasyonel tanımlar:** Vardiya-tanımı (tanimlar.md, T253) + aşağıda 1 tur-kapsamlı tanım (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. H-kartı YOK (çerçeve-sorusu; envanter değişmez). Peer dosya/kayıtlarına dokunulmayacak. T253 omurga kayıtları yeniden okunmaz.
**İlgili iddialar:** T253 bloğu 997–1001 + Ç-43 · yeni 1234+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIM (okuma öncesi)

### Vardiya-sınıfı
- **Operasyonel tanım:** Gece-vardiyası (00–05 arası ≥3sa) / rotasyonlu-vardiya / uzun-saat (>48h/hf) — ayrı sınıflar, aynı torbada değil; referans = sabit-gündüz.
- **Ölçüm:** Sınıf-prevalansı (%) + vardiya-yılı + gece-sıklığı/ay; her tahminde sınıf + eşik-saat belirtilir.
- **Hüküm kuralı:** Sınıf belirtilmeden vardiya-hükmü kurulmaz; meslek-SES-ayarısız tahmin kısmi-etiketli olur.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Vardiyalı-oran 1980s→2000s artar (hizmet-sektörü-büyümesiyle) · güven: orta (%50) · doğrulama ölçütü: ulusal-anket sınıf-serisi Fig/Tab hücresi
### Ö2 — Artış obezite-kırılmasını ÖNCELER · güven: orta-düşük (%40) · doğrulama ölçütü: kırılma-yılı vs prevalans-dönüm-noktası
### Ö3 — Atfedilebilir-risk veri-yokluğunda kurulamaz · güven: orta-yüksek (%60) · doğrulama ölçütü: RR + maruziyet-dağılımı ikilisinin yokluğu (kayıtlı arama-sonucu)
### Ö4 — Aleyhte BULUNACAK: vardiya-null kohort VEYA seçim-açıklamalı-null · güven: orta-yüksek (%60) · doğrulama ölçütü: K5a/K5b ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Öz-bildirim-vardiya + sağlıklı-işçi-seçimi tavanı bireysel-atfı öldürür · güven: orta (%55) · doğrulama ölçütü: seçim-analizli kayıt + D3z-tavanı notu
### En çok yanlış çıkmasını beklediğim: Ö2 — hizmet-sektörü-büyümesi vardiya-sınıfıyla birebir örtüşmeyebilir; dönüm-noktası bulanık çıkabilir.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Ulusal vardiya-serisi flat/azalan çıkarsa veya ayarlı-kohort null verirse → "vardiya-sürücüsü" ÖLÜR (H09 zaman-koluna daralır). Tersi (önden-artış + doz-yanıtlı-prospektif): zaman-kapısı açılır.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(shift OR night) AND TITLE_ABS:(work OR worker) AND TITLE_ABS:(trend OR prevalence OR secular) AND TITLE_ABS:(obesity OR BMI)` | — | — |
| L2 | `TITLE_ABS:("shift work" OR "night shift") AND TITLE_ABS:(obesity OR "weight gain" OR BMI) AND TITLE_ABS:(prospective OR cohort OR longitudinal)` | — | — |
| K5a | `TITLE_ABS:("shift work" OR "night work") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association" OR "no effect")` | — | — |
| K5b | `TITLE_ABS:("shift work") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(selection OR "healthy worker" OR confounding)` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T253 omurgası yeniden okunmaz.

### 2.2 Vardiya-prevalans zaman-serisi (L1)
- **Cho 2025 (PMID 40112798, D4/E1, MIDUS 2-dalga n=3328 + NLSY79 n=10.3k):** toplam DÜZ (gece 3.08→3.73 ns); lise-altı gündüz −8.6pp/akşam +6.2pp; Q1-gece 2.23→6.69 (p=.03). TEK dönüm-yılı YOK. Obezite-kırılma-karşılaştırması YOK (1236).
- **Wong 2025 (PMID 41054842, D4/E1, NHIS-2015 n=19.4k):** gece %14.2; CPS-2004 %3.1 ile tanım-kırıklı (kıyaslanamaz); ulaştırma %30.2, koruma %47.4 (1236).
- **DaSilva (PMID 41496871, D4/E1, n≈400):** %22.6→%20.3 düz; kötü-uyku artışı dönem-etkisi; BMI YOK (1236).
- Kayıtlar: `va169-2025-cho-nonday-trend.md` · `va169-2025-wong-overnight.md` · `va169-2025-dasilva-brezilya-gece.md`.

### 2.3 Prospektif vardiya→kilo (L2)
- **VanDuijne 2024 (PMID 39221466, D3z/E4, n=36.3k, ~5.5y):** >%5-kilo IRR 1.07 (tüm), postmenopozal 1.23, ≥4-gece 1.37; premenopozal ns; entry-BMI + exit-etkileşim analizli (1237).
- **Lee 2016 (PMID 27980794, D3/E4, n=934, ÖLÇÜLMÜŞ-bel):** 20–29 OR 3.21 (0/174 separasyon-şerhli); 30–39 ns; tenure model-dışı (1237).
- **Amini (PMID 31934569, D3/E4, n=3686):** eğim 0.347 vs 0.203/yıl (AYARSIZ) (1237).
- Kayıtlar: `va169-2024-vanduijne-nightshift-weightgain.md` · `va169-2016-lee-abdominal-obesity.md` · `va169-2019-amini-bmi-trajectory.md`.

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a-null (3 kayıt):** Elshaer (PMID 37035269, D4, n=647 ÖLÇÜLMÜŞ): 3-katman ham+ayarlı NULL. Kim (PMID 24354395, D4, n=9989): güncel NULL + doz-NULL (3.30→1.37 sönümlenmesi). Buchvold (PMID 29487940, D3, n=2965 prospektif): grup-pozitifi DURURKEN sürekli-doz ns (1238).
- **K5b-seçim (3 kayıt):** Daghlas 2021 MR (PMID 33712841, D4/E1, n=190k): +1SD-BMI → sık-vardiya OR 1.30 / sık-gece 1.44; ayrılma null. Nabe-Nielsen (PMID 18728910, D3z): giriş-obezite→akşam 1.30 ham→ayarlı-null; sigara-karıştırıcısı. Kivimaki (PMID 16804623, D3z, n=7037): giriş +1.1pp; geçişte obezite OR 0.88 ns; en-hastalar ÇIKIYOR (1239).
- **Falsifikatör hükmü:** ÜRETİLDİ — toplam-seri düz + dönüm-noktası yok; ayarlı-kohort null'lar (Kim/Elshaer/Buchvold-doz); seçim-açıklaması (MR + giriş + çıkış). "Vardiya-sürücüsü" ÖLDÜ (popülasyon-düzeyinde); kohort-pozitifleri alt-grup-kanadı yaşar. Killer-tersi BULUNAMADI (1240).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (vardiyalı-oran artar) | ⚠️ **KISMEN YANLIŞ** | Toplam DÜZ (gece +0.65pp ns); artış yalnız alt-grupta (eğitim/gelir) |
| Ö2 (önceler) | ❌ **YANLIŞ** | Dönüm-noktası YOK (2-dalga); öne-geçme test edilemedi |
| Ö3 (atfedilebilir-risk kurulamaz) | ✅ **TUTTU** | RR + dağılım ikilisi hiçbir kayıtta yok |
| Ö4 (aleyhte bulunacak) | ✅ **TUTTU** | Null üçlüsü + MR-seçim + giriş/çıkış-gradyanları |
| Ö5 (seçim-tavanı) | ✅ **TUTTU** | Daghlas 1.30/1.44 + giriş-farkları + tenure-paradoksu |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korkum gerçekleşti — dönüm-noktası bulanık değil, YOK |
| Kendi hatam | — | Bu turda plan-PMID hatası yok (12/12 batch-doğrulandı); sıra-disiplini korundu (disk max 1235 → 1236+) |

## 4. YENİ İDDİALAR (1236-1240; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1236 | Vardiya-trendi toplam-düz, artış alt-grupta | D4/E1 | korele | kanıtlı |
| 1237 | Prospektif kohortlar alt-grup-pozitif | D3+D3z/E4 | korele | kanıtlı (karışık) |
| 1238 | K5a null üçlüsü (doz-yok + eşik-kırılgan) | D3-D4/E4 | korele (aleyhte) | kanıtlı |
| 1239 | K5b seçim üçlüsü (MR + giriş + çıkış) | D3z+D4/E1 | korele (aleyhte) | kanıtlı |
| 1240 | T308 kapanış: vardiya-sürücüsü öldü | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-169'a betik/rapor YOK (stale borcu yok); sayılar birincil Fig/Tab'lardan; T253 omurgasına dokunulmadı (yalnız bağlandı). Peer kayıtlarına/dosyalarına dokunulmadı (s01-1-T309 + 1232-1235 ayrık).

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-169'a not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py`; `python -m pytest tests/ -q`; `kontrol.ps1 -Yeni <yeni-nolar>` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı. Tur-sayısı T308; defter-sıra-çakışması kapanışta diskten kontrol edilir.
