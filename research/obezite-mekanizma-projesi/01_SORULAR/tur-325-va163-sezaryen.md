# TUR 325: VA-163 — SEZARYEN ZAMAN-SERİSİ + H19 ZAMAN-KAPISI

`#VA-163` `#H19` `#sezaryen` `#doğum-şekli`

**Tarih:** 2026-11-04
**Hedef:** VA-163 — T247 H19-kapanışının açık-kalanı: (a) sezaryen oranı ülke/zaman-serisi (elektif/nonelektif ayrımıyla), (b) erken-pencere prospektif kohortlar (doz-yanıt + endikasyon-ayarlı), (c) H19 popülasyon-atfedilebilir-riski kurulabilirliği. Z1/Z2 zaman-kapısı turu (tetikleyici adayı sınanmaz).
**Kullanılan operasyonel tanımlar:** Doğum-şekli-tanımı (tanimlar.md, T247) + aşağıda 1 tur-kapsamlı tanım (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. H-kartı YOK (çerçeve-sorusu; envanter değişmez). Peer dosya/kayıtlarına dokunulmayacak (S01.2/S01.3 T311-T313 hattı). T247 omurga kayıtları yeniden okunmaz.
**İlgili iddialar:** T247 bloğu + Ç-37 · yeni 1268+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIM (okuma öncesi)

### Elektif-eşik
- **Operasyonel tanım:** Maternal-istek/planlı-sezaryen (endikasyonsuz) vs tıbbi-endikasyonlu (acil/planlı-tıbbi); kayıt-sisteminin kendi kesimi aynen alınır, sistemler-arası eşitleme yapılmaz.
- **Ölçüm:** Toplam-sezaryen-% + (varsa) elektif-pay-%; ayrım yoksa hüküm kısmi-etiketli olur ("elektif-bilinmiyor").
- **Hüküm kuralı:** Elektif-tanımı belirtilmeden elektif-hükmü kurulmaz; Robson-grup-vekil ancak eşik-belgeli kullanılır.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Sezaryen-oranı 1980s→2000s artar (yüksek, %65) · doğrulama ölçütü: ulusal-doğum-kaydı serisi Fig/Tab hücresi
### Ö2 — Artış obezite-kırılmasını ÖNCELER · güven: orta-düşük (%40) · doğrulama ölçütü: kırılma-yılı vs sezaryen-dönüm-noktası
### Ö3 — Elektif/nonelektif ayrımı veri-yokluğunda kapanmaz · güven: orta-yüksek (%60) · doğrulama ölçütü: ayrım-içeren-seri yokluğu (kayıtlı arama-sonucu)
### Ö4 — Aleyhte BULUNACAK: ayarlı-kohort-null VEYA endikasyon-açıklamalı · güven: orta-yüksek (%60) · doğrulama ölçütü: K5a/K5b ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Endikasyon-karışması (maternal-obezite→sezaryen) tavanı bireysel-atfı öldürür · güven: orta-yüksek (%60) · doğrulama ölçütü: kardeş/endikasyon-kovaryatlı-tasarım + D3z-tavanı notu
### En çok yanlış çıkmasını beklediğim: Ö2 — sezaryen-artışı kırılmayı izleyebilir (obstetrik-pratik + maternal-yaş kayması karıştırıcısı).
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Ulusal sezaryen-serisi flat çıkarsa veya endikasyon-ayarlı-kohort null verirse → "sezaryen-sürücüsü" ÖLÜR (H19 zaman-koluna daralır). Tersi (önden-artış + doz-yanıtlı-prospektif): zaman-kapısı açılır.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(cesarean OR caesarean OR "c-section") AND TITLE_ABS:(rate OR trend OR secular) AND TITLE_ABS:(national OR population)` | — | — |
| L2 | `TITLE_ABS:(cesarean OR caesarean) AND TITLE_ABS:(obesity OR BMI OR overweight) AND TITLE_ABS:(child* OR offspring) AND TITLE_ABS:(prospective OR cohort OR longitudinal)` | — | — |
| K5a | `TITLE_ABS:(cesarean OR caesarean) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association" OR sibling)` | — | — |
| K5b | `TITLE_ABS:(cesarean OR caesarean) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(indication OR confounding OR "maternal obesity")` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T247 omurgası yeniden okunmaz.

### 2.2 Sezaryen-oran zaman-serisi (L1)
- **Pires 2025 Brezilya (PMID 40862440, D0/E-dışı, SINASC 25.5M, 2014–22):** %57 → 2016-dipi → re-rise (APC −%1.3 → +%0.80); R5 ≈1/3 katkı; R2/R4 artışı; elektif TANIMSIZ (R2/R4 birleşik) (1274).
- **Shtainmetz 2025 İsrail (PMID 41184971, D0/E-dışı, 1.06M, 2014–23):** %17.8 → %19.0 plato; keskin-joinpoint YOK; R5 %63.4; G2 %3–4 üst-sınır (1274).
- **Lamadrid 2025 Meksika (PMID 41310927, D0/E-dışı, örneklem 27k, 2010–23):** %45 → >%55, dönüm 2015; endikasyon YOK (1274).
- Kayıtlar: `va163-2025-pires-brezilya-robson.md` · `va163-2025-shtainmetz-israil-robson.md` · `va163-2025-lamadrid-meksika-sezaryen.md`.

### 2.3 Prospektif sezaryen→adiposite (L2)
- **Yuan 2016 (PMID 27599167, D4/E1, n=22.1k + 12.9k sibling):** aRR 1.15; düşük-risk 1.30; VBAC 0.69; kardeş-içi OR 1.64 (9–18y; 19–28y null). Elektif/acil YOK (1275).
- **Ahlqvist 2019 (PMID 31809506, D4/E1, n=97.3k + 3.3k FE):** elektif 1.02 + acil 0.96 İKİSİ null; kardeş-FE null (1275).
- **Hawkins (PMID 30883194, D4/E1, N=55k + 1k FE):** between +0.08 → FE −0.03 null; obezite 1.26→1.23 ns; maternal-BMI YOK (1275).
- Kayıtlar: `va163-2016-yuan-sezaryen-kardes.md` · `va163-2019-ahlqvist-sezaryen-elektif.md` · `va163-2019-hawkins-sezaryen-kardes.md`.

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a-null (3 kayıt):** Rifas-Shiman 2018 (PMID 29889944, 16.1k sibling): within +0.04 null vs between +0.13 — Yuan-aynı-havuz-çürütme. Masukume 2019 (PMID 30878984, n=1305): prelabour 5y 1.37 null + BF% null. Minguez 2021 (PMID 34623410, n=975 DXA): TÜM-metrikler maternal-BMI ile NULL (1276).
- **K5b-endikasyon (3 kayıt):** Kawakita (PMID 27210064, n=143k): obez-gebede FTP/CPD + makrozomi doz-yanıtlı. Rifas-Shiman-yönü (aynı PMID): within-null/between-pozitif. Masukume MCS (PMID 31665164, n=18.1k): planlı +0.00 TAM-SIFIR; ham maternal-BMI ile buharlaşıyor (1277).
- **Falsifikatör hükmü:** ÜRETİLDİ (her iki kolu da) — seri-flat-değil-ama-elektif-boş + dönümler kırılma-sonrası; doz-merdivenleri sibling-sabit-etkide + DXA'da sönüyor. "Sezaryen-sürücüsü" ÖLDÜ. Killer-tersi BULUNAMADI (1278).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (artış) | ✅ **TUTTU** | Meksika +/ Brezilya-segment + İsrail-yumuşak (elektif-boşluklu) |
| Ö2 (önceler) | ❌ **YANLIŞ** | Seriler 2010s; kırılma-öncesi veri yok; dönümler kırılma-sonrası |
| Ö3 (elektif kapanmaz) | ✅ **TUTTU** | Üçünde de elektif-pay hesaplanamaz |
| Ö4 (aleyhte bulunacak) | ✅ **TUTTU** | Sibling-null + prelabour-null + DXA-sönümü + tam-sıfır |
| Ö5 (endikasyon-tavanı) | ✅ **TUTTU** | Kawakita doz-yanıt + Minguez tek-kovaryat-öldürme + MCS tam-sıfır |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korkum gerçekleşti — pencere-uyumsuzluğu, dönüm kırılma-sonrası |
| Kendi hatam | — | Bu turda plan-PMID hatası yok; K5a/K5b Rifas-Shiman-yakınsaması tek-künye ile kapatıldı (çift-sayım yok); sıra-disiplini korundu (disk max 1273 → 1274+) |

## 4. YENİ İDDİALAR (1274-1278; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1274 | Üç seri artışlı ama elektif-boş + geç-dönüm | D0/E-dışı | korele | kanıtlı |
| 1275 | Kohort üçlüsü 1-pozitif/2-null | D4/E1 | korele (karışık) | kanıtlı |
| 1276 | K5a aile-null + prelabour-null + DXA-null | D4/E1 | korele (aleyhte) | kanıtlı |
| 1277 | K5b obstrüktif-seçilim + tam-sıfır | D4/E1 | korele (aleyhte) | kanıtlı |
| 1278 | T325 kapanış: sezaryen-sürücüsü öldü | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-163'e betik/rapor YOK (stale borcu yok); sayılar birincil Fig/Tab'lardan; T247 omurgasına dokunulmadı (yalnız bağlandı). Peer kayıtlarına/dosyalarına dokunulmadı (T311-T324 hattı + 1268-1273 ayrık). NOT: K5a/K5b Rifas-Shiman kayıtları (va163-k5a-2018 + va163-k5b-2018) AYNI makalenin iki açısıdır — ledger'da tek PMID künyesi (1247'de değil, 1276/1277'de), tur §2'de çift-açı notu; Ç-çift-sayımı yok.

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-163'e not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py`; `python -m pytest tests/ -q`; `kontrol.ps1 -Yeni <yeni-nolar>` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı. Tur-sayısı T325 (T314 peer-S01.4 öneğiyle çarpışmamak için taşındı; T313/T311 peer); defter-sıra-çakışması kapanışta diskten kontrol edilir.
