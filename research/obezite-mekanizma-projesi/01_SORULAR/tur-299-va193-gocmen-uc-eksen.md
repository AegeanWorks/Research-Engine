# TUR 299: VA-193 — GÖÇMEN KUŞAK×VARIŞ-YAŞI×SÜRE ÜÇ-EKSEN AYRIMI

`#VA-193` `#S00.10` `#göçmen` `#üç-eksen`

**Tarih:** 2026-11-04
**Hedef:** VA-193 — S00.10 kısmi-cevabının sınırı: kuşak×varış-yaşı×kalış-süresi üç-ekseni-aynı-anda-ayrıştıran prospektif ÖLÇÜMLÜ göçmen kohortu; gönderen-ülke-ayarlı; seçim-düzeltmeli; ergen/genç-aşırı-örneklemli.
**Kullanılan operasyonel tanımlar:** Göçmen + Göçte-obezite-geçiş-hızı (tanimlar.md, T277) + aşağıda 1 tur-kapsamlı tanım (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. H-kartı YOK (çerçeve-sorusu; envanter değişmez). Peer S01.16 dosya/kayıtlarına dokunulmayacak. T277–T279 omurga kayıtları yeniden okunmaz (yalnızca bağlanır).
**İlgili iddialar:** T277 bloğu 1115–1118 + T279 1125–1127 · Ç-67 · yeni 1205+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIM (okuma öncesi)

### Üç-eksen ayrıştırması
- **Operasyonel tanım:** Aynı kohortta kuşak (G1/G2) × varış-yaşı bandı (0–4/5–14/≥15) × kalış-süresi eğrisi (0–4/5–14/≥15 yıl) ile ölçümlü-BMI karşılaştırması.
- **Ölçüm:** Kuşak-farkı Δkg/m² + süre-eğim/yıl + varış-yaşı-etkileşimi; üçü de ölçülmüş antropometriyle (öz-bildirimse D3z-tavanı).
- **Hüküm kuralı:** Üç eksenden biri eksikse hüküm kısmi-etiketli olur ("iki-eksen-sınırlı"); ham kuşak-farkı hız-hükmü kurmaz (kesitsel-hız tuzağı).

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Kuşak-gradyanı ölçümlü kohortlarda da pozitif çıkar (G2>G1, yetişkin) · güven: orta (%55) · doğrulama ölçütü: ölçümlü-BMI kuşak-farkı Fig/Tab hücresi
### Ö2 — Varış-yaşı×süre etkileşimi hız-diverjansını açıklar (erken-varış+hızlı-alım) · güven: orta (%50) · doğrulama ölçütü: etkileşim-katsayısı + %95 CI
### Ö3 — Seçim-düzeltmeli tasarımlar gradyanı küçültür ama silmez · güven: orta (%50) · doğrulama ölçütü: düzeltmeli vs ham tahmin yan-yana Fig/Tab
### Ö4 — Aleyhte BULUNACAK: yakınsama-gösteren boyuna kohort VEYA seçim-açıklamalı-null · güven: orta-yüksek (%60) · doğrulama ölçütü: K5a/K5b ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Üç-ekseni-aynı-anda-ayrıştıran tasarım YOK çıkar · güven: orta (%55) · doğrulama ölçütü: en-iyi-tasarımın eksen-kapsama tablosu (boş-hücreli)
### En çok yanlış çıkmasını beklediğim: Ö5 — HILDA/PERP-tipi paneller iki-ekseni zaten ayırıyor olabilir; üçlü-yokluk iddiam güçlü olabilir.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Varış-yaşı-tabakalı ölçümlü kohortta süre-etkisi sıfır + seçim-düzeltmesi gradyanı silerse → "doğrudan-çevresel-hız" ÖLÜR (gelişimsel/seçim hesabı kalır; VA-193 seçim-koluna daralır). Tersi: tabakalı-süre-pozitifi → hız kolda yaşar.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(immigrant OR migrant) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(generation OR duration OR "age at arrival")` | — | — |
| L2 | `TITLE_ABS:(acculturation OR "length of stay") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(longitudinal OR cohort)` | — | — |
| K5a | `TITLE_ABS:(immigrant OR migrant) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(selection OR "healthy migrant" OR salmon OR convergence)` | — | — |
| K5b | `TITLE_ABS:(immigrant OR migrant) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no difference" OR "no association" OR reverse)` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T277–T279 omurgası (Buttenheim 2013/Gong 2019/Ullmann 2013/Bates 2008/Wang 2020/Horlyck 2021) yeniden okunmaz.

### 2.2 Kuşak×varış×süre (L1+L2)
- **Creighton 2012 (PMID 22575698, D3/E1, n=1610, ölçümlü):** G1>15y OR 1.75**, G2 2.07*** (G1≤15 ref); Model 2'de G2 2.50 > G3+ 2.19 — G2-ZİRVE, monoton-değil; akültürasyon+SES+diyet OR'ları küçültmedi. Varış-yaşı YOK; CI raporlanmamış (1207).
- **Frisco 2016 (PMID 27873221, D3/E1, N=10.547, ölçümlü):** erkek G1 1.905/G2 2.078/G3+ 1.498; kız G1 ns. Eksen kuşak×cinsiyet×yaş; süre/varış YOK. Erkek-G2 Creighton'la sayısal-örtüşür (1207).
- **Park 2008 (PMID 18394171, D3/E1, n=13.011, klinik-ölçümlü):** yabancı-doğum β −1.09 [−1.37,−0.81]; Hispanik süre −2.21→−0.88, trend −0.54 p<.0001; Asyalı ns. Kuşak/varış YOK (1208).
- **Lee Vietnam 2026 (PMID 29372158, D3/E1 prospektif, n=1066, ölçümlü):** ayarlı süre-hızı β +0.088 p<.05; ASSIS→hız ns; varış-yaşı ayarlı ns. Seçim-düzeltmesi YOK (homojen-tasarım) (1208).
- **Isasi HCHS (PMID 25893114, D3/E1, n=16.266, ölçümlü):** ≥20y ekstrem 2.12 [1.59–2.83]; varış<14y 1.5/2.2. Kesitsel → pace-illüzyonu etiketi (1208).
- **Setia 12y-boyuna (PMID 19642002, D3z/E1, n≈5.5k):** ortak-eğim +0.09/yıl; beyaz-olmayan fark sabit (yakınsama YOK); göçmen-alt-model süre ayarlı-ns (+0.03 [−0.01,0.06]) (1208).
- Kayıtlar: `va193-2012-creighton-sure-kusak.md` · `va193-2016-frisco-kusak-cinsiyet-yas.md` · `va193-2008-park-sure-bant.md` · `va193-2018-lee-vietnam-kohort.md` · `va193-2015-isasi-hchs-pozlanma.md` · `va193-2009-setia-kanada-yakinsama.md`.

### 2.3 Seçim-düzeltme kolu (L2-seçim)
- En güçlü seçim-muamelesi Riosmena'da (K5a) — L2 dizisinde Heckman/kardeş-kuzen YOK (L2 ajanının kritik negatif bulgusu); en yakın: Setia süre-ayarlı-alt-model + Lee homojen-tasarım. Gönderen-ülke-ayarlı tahmin için yeni kayıt açılmadı (PERU-MIGRANT omurga kaydı bu ayağı tutar).

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a-seçim (3 kayıt):** Park-tersinimi 2009 (PMID 19811864, D3z/E1): kohort-gap 8.2→14.3pp DIVERGENS (Year×Nativity −0.1897 p<.045); kesitsel-süre-gradyanı ters-işarete döner. Riosmena 2013 (PMID 23192395, D3z/E1): obezite-süre 4 kademede ns (10–14y 0.45† referans-ALTINDA); birleşik-örneklemde sinyaller yarıya iner; seçim boyda belgeli, obezitede null. Ro 2014 (PMID 25462612, TASLAK-paywall): değişen-seçim hipotezi, iddia yok.
- **K5b-null (3 kayıt):** daCosta 2017 (PMID 28407797, D2z/E1, N=31.685): ayarlı OR 1.004 ns (ham ters-yön); süre non-monoton + kompozisyon-kayması. Méjean 2007 (PMID 17894855, D2/E1, ÖLÇÜMLÜ, 23y): −17pp (p=.007), ayarlı 1.07 ns. Isasi-SASH-null (aynı PMID 25893114, D2): SASH ≈1.0 ns, overweight 0.98 ns; AMA varış<14y bacağı DESTEKLER (dürüst sınır).
- **Falsifikatör hükmü:** tam-form ÜRETİLEMEDİ — "süre-sıfır + seçim-siler" bir-arada yok (Riosmena: süre-ns + seçim-null, yani ikisi de yok; Park-tersinimi: pace-kanıt-tipi çöker, kohort-diverjansı pace-lehine değil). "Doğrudan-çevresel-hız" ÖLMEDİ, DARALDI: kesitsel-süre-kanıtı geçersiz, boylamsal-hız küçük-ölçümlüde var, seçim obezitede ne şişirir ne açıklar. Killer durur: varış-yaşı-tabakalı ölçümlü üç-eksen kohortu (1211).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (kuşak-gradyanı ölçümlüde pozitif) | ✅ **TUTTU** | Creighton/Frisco/Park/Isasi; AMA monoton-değil (G2-zirve iki örneklemde) |
| Ö2 (varış×süre etkileşimi) | ⚠️ **KISMEN** | Wang-omurga + Lee-hız + Isasi-varış<14y; üç-ekseni-aynı-anda YOK |
| Ö3 (seçim küçültür-silmez) | ✅ **TUTTU** | Riosmena yarıya-inme (komorbiditelerde); obezite-özelinde seçim-null + pace-null |
| Ö4 (aleyhte bulunacak) | ✅ **TUTTU** | Kohort-tersinimi + binational-null + gösterge-null + 23y-tersi + SASH-boşluğu |
| Ö5 (üç-ekseni-ayrıştıran YOK) | ✅ **TUTTU** | 6 kayıtta üçlü-yok; varış-bandu hiçbir ölçümlü çalışmada yok |
| En çok yanlış çıkmasını beklediğim | Ö5 | Korkum gerçekleşmedi — üçlü gerçekten yok |
| Kendi hatam | — | Bu turda plan-PMID hatası yok (12/12 batch-doğrulandı); T297'deki sıra-disiplini korundu (disk max 1206 → 1207+) |

## 4. YENİ İDDİALAR (1207-1211; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1207 | G2-zirve (Creighton+Frisco, monoton-değil) | D3/E1 | korele | kanıtlı |
| 1208 | Maruziyet-kolu karışık (Park/Lee/Isasi/Setia) | D3+D3z/E1 | korele | kanıtlı (karışık) |
| 1209 | Riosmena binational (süre-ns + yarıya-inme) | D3z/E1 | korele (aleyhte) | kanıtlı |
| 1210 | K5b nulllar (1.004 + −17pp/23y + SASH-boşluğu) | D2+D2z/E1 | korele (aleyhte) | kanıtlı (karışık) |
| 1211 | T299 kapanış: hız daralarak yaşar | D9 | contributory | olası/veri yok (kapanış) |

Stale-check: VA-193'e betik/rapor YOK (stale borcu yok); sayılar birincil Fig/Tab'lardan; T277–T279 omurgasına dokunulmadı (yalnız bağlandı). Peer kayıtlarına/dosyalarına dokunulmadı (s01-16-*-T298 ayrık).

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-193'e not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py`; `python -m pytest tests/ -q`; `kontrol.ps1 -Yeni <yeni-nolar>` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı. Tur-sayısı T299 (peer T298 önekiyle çarpışmaz); defter-sıra-çakışması kapanışta diskten kontrol edilir.
