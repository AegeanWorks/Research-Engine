# TUR 297: VA-192 — BEBEK 0–24 AY MATERNAL-AYARLI TEYİT + 2009 WIC AYRŞTIRMASI

`#VA-192` `#S00.9` `#bebek` `#WIC` `#maternal-ayar`

**Tarih:** 2026-11-04
**Hedef:** VA-192 — T276 negatif-kapanışının ayarlı teyidi: (a) maternal/SES/genetik-ayarlı 0–24ay prospektif bebek adipozitesi, (b) 2009 WIC gıda-paketi revizyonu ayrıştırması, (c) non-Hispanik siyah alt-grup izlemi. Z7-çerçeve deliği kapatma (negatif-doğrulama turu; tetikleyici adayı sınanmaz).
**Kullanılan operasyonel tanımlar:** ölçümlü-pencere (tanimlar.md, analog) + aşağıda 2 tur-kapsamlı tanım (okuma ÖNCESİ yazıldı).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. H-kartı YOK. Peer T296 dosya/kayıtlarına dokunulmayacak. T276'nın 2 kaydı yeniden okunmaz (yalnızca bağlanır).
**İlgili iddialar:** T276 bloğu 1112–1114 (S00.9 negatif) + Ç-66 · yeni 1200+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### WIC-paket-ayrıştırması
- **Operasyonel tanım:** 2009 WIC gıda-paketi revizyonu öncesi-sonrası + uygun-katılmayan/katılmayan kontrol grubuyla DID-benzeri karşılaştırmalı bebek/çocuk adipozite değişimi.
- **Ölçüm:** DID katsayısı (Δprevalans-pp / Δz-skor + %95 CI) + paralellik-varsayımı şerhi + evren-notu (WIC-evreni ≠ ulusal).
- **Hüküm kuralı:** Kontrol-kolu yoksa nedensel dil yasak; WIC-evreni bulgusu ulusal-seri gibi okunmaz.

### Maternal-ayar-kademesi
- **Operasyonel tanım:** Bebek-adipozite tahmininin kovaryat derinliği: kademe-0 ham → kademe-1 maternal-BMI-ayarlı → kademe-2 +SES → kademe-3 +genetik/kardeş-sabit-etki.
- **Ölçüm:** Her tahmin kademesiyle raporlanır; kademe-atlama (ham→kardeş) yasaktır.
- **Hüküm kuralı:** Kademe belirtilmeden "ayarlı" hükmü kurulmaz; ham-null + ayarlı-pozitif ayrışması ayrı iddia ister.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Maternal-ayarlı tahminler ham-null'da kalır (ayar sönümlemez, zaten null) · güven: orta (%55) · doğrulama ölçütü: kademe-1/2/3 Fig-hücresi
### Ö2 — 2009 WIC revizyonu düşüşü pakete ayrışır, seküler-trendden bağımsız bileşen taşır · güven: orta (%50) · doğrulama ölçütü: pre/post + kontrollü DID katsayısı
### Ö3 — Non-Hispanik siyah alt-grup sinyali SES-ayarıyla yıkanır · güven: orta (%50) · doğrulama ölçütü: ham vs ayarlı OR yan-yana Fig/Tab
### Ö4 — Aleyhte BULUNACAK: ≥1 maternal-ayarlı-pozitif VEYA pre-2009-yükseliş VEYA kardeş-sabit-etkili-pozitif · güven: orta-yüksek (%60) · doğrulama ölçütü: K5a/K5b ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Kesintisiz 0–24ay ulusal seri YOK çıkar (yapısal boşluk teyidi) · güven: orta-yüksek (%65) · doğrulama ölçütü: seri-envanter yokluğu (kayıtlı arşiv-taraması)
### En çok yanlış çıkmasını beklediğim: Ö2 — WIC-etkisini seküler-trendden ayıran tasarım bulunamayabilir; revizyon-sinyali ekolojik kalır.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Maternal-ayarlı prospektif 0–24ay adipozite-pozitifi (doz-yanıtlı) → "S00.9-negatif" ÖLÜR (postnatal-tetikleyici yeniden açılır; VA-192 pozitif kapanır). Tersi (ayarlı-null + paket-ayrışması): negatif güçlenerek kalır.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(infant OR baby OR toddler) AND TITLE_ABS:("weight-for-length" OR adiposity OR BMI) AND TITLE_ABS:(trend OR secular OR NHANES OR WIC)` | — | — |
| L2 | `TITLE_ABS:("maternal obesity" OR "pre-pregnancy BMI") AND TITLE_ABS:(infant OR offspring) AND TITLE_ABS:(growth OR adiposity) AND TITLE_ABS:(adjusted OR sibling)` | — | — |
| K5a | `TITLE_ABS:(infant OR baby OR offspring) AND TITLE_ABS:(obesity OR overweight OR adiposity) AND TITLE_ABS:(maternal) AND TITLE_ABS:(positive OR higher OR increased OR "dose-response")` | — | — |
| K5b | `TITLE_ABS:(WIC) AND TITLE_ABS:(decline OR null OR rebound OR increase) AND TITLE_ABS:(obesity OR overweight OR "weight-for-length")` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T276 kayıtları (`2017-akinbami-bebek-antropometri.md`, `2017-freedman-wic-bebek.md`) yeniden okunmaz, yalnızca bağlanır.

### 2.2 Bebek-trend/maternal-ayar (L1+L2)
- **Emmerich 2025 (PMID 39946125, D9/E1):** <24ay WHO ≥97.7 %8.1→%8.1 (2013–14→2021–23), yıllık −0.04 [−0.53,+0.44] p=.86 (Tablo 1); 2–5y aynı tabloda +0.50/yıl p=.01 → kırılma 24. aydan sonra (1200).
- **Huang 2026 (PMID 41832455, D0/E2, n=20.764):** obez-anne OR ham 5.13 → full-ayarlı 1.82 [1.46–2.28]; paternal-BMI + EGWG en atenüatan; GDM/HDP minimal (1202).
- **Zeng 2026 (PMID 42434413, D0/E2, n=707):** obez-anne aOR 2.23 [1.18–4.20] (kademe-1); ham-OR yok (1202).
- **Benjamin-Neelon 2020 (PMID 32859735, D3/E1, n=666, %68.6 siyah):** gıda-güvensizliği→BMI-z +0.18 [0.01–0.35] p=.04 (maternal-ayarlı); WIC×maruziyet p=.691 null (1202).
- **Rerkasem 2024 (PMID 38544732, D0/E1, DXA n=391):** +1 pBMI → FM +460g ayarlı (güçlendi); VAT null; LM de artar; pencere ~20yaş (1202).
- **KRİTİK TASARIM BORCU:** vuruşlarda sibling-sabit-etki/MR YOK (en güçlü kontrol Huang'daki paternal-ayar).
- Kayıtlar: `va192-2025-emmerich-nhanes-bebek.md` · `va192-2026-huang-tayvan-adiposite.md` · `va192-2026-zeng-bebek-adiposite.md` · `va192-2020-benjaminneelon-gidaguvenlik.md` · `va192-2024-rerkasem-dxa-eriskin.md`.

### 2.3 WIC-ayrıştırma (L1-WIC kolu)
- **Daepp 2019 (PMID 30936251, D9-ITS/E1, ~2.3–3.2M/dalga):** pre +0.23 pp/yıl → eğim-değişimi −0.57 [−0.69,−0.44]; kontrol grubu YOK; maternal/makrozomi ayarları sonucu değiştirmedi (1201).
- Kayıt: `va192-2019-daepp-wic-paket.md`. Chaparro 2019 (ideal bebek-pencere paket-makalesi) paywall → Fig-borcu, iddia yok.

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a-maternal (3 kayıt):** Maslin 2024 (PMID 38872055, D0/E2, n=33.172): maternal-obezite→2y-OWOB aOR 1.33 [1.16–1.53] (sibling-ayarlı modelde sağ-kalır); interpregnancy-değişim null. Österroos 2024 (PMID 39231783, D0/E1, n=30.197): excessive-GWG→4y aOR 1.17–1.25 + doğum→18ay sürüklenme. Mao 2024 (PMID 39695512, D0/E2, n=833): ppBMI→pcBMI %20.5'i 0–2y-trajektori-dolaylı. Üçü de KORELE (sibling/MR yok — dürüstlük notu kayıtlarda).
- **K5b-WIC (3 kayıt):** Zhao 2024 (PMID 38105679, D9/E1, 16.6M): %1.84→%2.03 APD +0.23 p<.001, 2016 düğümü, 2020≈2010. Pan 2018 (PMID 29309485, D9/E1, 22.6M): 2000→2004 +0.26 düşüşten büyük; düğümler 2004/2010; NHANES-ulusal null. Sekhobo 2010 (PMID 20297748, D9/E1, ~190k/yıl): 16.7%→14.7% düşüş 2003→2007'de (paket-ÖNCESİ) + overweight artışı + EWPH atfı.
- **Falsifikatör hükmü:** ölüm-kolu ÜRETİLDİ ama tavanlı — maternal-ayarlı-pozitifler var (Huang/Maslin/Mao merdivenleri) AMA sibling/MR-tasarım yok → S00.9-negatif ÖLMEDİ, DARALDI: "popülasyon-bebek-trend null" yaşar (1200), "maternal-risk de null" öldü (1202). Paket-atfı üç cepheden öldü (1201+1203). Killer durur: sibling/MR-pozitif + paket-DID (1204).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (ayarlı-null kalır) | ⚠️ **KISMEN YANLIŞ** | Ulusal-null tuttu (Emmerich); ama kohort-ayarlı-pozitifler sağ-kaldı (1.82/1.33/2.23) — farklı estimand |
| Ö2 (WIC pakete ayrışır) | ❌ **YANLIŞ** | Daepp kontrolsüz; Sekhobo-öncesi + Pan-hizasızlık + Zhao-rebound → paket-atfı çöktü |
| Ö3 (alt-grup yıkanır) | ⚠️ **KISMEN** | Benjamin-Neelon ayarlı-sinyali korudu (+0.18); Zhao Hispanik artışı en büyük (+0.41) |
| Ö4 (aleyhte bulunacak) | ✅ **TUTTU** | K5a merdivenleri + K5b V-dönüşü/düğüm-hizasızlığı/öncesi-düşüş |
| Ö5 (0–24ay seri yok) | ❌ **YANLIŞ (iyi yönde)** | Emmerich 0–24ay 2013–2023 serisi VAR; Chaparro paywall-borç |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korku gerçekleşti — paket-ayrışması kurulamadı |
| Kendi hatam | — | Bu turda plan-PMID hatası yok (11/11 batch-doğrulandı); T295'teki sıra-disiplini korundu (disk max 1199 → 1200+) |

## 4. YENİ İDDİALAR (1200-1204; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1200 | Emmerich <24ay null-uzantısı (0–24ay, 2023) | D9/E1 | korele (trend-null) | kanıtlı |
| 1201 | Daepp ITS düşüş ama paket-atfı kontrolsüz | D9/E1 | katkılı + korele | kanıtlı/olası |
| 1202 | Maternal-ayar merdiveni pozitif sağ-kalır, sibling/MR yok | D0/E1-E2 | korele | kanıtlı (karışık) |
| 1203 | WIC-rebound üçlüsü, paket-hesabı tutmuyor | D9/E1 | korele (aleyhte) | kanıtlı |
| 1204 | T297 kapanış: S00.9-negatif daralarak yaşar | D9 | contributory | olası/veri yok (kapanış) |

Stale-check: VA-192'ye betik/rapor YOK (stale borcu yok); sayılar birincil Fig/Tab'lardan; T276 kayıtlarına dokunulmadı (yalnız bağlandı). Peer kayıtlarına/dosyalarına dokunulmadı.

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-192'ye not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py`; `python -m pytest tests/ -q`; `kontrol.ps1 -Yeni <yeni-nolar>` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı. Peer T296/T-sonrası satırlarla sıra-çakışması kapanışta diskten kontrol edilir.
