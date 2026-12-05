# TUR 327: VA-165 — MATERNAL-OBEZİTE/GDM ZAMAN-SERİSİ + H21 ZAMAN-KAPISI

`#VA-165` `#H21` `#maternal-obezite` `#GDM`

**Tarih:** 2026-11-04
**Hedef:** VA-165 — T249 H21-kapanışının açık-kalanı: (a) maternal pre-pregnancy obezite/GDM prevalans-serileri (ülke/zaman, kriter-dönemi-tabakalı), (b) erken-pencere prospektif kohortlar (doz-yanıt + sibling/MR), (c) H21 popülasyon-atfedilebilir-riski kurulabilirliği (genetik-karıştırma-ayarlı). Z1/Z2 zaman-kapısı turu (tetikleyici adayı sınanmaz).
**Kullanılan operasyonel tanımlar:** Maternal-obezite-tanımı (tanimlar.md, T249) + aşağıda 1 tur-kapsamlı tanım (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. H-kartı YOK (çerçeve-sorusu; envanter değişmez). Peer dosya/kayıtlarına dokunulmayacak. T249 omurga kayıtları yeniden okunmaz.
**İlgili iddialar:** T249 bloğu + Ç-39 · yeni 1284+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIM (okuma öncesi)

### Genetik-ayar-kademesi
- **Operasyonel tanım:** Maternal-maruziyet→yavru-adiposite tahmininin kovaryat derinliği: kademe-0 ham → kademe-1 maternal-BMI-ayarlı → kademe-2 +SES → kademe-3 +sibling/MR (VA-192'deki maternal-ayar-kademesiyle aynı merdiven).
- **Ölçüm:** Her tahmin kademesiyle raporlanır; ham→kardeş atlaması yasaktır (ara-kademe kaydı zorunlu).
- **Hüküm kuralı:** Kademe belirtilmeden "ayarlı" hükmü kurulmaz; paternal-negatif-kontrol varsa kademeye eklenir.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Maternal pre-pregnancy obezite 1980s→2000s artar · güven: orta-yüksek (%65) · doğrulama ölçütü: ulusal doğum-kaydı serisi Fig/Tab hücresi
### Ö2 — Artış obezite-kırılmasını ÖNCELER · güven: orta-düşük (%40) · doğrulama ölçütü: kırılma-yılı vs maternal-dönüm-noktası
### Ö3 — Atfedilebilir-risk genetik-ayarlamayla kurulabilir · güven: orta-düşük (%35) · doğrulama ölçütü: sibling/MR + maruziyet-dağılımı ikilisinin varlığı
### Ö4 — Aleyhte BULUNACAK: ayarlı-kohort-null VEYA sibling/MR-sönümlü · güven: orta-yüksek (%60) · doğrulama ölçütü: K5a/K5b ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Genetik-karıştırma tavanı bireysel-atfı öldürür · güven: orta-yüksek (%60) · doğrulama ölçütü: sibling/MR-kovaryat-merdiveni + D3z-tavanı notu
### En çok yanlış çıkmasını beklediğim: Ö2 — maternal-artış kırılmayı izleyebilir (bakım-erişim + maternal-yaş kayması karıştırıcısı).
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Ulusal maternal-obezite serisi flat çıkarsa veya genetik-ayarlı-kohort null verirse → "maternal-sürücü" ÖLÜR (H21 zaman-koluna daralır). Tersi (önden-artış + doz-yanıtlı-prospektif-sibling/MR-sağkalan): zaman-kapısı açılır.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(maternal OR prepregnancy OR pre-pregnancy) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(trend OR prevalence OR secular) AND TITLE_ABS:(national OR population)` | — | — |
| L2 | `TITLE_ABS:("maternal obesity" OR "pre-pregnancy BMI" OR GDM OR "gestational diabetes") AND TITLE_ABS:(offspring) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(sibling OR "Mendelian" OR prospective)` | — | — |
| K5a | `TITLE_ABS:("maternal obesity" OR "pre-pregnancy BMI") AND TITLE_ABS:(offspring) AND TITLE_ABS:(null OR "no association" OR sibling)` | — | — |
| K5b | `TITLE_ABS:("maternal obesity" OR GDM) AND TITLE_ABS:(offspring) AND TITLE_ABS:(genetic OR confounding OR "paternal")` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T249 omurgası yeniden okunmaz.

### 2.2 Maternal-obezite/GDM zaman-serisi (L1)
- **McLaughlin PRAMS 2025 (PMID 40609091, D3z/E1, n=225k, 2016–22):** obezite %22.4→%28.4 monoton (+6.0); danışmanlık 2019-zirve/2021-çukur/2022-rebound (COVID-bakım, metabolik değil) (1279).
- **Seghieri Toskana 2026 (PMID 42513525, D3z/E1, n=266k, 2010–21):** GDM %8.23→%14.43 AMA 2012-dip→2013-basamak (IADPSG-kırılması); obezite %6.17→%8.31; GDM→makrozomi TERS (PR 0.854) (1279).
- **Thomsen Faroe 2026 (PMID 41668054, D3/E1, n=1.7k, 2021–23):** GDM %5.5 trend-YOK (p=.50); WHO-eşiğinde %12.1 (2.2×); LGA BMI-ayarında söner (non-GDM-obezde OR 2.40) (1279).
- Kayıtlar: `va165-2025-mclaughlin-prams-prepregnancy.md` · `va165-2026-seghieri-toskana-gdm.md` · `va165-2026-thomsen-faroe-gdm.md`.

### 2.3 Prospektif maternal→yavru (L2)
- **Bond MoBa 2026 (PMID 42335027, D4/E1, n=85.9k + MCoTS 51k):** maternal≈paternal (2–5y yakınsama); MCoTS genetik-pay %79/%94; doğum-ağırlığı genetikle açıklanmıyor (~0) — intrauterin-sinyal DOĞUMDA var, BMI'a taşınmaz (1280).
- **Nguyen MR 2026 (PMID 42116159, D5/E1, 26.3k çift + UKB 3.9k):** GDM→8–10y BMI +0.03 ns; gest-HT/preeklampsi null; pleiotropi-baskın (1281).
- **Maslin 2024 (PMID 38872055, D3/E1, n=33.2k):** interpregnancy null (1.11/1.01/1.13); kardeş-obez 7.20, LGA 2.13, maternal-obez 1.33 (1282).
- Kayıtlar: `va165-2026-bond-moba-ebeveyn-bmi.md` · `va165-2026-nguyen-mr-gdm-cocuk-bmi.md` · `va165-2024-maslin-interpregnancy-2yas.md`.

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a-taslak (3 kayıt, HÜKÜMSÜZ — DNS-kesintisi, PMID-tam-metin-teyitsiz):** Fleten-sibling + Davey-Smith-paternal-simetri + Richmond-MR — hedef-makaleler K5b-verifiye-kayıtlarda kapsanıyor (Lawlor/Richmond); Fleten-sibling-null'un verifiye-karşılığı YOK → sibling-tasarım borcu AÇIK (iddia yok, borç-notu).
- **K5b-genetik (3 kayıt, D4/D5):** Lawlor FTO-IV (PMID 18336062): +0.24 → −0.08 null; Fig-3 offspring-allel-gradyanı. Richmond MR (PMID 28118352): +0.22–0.33 → +0.04/−0.03 null. Dieguez HAPO-GRS (PMID 40388117): per-z GRS 2–3.6× maternal-glisemi; insulinogenic GRS-anlamlı vs maternal-null (1282).
- **Falsifikatör hükmü:** İkinci-kol ÜRETİLDİ (MR/sibling-tasarım null'ları); birinci-kol seri-artar-ama-pencere-sınırlı + eşik-bağımlı. "Maternal-sürücü" ÖLDÜ; H21 zaman-koluna daraldı (doğum-ağırlığı-istisnasıyla). Killer-tersi BULUNAMADI (1283).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (artış) | ✅ **TUTTU** | Trendler artar; pencere 2010s+ (T249 NVSS-serisiyle birleşir, tekrar-okunmadı) |
| Ö2 (önceler) | ❌ **TEST-EDİLEMEZ** | Kırılma-karşılaştırması hiçbir seride yok; dönümler bakım-dönemi (2012-kriter/2019/2021-COVID) |
| Ö3 (genetik-ayar kurulabilir) | ⚠️ **KISMEN** | MR+MCoTS+paternal-NC triangülasyonu VAR; sibling-FE maternal-BMI taslak-borçlu |
| Ö4 (aleyhte bulunacak) | ✅ **TUTTU** | MR-null'lar + FTO-sönümü + GRS-baskınlığı + interpregnancy-null |
| Ö5 (genetik-tavan) | ✅ **TUTTU** | %79/%94 + paternal-simetri + PGS-baskınlığı + yazar-hükümleri |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korkum gerçekleşti — pencere-uyumsuzluğu, dönüm bakım-dönemi |
| Kendi hatam | — | Bu turda plan-PMID hatası yok (10/10 batch-doğrulandı; K5a-taslaklar iddia-dışı bırakıldı — kural-tutarlı); sıra-disiplini korundu (disk max 1278 → 1279+) |

## 4. YENİ İDDİALAR (1284-1288; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1284 | Seri artar ama 2010s-pencereli + eşik-bağımlı | D3z-D3/E1 | korele | kanıtlı |
| 1285 | MoBa üçgeni (simetri + %79/%94 + doğum-istisnası) | D4/E1 | korele | kanıtlı |
| 1286 | MR-null ikilisi (GDM + maternal-BMI) | D5/E1 | korele (aleyhte) | kanıtlı |
| 1287 | K5b genetik-açıklama üçlüsü (FTO + GRS + interpregnancy) | D4/E1 | korele (aleyhte) | kanıtlı |
| 1288 | T327 kapanış: maternal-sürücü öldü | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-165'e betik/rapor YOK (stale borcu yok); sayılar birincil Fig/Tab'lardan; T249 omurgasına dokunulmadı (yalnız bağlandı). Peer kayıtlarına/dosyalarına dokunulmadı. NOT: K5a 3 taslak-kayıt (DNS-kesintisi, PMID-teyitsiz) iddia-dışıdır; hedef-makalelerden Lawlor/Richmond K5b-verifiye-kayıtlarda kapsanır; Fleten-sibling-null Fig-borcu olarak VA-165'e not düşüldü.

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-165'e not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py`; `python -m pytest tests/ -q`; `kontrol.ps1 -Yeni <yeni-nolar>` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı. Tur-sayısı T327; defter-sıra-çakışması kapanışta diskten kontrol edilir.
