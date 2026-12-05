# TUR 291: S01.22 — FRUKTOZ MALABSORPSİYONU KAPANIŞ (NEGATİF)

`#s0122` `#malabsorpsiyon` `#nefes-testi` `#esik-doz` `#K5`

**Tarih:** 2026-11-04
**Hedef:** S01.22: Fruktoz malabsorpsiyon prevalansı ve eşik dozu nedir; nefes testi ile ayrılabilir mi? (S01.20-sonrası ikincil soru; T286 PLAN'ın Stage-3 uygulaması.)
**Kullanılan operasyonel tanımlar:** malabsorpsiyon / eşik-doz / nefes-testi-geçerliği (T291, koşum ÖNCESİ yazıldı; `tanimlar.md`'ye işlendi).
**Kapsam kilidi:** Yeni popülasyon sürücüsü iddia edilmez; yeni VA açılmadı (VA-188'e not bu dosyada; `veri-aciklari.md` satırına tablo-bütünlüğü riskiyle dokunulmadı — sapma notu §5'te). T285/T290 dosya ve kayıtlarına dokunulmadı.
**İlgili iddialar:** S01.20 (GI-elendi) + S01.9/T284 (fruktoz-özgüllük kapandı) + H03 1092–1096/1156–1161 (ledger-bağlı, yeniden-hesap YOK) + yeni 1176–1180.

---

## ÖZET KARTI (≤10 satır)

| Kalem | Değer |
|---|---|
| Yeni iddia | 1176, 1177, 1178, 1179, 1180 (S01.22 kapanış) |
| Şerh düşülen | yok (yeni soru; eski satır değişmedi) |
| Kapanan borç | S01.22 (negatif); VA-188'e not (satır editi değil) |
| Öz-düzeltme | 1 (VA-188 notu `veri-aciklari.md`'ye işlenemedi — gerekçe §5) |
| K13 | Ö1 ✅, Ö2 ✅ (zayıf), Ö3 ✅, Ö4 ✅, Ö5 ✅ |
| Zayıflatan iddiam | yok (H03 zaten belirteç düzeyindeydi; bu tur pekiştirdi) |
| Yanlış öngörüm | Ö2'nin tek-eşik-sayısı (~25g): eşik protokol-bağımlı çıktı, tek sayı yazılmadı |
| Bulduğum aleyhte | Faria dörtlü-null + Disse ayarlı-terslik (OR 0.35) + Tuck plazma-dissosiyasyonu |

---

## 1. K13 ÖN-KAYIT (T286'da arama ÖNCESİ yazıldı, kilitli — aynen)

### Ö1 — Malabsorpsiyon yaygındır ama doz-bağımlı · güven orta (%55) · doğrulama: doz-tabakalı prevalans Fig/Tab
### Ö2 — Eşik-doz ~25g · güven orta (%50) · doğrulama: doz-karşılaştırmalı ≥1 kontrollü-challenge
### Ö3 — Malabsorpsiyon GI-semptomu öngörür ama habitual alımı/BMI'yi öngörmez · güven orta-yüksek (%65) · doğrulama: semptom-pozitif + alım/BMI-null ayrışmış ≥1 çalışma
### Ö4 — Null BULUNACAK: nefes-pozitifliği ile habitual-fruktoz/BMI ilişkisiz · güven orta (%55) · doğrulama: K5 ayrı geçişte ≥1 ayarlı-null serisi
### Ö5 — Nefes-testi + doz-eşiği + semptom-alım ayrışmasıyla kısmi kapanış + VA-188 notu · güven orta (%50)
### En çok yanlış çıkmasını beklediğim: Ö2 (~25g eşik) — protokoller heterojen, tek-eşik çökebilir.
### Taban-oran: S01-sınıfı ~%25–30.
### FALSİFİKATÖR: Nefes-pozitif vs negatif gruplarda ayarlı habitual-fruktoz/BMI farkı YOKSA → malabsorpsiyon obezite-mekanizması olarak ÖLÜR (semptom-fenotipi kalır).

## 2. K13 SONUCU (kayıt dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **TUTTU** | 15g %6–20 → 25g %23–46 (Jung) → 35g %44.7 (Wilder-Smith); doz-yönü tutarlı (1176) |
| Ö2 | ✅ **ZAYIF-TUTTU** | Yön tuttu ama tek-eşik-sayısı yazılamadı: eşik doz+matriks+eşik-tanımına bağımlı; ~25g "aday-bant" olarak kaldı |
| Ö3 | ✅ **TUTTU** | Semptom-malabsorpsiyon ayrışması: klinik semptom test-semptomuyla korele (r=0.34–0.61), malabsorpsiyonla değil (1178) |
| Ö4 | ✅ **TUTTU** | Faria dörtlü-null (alım/BMI/BIA/zonulin) + Disse ayarlı-terslik OR 0.35 + Kwiecien BMI-SDS benzer (1177) |
| Ö5 | ✅ **TUTTU** | S01.22 negatif kapandı; VA-188 notu bu dosyada + 1180'de (satır editine dokunulmadı) |
| En çok yanlış beklenen | Ö2 | Korku gerçekleşti: tek-sayı çöktü ama yön yaşadı — kalibrasyonun doğru çalıştığı yer burası |
| Kendi hatam | — | Bu turda plan-PMID hatası yapılmadı; Fig-doğrulanmış 3 kayıt (Jung, Wilder-Smith, Faria) + Kwiecien L2-çaprazı kullanıldı; #2/#3/#6 taslak olarak işaretlendi, hühme girmedi |

## 3. ARAMA KAYDI (T286 §2, 2026-11-04 damgalı — T291'de yeniden koşulmadı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(fructose) AND TITLE_ABS:(malabsorption OR breath OR "hydrogen breath") AND TITLE_ABS:(prevalence OR dose OR threshold)` | 61 | Jung 2018 (Fig) + Wilder-Smith 2013 (Fig) + 7 taslak-aday |
| L2 | `TITLE_ABS:(fructose) AND TITLE_ABS:(breath) AND TITLE_ABS:(symptom OR intake OR BMI OR obesity)` | 8 aday | Faria 2026 (Fig) + Kwiecien 2021 (Fig) |
| K5 | `TITLE_ABS:(fructose) AND TITLE_ABS:(malabsorption) AND TITLE_ABS:(null OR "no association" OR "not associated" OR "no difference")` | 80 | 6 null-aday (1 Fig + 2 çapraz-Fig + 3 taslak) |
| K5b | `TITLE_ABS:("breath test") AND TITLE_ABS:(validity OR reproducibility OR methane OR "non-producer")` | 286 (ilk-100) | H2-tavanı + CH4-aralığı + eşik-heterojenliği |

Kayıt dosyaları (T286 dalgası, `d48f671` ile committed): `02_LITERATUR/kayitlar/2026-s01-22-L1-malabsorpsiyon-arama.md`, `...-L2-semptom-alim-arama.md`, `...-K5-aleyhte.md`, `...-K5b-test-gecerligi.md`. Figür+supplement düzeyi; chat özeti kayıt değildir.

## 4. NE DEĞİŞTİ

- **Yeni:** iddia **1176** (doz-tabakalı pozitivite, D3/E2, kanıtlı) · **1177** (adipozite-null, D3/E2, olası) · **1178** (semptom-dissosiyasyon, D1+D3/E1, olası) · **1179** (test-tavanı, D3/E2, olası) · **1180** (T291 kapanış-sentezi, D9, olası/veri yok).
- **Güncellendi:** `02_LITERATUR/tanimlar.md` (3 tanım: malabsorpsiyon / eşik-doz / nefes-testi-geçerliği) · `01_SORULAR/soru-haritasi.md` §2c S01.22 satırı (negatif kapandı).
- **Şerh:** yok (S01.20/H03 satırlarına dokunulmadı; H03 zaten T287'de belirteç düzeyinde).
- **Sentez:** `09_SENTEZ` `uret.py` + sentez-üretici ile üretildi (elle yazılmadı).

## 5. AÇILAN BORÇLAR (yeni VA YOK — plan kilidi)

| Borç | İçerik |
|---|---|
| Fig-borcu | Disse 2013 (PMID 23625781), Tuck 2021 (PMID 33844393), Walker 2012 (PMID 23529994) tam-Fig kayıtları (paywall/subscription; metadata-özet düzeyinde kullanıldı, hükme Fig-sayısı girmedi) |
| Sapma notu | VA-188 satırına S01.22-notu `veri-aciklari.md`'ye işlenemedi: satır ~2000+ krk tek-satır tablo; edit ruptür riski > fayda. Not 1180 + bu dosyada duruyor; VA-188 kapanış turunda satır yeniden yazılırken eklenecek |
| Peer sınırı | T290 (VA-01-NHIS) dosya ve kayıtlarına dokunulmadı; `tanimlar.md` NHIS-kuralı aynen korundu |

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)

- `python -m pytest tests/ -q` → ✅ **10 passed, 136 subtests passed** (4.89s).
- `kontrol.ps1 -Yeni 1176,1177,1178,1179,1180` → beklenen 5 iddia yerinde; §1b uzlaşma ✅ (1178/1178); 9-boru ✅; §2 kırık-yok ✅; §3 yeni-çakışma-yok (max tur 291) ✅; §4 K0 35.2/36KB ✅; §4.5 K-T7 ✅; §8 envanter ✅; §10 K12d: yeni satır yok, eski borç 31 (grandfather); §11 AI-START tazeliği ✅ (T291; 1178 max 1180); §12 türetilmiş-tazelik ✅; §13 çöküş-çağlayanı ✅. Toplam **24 SORUN — tamamı tur-dışı ön-borç**: 23× §6 VA-RAPOR (VA06/07/27-29/30-38/41-43: betik/çıktı/docstring eksikliği, bu tur hiçbir VA raporuna dokunmadı) + 1× K12d **1162** (T288 satırı, D4/E1'de `/E1**` kalıbı + kaynak sütununda PMID yok; T288'den miras, bu turda düzeltilmedi — Kural 7 + "checking'de düzeltme yok" kuralı gereği implementation'a iade).
- `pmid.ps1 -Defter` → ✅ **552 tekil PMID'in hiçbiri geri çekilmemiş** (yeni 6 PMID dahil). ⚠ Aracın 2. bölümü (kimlik dökümü) `NullArrayIndex` ile çöktü — tur-dışı araç-borcu, repro: `powershell -NoProfile -ExecutionPolicy Bypass -File .\08_ARACLAR\pmid.ps1 -Defter` (retraction bölümü geçer, döküm çöker).
- `python 08_ARACLAR/uret.py` → ✅ KAYIPSIZLIK GEÇTİ (1178 tekil, max 1180, 3 chunk).
- `python 08_ARACLAR/sentez_uret.py` → önce stale (`dosya-envanteri.csv`), koşum sonrası ✅ OK (1178 satır → 1064 verified + 114 backfill).
- `python aikit.py check obezite-mekanizma-projesi` (kit kökünden) → ✅ **4/4 gates passed** (test, hygiene, guidelines, secrets).
- K14: sayılar birincil Fig/Tab'dan (1176: Table 1-2/Fig 1-3; 1177: Tablo2-3/Fig1; 1178: RCT-AUC + r-değerleri; 1179: Table 3 varyantları); yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC REST hitleriyle doğrulandı (gri-literatür yok).
