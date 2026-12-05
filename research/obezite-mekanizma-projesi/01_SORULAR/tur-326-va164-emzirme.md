# TUR 326: VA-164 — EMZİRME/FORMÜL ZAMAN-SERİSİ + H20 ZAMAN-KAPISI

`#VA-164` `#H20` `#emzirme` `#formül`

**Tarih:** 2026-11-04
**Hedef:** VA-164 — T248 H20-kapanışının açık-kalanı: (a) emzirme süresi/eksklüzivliği + formül-protein-içeriği ülke/zaman-serisi, (b) erken-pencere prospektif kohortlar (doz-yanıt + kardeş-tasarım), (c) H20 popülasyon-atfedilebilir-riski kurulabilirliği. Z1/Z2 zaman-kapısı + GÖS-eşiği turu (tetikleyici adayı sınanmaz).
**Kullanılan operasyonel tanımlar:** Bebek-beslenme-tanımı (tanimlar.md, T248) + aşağıda 1 tur-kapsamlı tanım (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. H-kartı YOK (çerçeve-sorusu; envanter değişmez). Peer dosya/kayıtlarına dokunulmayacak. T248 omurga kayıtları yeniden okunmaz.
**İlgili iddialar:** T248 bloğu + Ç-38 · yeni 1279+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIM (okuma öncesi)

### Eksklüzivite-sınıfı
- **Operasyonel tanım:** Herhangi-emzirme (ever) / eksklüzif-≥Xay (X belirtilir) / süre-bandı (0–3/4–6/>6ay); formül-protein = g/L veya g/100kcal dönem-ortalaması.
- **Ölçüm:** Sınıf + süre-eşiği + formül-protein-birimi; "eksklüzif" etiketi tanımsızsa hüküm kısmi-etiketli olur.
- **Hüküm kuralı:** Eksklüzivite-sınıfı belirtilmeden doz-hükmü kurulmaz; formül-trendi ölçülmediyse `olası/veri yok` tavanında kalır.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Eksklüzif-emzirme-oranı 1980s→2000s artar · güven: orta (%50) · doğrulama ölçütü: ulusal-beslenme-anketi seri Fig/Tab hücresi
### Ö2 — Artış obezite-kırılmasını ÖNCELER · güven: orta-düşük (%40) · doğrulama ölçütü: kırılma-yılı vs emzirme-dönüm-noktası
### Ö3 — Formül-protein-trendi veri-yokluğunda kapanmaz · güven: orta-yüksek (%60) · doğrulama ölçütü: kompozisyon-serisi yokluğu (kayıtlı arama-sonucu)
### Ö4 — Aleyhte BULUNACAK: ayarlı-kohort-null VEYA kardeş-sönümlü · güven: orta-yüksek (%60) · doğrulama ölçütü: K5a/K5b ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Sosyoekonomik-karıştırma tavanı bireysel-atfı öldürür · güven: orta-yüksek (%60) · doğrulama ölçütü: kardeş/SES-kovaryat-tasarımı + D3z-tavanı notu
### En çok yanlış çıkmasını beklediğim: Ö2 — emzirme-artışı kırılmayı izleyebilir (halk-sağlığı-kampanya karıştırıcısı).
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Ulusal emzirme-serisi flat/azalan çıkarsa veya kardeş-ayarlı-kohort null verirse → "emzirme-koruyuculuğu-sürücüsü" ÖLÜR (H20 zaman-koluna daralır). Tersi (önden-artış + doz-yanıtlı-prospektif-kardeş-sağkalan): zaman-kapısı açılır.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(breastfeeding OR "breast feeding") AND TITLE_ABS:(rate OR trend OR secular OR duration) AND TITLE_ABS:(national OR population)` | — | — |
| L2 | `TITLE_ABS:(breastfeeding OR "infant formula" OR "formula protein") AND TITLE_ABS:(obesity OR BMI OR overweight) AND TITLE_ABS:(child*) AND TITLE_ABS:(prospective OR cohort OR sibling)` | — | — |
| K5a | `TITLE_ABS:(breastfeeding OR "breast feeding") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association" OR sibling)` | — | — |
| K5b | `TITLE_ABS:(breastfeeding OR "infant formula") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(confounding OR socioeconomic OR "maternal education")` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T248 omurgası yeniden okunmaz.

### 2.2 Emzirme-oran zaman-serisi (L1)
- **Han 2026 Kore (PMID 41810206, D9/E4, n=4080, 2007–22):** 8.53→4.64ay, 2015-kırılması (APC −%8.44); LBW monoton-düşüş; EBF yıllık-seri YOK (1279).
- **Boccolini 2017 Brezilya (PMID 29166437, D9/E4, 1986–2013):** EBF<6ay 2.9→36.6 (2006-plato); BF2y ~25→31.8 (yükselen-tek) (1279).
- **Kristiansen 2024 Norveç (PMID 37822223, D9/E4, 1998–2019):** 6.ay %77→%80→%77 plato; 12.ay %41→%51 artış; EBF-serisi YOK (1279).
- Kayıtlar: `va164-2026-han-kore-sure.md` · `va164-2017-boccolini-brezilya-gosterge.md` · `va164-2024-kristiansen-norvec-spedkost.md`.

### 2.3 Prospektif emzirme→adiposite (L2)
- **PROBIT 2013 (PMID 23483175, D1/E1, n=13.9k küme-RCT):** ITT BMI +0.19 ns; FMI +0.12 ns; overweight/obez OR 1.18; obez OR 1.17 ns; IGF-I null; gözlemsel TERS-yön (1280).
- **Colen 2014 (PMID 24698713, sibling-FE, n=8.2k/7.3k):** −0.413*** → −0.141 ns (%66 atenüasyon); süre-işareti DÖNDÜ (1280).
- **Vad 2025 (PMID 40072959, D-kohort/E1, n=319, SES'siz):** eğim ~0 (p=.70/.92); OR 1.46 ns (1280).
- Kayıtlar: `va164-2013-martin-probit-adiposite.md` · `va164-2014-colen-kardes-null.md` · `va164-2025-vad-isvec-doz-null.md`.

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a-null (3 kayıt):** Evenhouse 2005 (PMID 16336548, 2734 sibling): −0.41 → +0.40 TERSİ; OR 0.79→1.32 TERS-anlamlı. Brion 2011 (PMID 21349903, ALSPAC vs Pelotas): −0.16 vs +0.14, P-het 0.009; RII 4.21 vs 1.15. Huus 2008 (PMID 18844983, GERÇEK-eksklüziv): crude 1.44 → ayarlı 1.22 ns (1281).
- **K5b-SES (3 kayıt):** Brion-yönü (RII-gradients + ters-gradyan). Evenhouse-yönü (yazar-hükmü + PVT-sağkalımı). Dewey 2021 NESR (PMID 34224561): 6 sibling + 1 RCT; ever/never "moderate" AMA rezidüel-reddedilemez; doz-kanıtı YETERSİZ (1282).
- **Falsifikatör hükmü:** ÜRETİLDİ — Kore-düşüşü + PROBIT-null + sibling-tersi + Huus-null + SES-gradients. "Emzirme-koruyuculuğu-sürücüsü" ÖLDÜ. Killer-tersi BULUNAMADI (1283).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (artış) | ⚠️ **KISMEN** | Brezilya/Norveç artar; Kore 2015-sonrası DÜŞER; EBF-serisi çoğunlukla YOK |
| Ö2 (önceler) | ❌ **TEST-EDİLEMEDİ** | Kırılma-karşılaştırması hiçbir seride yok; Kore-dönümü ters-yönlü sinyal |
| Ö3 (formül-protein kapanır) | ✅ **TUTTU** | Üç seride de kompozisyon ölçülmedi |
| Ö4 (aleyhte bulunacak) | ✅ **TUTTU** | PROBIT-null + sibling-tersi + heterojenite + eksklüziv-null |
| Ö5 (SES-tavanı) | ✅ **TUTTU** | Colen-%66 + Brion-RII + Dewey-rezidüel |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korkum gerçekleşti — pencere-uyumsuzluğu, dönüm ters-yönlü |
| Kendi hatam | — | Bu turda plan-PMID hatası yok; K5a/K5b Brion+Evenhouse yakınsaması tek-künye ile kapatıldı (çift-sayım yok); sıra-disiplini korundu (disk max 1278 → 1279+) |

## 4. YENİ İDDİALAR (1279-1283; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1279 | Seri karışık + EBF-boşluğu (Han/Boccolini/Kristiansen) | D9/E4 | korele | kanıtlı |
| 1280 | RCT-null + sibling-sönümü (PROBIT/Colen/Vad) | D1+D3/E1 | korele | kanıtlı |
| 1281 | İşaret-tersi + heterojenite + eksklüziv-null (K5a) | D3-D4/E1 | korele (aleyhte) | kanıtlı |
| 1282 | SES-gradients + derleme-tavanı (K5b) | D3-D4/E1 | korele (aleyhte) | kanıtlı |
| 1283 | T326 kapanış: sürücü öldü | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-164'e betik/rapor YOK (stale borcu yok); sayılar birincil Fig/Tab'lardan; T248 omurgasına dokunulmadı (yalnız bağlandı). Peer kayıtlarına/dosyalarına dokunulmadı. NOT: K5a/K5b Brion+Evenhouse kayıtları AYNI makalelerin iki açısıdır — ledger'da PMID-başına tek künye (1281/1282), tur §2'de çift-açı notu.

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-164'e not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py`; `python -m pytest tests/ -q`; `kontrol.ps1 -Yeni <yeni-nolar>` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı. Tur-sayısı T326; defter-sıra-çakışması kapanışta diskten kontrol edilir.
