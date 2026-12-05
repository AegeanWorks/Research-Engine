# TUR 329: VA-160 — H2RA DOZ-KAPISI (FAMOTİDİN/SİMETİDİN KOHORT/RKÇ)

`#VA-160` `#H02` `#H2RA` `#famotidin` `#doz`

**Tarih:** 2026-11-04
**Hedef:** VA-160 — T243 H02-kapanışının açık-kalanı: yetişkin H2RA-kilo ilişkisinin DOZ-ayağı (reçete-sayısı/DDD/süre-eşiği + famotidin/simetidin-ayrımı), endikasyon-ayarlı kohort/RKÇ kanıtı.
**Kullanılan operasyonel tanımlar:** H2RA-maruziyet (tanimlar.md, T243) + aşağıda 1 tur-kapsamlı tanım (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. H-kartı YOK (çerçeve-sorusu; envanter değişmez). Peer dosya/kayıtlarına dokunulmayacak. T243 omurga kayıtları yeniden okunmaz.
**İlgili iddialar:** T243 bloğu + Ç-34 · yeni 1294+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIM (okuma öncesi)

### Doz-birimi (H2RA)
- **Operasyonel tanım:** Kümülatif-maruziyet = reçete-sayısı VEYA DDD-toplamı VEYA kullanım-süresi (eşik: kısa <90g / uzun ≥90g, kohortun kendi kesimi belirtilir); ilaç = famotidin vs simetidin ayrı.
- **Ölçüm:** Birim + eşik + ilaç-adı; üçünden biri belirtilmezse hüküm kısmi-etiketli olur ("doz-bilinmiyor").
- **Hüküm kuralı:** Doz-merdiveni yoksa doz-hükmü kurulmaz; ikili-kullanıcı/evet-hayır tavanı D3z'de kalır.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Doz-yanıtlı H2RA-kilo kohortu YOK çıkar · güven: orta-yüksek (%60) · doğrulama ölçütü: doz-merdivenli Fig/Tab yokluğu (kayıtlı arama-sonucu)
### Ö2 — Mevcut kohortlar null/karışık çıkar · güven: orta (%50) · doğrulama ölçütü: ayarlı-tahmin Fig/Tab hücresi
### Ö3 — Endikasyon-karıştırma (GERD/obezite-örtüşmesi) tavanı bireysel-atfı öldürür · güven: orta-yüksek (%60) · doğrulama ölçütü: endikasyon-tabakalı tahmin + D3z-tavanı notu
### Ö4 — Aleyhte BULUNACAK: doz-pozitif kohort VEYA RCT-sinyali · güven: orta-düşük (%35) · doğrulama ölçütü: K5a/K5b ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Famotidin/simetidin ayrımı veri-yokluğunda kapanmaz · güven: orta-yüksek (%60) · doğrulama ölçütü: ilaç-ayrımlı tahmin yokluğu (kayıtlı arama-sonucu)
### En çok yanlış çıkmasını beklediğim: Ö1 — süre-kategorili kohort (kısa/uzun-kullanıcı) doz-vekilini kısmen kurabilir.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Doz-ayarlı-kohort null + endikasyon-açıklamalı çıkarsa → "H2RA-sürücüsü" ÖLÜR (H02 doz-koluna daralır). Tersi (doz-yanıtlı-pozitif + RCT-sinyali): kapı açılır.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(famotidine OR cimetidine OR "H2 blocker" OR "H2-receptor antagonist") AND TITLE_ABS:(weight OR BMI OR obesity)` | — | — |
| L2 | `TITLE_ABS:(famotidine OR cimetidine) AND TITLE_ABS:(cohort OR prospective OR randomized)` | — | — |
| K5a | `TITLE_ABS:(famotidine OR cimetidine OR "H2 blocker") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association")` | — | — |
| K5b | `TITLE_ABS:(cimetidine OR famotidine) AND TITLE_ABS:(obesity OR BMI OR weight) AND TITLE_ABS:(indication OR confounding OR GERD)` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T243 omurgası yeniden okunmaz.

### 2.2 H2RA-kilo kohort/RKÇ (L1+L2)
- **L1 DİZİSİ ÇÖKTÜ (2× aynı PDF-hatası):** `TITLE_ABS:(famotidin...) AND TITLE_ABS:(weight...)` dalgası PdfiumError ile iki kez öldü (kurtarma-brifingi aynı dosyaya çarptı); dosya yazılmadı. L2 üçlü-arama bu boşluğu kısmen kapattı (aşağıda).
- **L2 üçlü-tarama (1041→37→5 yayın):** Stoa-Birketvedt 1993 (PMID 8388285): +7.3kg PRO (abstract-only, tarama-PDF metin-katmansız). Rasmussen 1993 (PMID 8388286): −0.2kg null + körleme-bütünlüğü-bozuk. Poyurovsky 2004 (PMID 15163444): famotidin-40mg +0.14kg fark (paywalled). Triyaj-notları: 1998 (PMID 9822940, −5.0 vs −1.3kg, duvarlı) + 2000-42ay (PMID 11208394, paket-tasarım, nedensellik-en-zayıf) (TASLAK — iddia yok).
- Kayıtlar: `va160-1993-stoa-birketvedt-cimetidine-istah.md` · `va160-1993-rasmussen-cimetidine-negatif.md` · `va160-2004-poyurovsky-famotidin-olanzapin.md` (3'ü de TASLAK).

### 2.3 Doz-merdiveni + ilaç-ayrımı (L2-doz)
- Doz-merdivenli kohort BULUNAMADI (tasarım-borcu açık). Famotidin-ayrımlı kilo-sonlanımlı kayıt YOK (Poyurovsky tek famotidin-kolu, null-eğilimli). PPI-negatif-kontrol YOK (Yoshikawa/Lipp/Daniels'ta H2RA-kolu yok — tekrar-raporlanmadı).

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a (1 taslak + kuru-slot):** Abernethy 1984 PK (PMID 6364798): klirens/Vd farksız, r=0.29 — maruziyet-köprüsü kesik (kilo-sonlanımı YOK, Fig-yok). İkinci slot KURU (16 vuruşta yeni kilo-null yok).
- **K5b (2 taslak):** Walan 1985 3-yıllık-sürekli (PMID 2861650): kilo-null (implied, n/sayı-yok). Barak 2002 derleme (PMID 12119661): obezite→GERD 4-mekanizma + IBW-doz-notu (D0, veri-değil).
- **Falsifikatör hükmü:** ATEŞLENEMEDİ (veri-yok) — ne ölüm-kolu ne yaşatma-kolu Fig-düzeyinde kurulamadı. T294-VA-66b kalıbında ERİŞİM-NEGATİF kapanış: VA-160 AÇIK kalır (erişim-borcu: 1993-BMJ-çifti OCR/ILL + Poyurovsky-paywall + Walan-tam-metin).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (doz-kohortu YOK) | ✅ **TUTTU** | Doz-merdivenli kohort bulunamadı (tasarım-borcu) |
| Ö2 (null/karışık) | ⚠️ **DEĞERLENDİRİLEMEDİ** | Fig-düzeyi kohort yok (abstract-seviyede PRO+null+null-eğilim karışık) |
| Ö3 (atfedilebilir kurulamaz) | ✅ **TUTTU** | RR + dağılım ikilisi hiçbir kayıtta yok |
| Ö4 (aleyhte bulunacak) | ⚠️ **KISMEN (taslak-düzey)** | Walan-null + Barak-iskele (Fig-dışı); Fig-düzeyi aleyhte YOK |
| Ö5 (famotidin/simetidin kapanmaz) | ✅ **TUTTU** | Famotidin-ayrımlı kilo-sonlanımlı kayıt yok |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korkum gerçekleşti — literatür Fig-okunabilir değil |
| Kendi hatam | — | L1'e ikinci deneme aynı PDF-hatasına çarptı (ısrar edilmedi — T294 kuralı: erişim-borcu yaz, tekrara gömülme); taslaklar iddia-dışı bırakıldı |

## 4. YENİ İDDİALAR (yok — erişim-negatif tur)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| — | (yok; 6 taslak-kayıt iddia üretmez) | — | — | — |

Stale-check: VA-160'a betik/rapor YOK (stale borcu yok); T243 omurgasına dokunulmadı (yalnız bağlandı). Peer kayıtlarına/dosyalarına dokunulmadı.

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-160'a not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py`; `python -m pytest tests/ -q`; `kontrol.ps1 -Yeni <yeni-nolar>` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı. Tur-sayısı T329; defter-sıra-çakışması kapanışta diskten kontrol edilir.
