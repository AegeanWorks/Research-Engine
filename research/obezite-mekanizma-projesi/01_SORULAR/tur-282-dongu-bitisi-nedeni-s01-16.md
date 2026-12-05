# TUR 282: S01.16 — DÖNGÜLER NEDEN BİTTİ (R1 ELENEMEDİ)

`#s0116` `#dongu` `#R1` `#R3` `#G08` `#G11`

**Tarih:** 2026-11-04
**Hedef:** S01.16: Her döngü neden bitti — kayıp fizyolojik olarak mı durdu (plato, R3), girişim mi bırakıldı (R1)?
**Kullanılan operasyonel tanım:** Döngü = başlangıç→bitiş + tarihler (G11 70→83→94); bitiş-nedeni = plato (alım-sabit ≥2hf durağanlık) vs bırakma (kesinti + alım-yükselişi); R1/R2/R4 ayrımı `02_LITERATUR/tanimlar.md` (T282).
**Kapsam kilidi:** Yeni popülasyon sürücüsü iddia edilmedi (Z1/Z2 uygulanmadı). G08-bant R1-vs-R3 sonlandırma ayrıştırmasıdır.
**İlgili iddialar:** S01.16, G08 (bantlar), G11 (kronoloji), G02 (104→94); yeni 1138–1143, VA-197.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Döngülerin çoğu fizyolojik platoda bitti (R3): alım-sabitken bantta durma ≥1 döngüde belgeli · güven: orta (%55) · doğrulama ölçütü: G11 kronolojisinde süre + bitiş-nedeni eşleşmiş ≥1 plato-kaydı
### Ö2 — Süre-benzerliği R1'i destekler: döngü süreleri benzer → bitiş-ağırlıkları benzer · güven: orta (%50) · doğrulama ölçütü: G11'de süre-bitim korelasyonu veya benzer-süreli döngülerde benzer-bitiş
### Ö3 — İlaç-dönemi ayrıştırır: tirzepatid altında bant-sınırında durma → R3 lehine · güven: orta-yüksek (%65) · doğrulama ölçütü: G02 104→94 seyrinde doz-artışına-rağmen 94-sınırı + alım-kaydı
### Ö4 — Null/aleyhte BULUNACAK: ≥1 döngü açıkça bırakma ile bitti → R1/R2 lehine · güven: orta (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 bırakma-bitimli döngü/çalışma
### Ö5 — Dulloo-kollateral + Hall-mekaniği ile kısmi kapanış + VA · güven: orta (%55) · doğrulama ölçütü: tur sonunda R1-eleme-hükmü + VA kaydı
### En çok yanlış çıkmasını beklediğim: Ö1 (plato-belgesi) — tartılı alım-kayıtları muhtemelen yok; anı-platosu R4'e yenilebilirim.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Tüm sınıflanabilir döngüler bırakma-bitimli çıkarsa (alım-sabit plato YOK) → R3 G08 için ÖLÜR; tersi: alım-sabit ≥1 bant-platosu → tek-başına-R1 ÖLÜR.

---

## 2. LİTERATÜR TARAMASI VE KANITLAR

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Sonuç | Ne bulundu |
|---|---|---|---|
| L1 | `TITLE_ABS:(weight cycl* OR "weight regain" OR "weight loss maintenance") AND TITLE_ABS:(adherence OR lapse OR "behavioral" OR "metabolic adaptation" OR "adaptive thermogenesis")` | **21677** (relevance-kirli; 11 aday ranklandı) | Fothergill izlem + Look-AHEAD-2026 sekonder + NWCR + mHealth-RKÇ + CALERIE-2 + Dulloo-derleme + Hall-2024 |
| L2 | `TITLE_ABS:(tirzepatide OR semaglutide) AND TITLE_ABS:(discontinuation OR withdrawal OR "weight regain" OR "off treatment")` | **570** (8 aday) | SURMOUNT-4 (38078870) + STEP-1-ext + STEP-4 (33755728) + STEP-5 + SELECT |
| L3 | Hedefli künye (Dulloo 1997 + Hall k + Fothergill 420) | 4–6 kayıt | Dulloo 1997 (PMID 9062520, tavanlı) + 420-bağlı |
| K5-ALEHTE | `... AND (lapse OR adherence OR ... ) AND (null OR "no metabolic" OR behavioral)` | **2103** (duyarlılık-tuzağı; 6 aday) | Arroyo 2024 (PMID 38529540, n=74) — en güçlü R1 |
| K5b | `TITLE_ABS:(NWCR OR "weight loss maintainer") AND TITLE_ABS:(regain OR relapse OR "long-term")` | **6** (6/6) | Lillis 5-yıl + Goldstein + Bickel + Hidén + Ross + Panza |

Tam metin: SURMOUNT-4 (PMC10714284) + STEP-4 (tam) + STEP-1-ext (PMC9542252) + NWCR Goldstein (PMC12425467) + Look AHEAD (PMC3904491) + Arroyo (PMC10972539, Fig-hücre borcu) Fig/Tab düzeyinde. Dulloo 1997 ödeme-duvarı (D4/E3 tavanı). Frontiers-tipi derleme bu turda açılmadı.

### 2.2 Kesinti-regain büyük ama mekanizmasız (Ö3 zayıfladı)

- **SURMOUNT-4 (PMID 38078870, n=670, D2/E1):** plasebo 36→88 +%14.0 (12.8–15.2)/+11.1 kg, devam −%5.5, fark −19.4 pp (p<.001); 36→64 +%10.0 (~%70 ilk 28 hf); ≥%80 koruma %16.6 vs %89.5. 36→88 waterfall YOK. Alım/EE/DLW/VAS hiç ölçülmedi (1138).
- **STEP-4 (PMID 33755728, D2/E1) + STEP-1-ext (PMID 35441470, n=327):** STEP-4 20→68 −%7.9 vs +%6.9 (fark −14.8 pp; −7.1 vs +6.1 kg); kilo-alan %82.4 vs %15.2; eFig 2B/8 dağılım VAR. STEP-1-ext 0→68 −%17.3 (SD 9.3), 68→120 +%11.6 (SD 7.7, %67 = 2/3), net −%5.6. İkisinde de alım/EE yok. Ayrı deneme Friedrichsen (n=72): alım −940 kJ/−%35 (p<.0001), EE YOK (1139).
- **Hüküm (1142):** kesinti→regain üçünde de var ama alım-rebound vs EE-düşüşü ölçülmedi → R1 de R3 de aynı eğriyi öngörür. Ö3 ZAYIFLADI; G02 bant-sınırı tek ayırıcı-ipucu (n-of-1 tavanında).

### 2.3 Yapışma-farkı var, R3 test edilmedi (Ö2 kısmi, Ö4 tuttu)

- **NWCR Goldstein (PMID 40950752, n=794, D3/E1):** izlem-yapma OR 0.44 (p=0.004), suçluluk OR 2.3, kaygı OR 2.0 (p<0.001), bırakma-farkı NS (p=0.19); EE/alm-kcal YOK, kesitsel KORELE.
- **Look AHEAD (PMID 24307184, N=5145):** Y1 −%8.5→Y8 −%4.7 (ILI); Y1≥%10 n=825→Y8≥%10 324 (%39.3), baz-üstü 117 (%14.2); sürdüren-vs-geri-alan PA 1471.9 vs 799.9, kcal-kısma 20.4 vs 11.9 hf/yıl, tartı %47.8 vs %28.4 (tümü p≤.001). R3 ölçülmedi (1140).

### 2.4 En güçlü R1 + Dulloo-tavanı (Ö4 tuttu, Ö5 kısmi)

- **K5 Arroyo 2024 (PMID 38529540, n=74, D3/E1):** ≥1–2 gün/hf KAZANÇ, ≥3–4 DEĞİŞİM-YOK, ≥5+ KAYIP (tümü p<0.05). Uçlar izlem-dozunda sıralanırsa R3 süperflü (parsimoni-kill; EE hiç ölçülmedi → doğrudan falsifikasyon YOK). Fren: Goldstein regain DAHA-fazla app edinmiş (saf-bırakma sınırlandı).
- **Dulloo 1997 (PMID 9062520):** ödeme-duvarı → D4/E3 tavanı (n=12 Minnesota yönü); Ö5 Dulloo-ayağı kapanmadı, VA-197'ye kalır (1141).

### 2.5 Sentez: R1 elenemedi (Ö1 yanlış/ölçülemez)

Alım-sabit bant-platosu 10 kayıtta 0/10 → falsifikatörün R1-ölüm kolu üretilemedi; tüm-döngü-bırakma kolu da üretilemedi (G11 eşleşmesi ana-oturumda, bu turda kronoloji-açığı kapatılamadı). Soru VA-197 ile açık; G08-R3 n-of-1 ipucuna indirgenir (1143).

---

## 3. K13 SONUCU

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 — çoğu döngü plato/R3 | ❌ **YANLIŞ/ÖLÇÜLEMEZ** | Alım-sabit plato-belgesi 0/10 kayıtta yok; en çok yanlış beklenen öngörü tutmadı (R4 korkusu gerçekleşti) |
| Ö2 — süre-benzerliği R1 | ⚠️ **KISMEN** | Yapışma-farkları R1 yönünde (Arroyo/NWCR/Look AHEAD) ama G11 süre-bitim korelasyonu bu turda kurulamadı |
| Ö3 — ilaç-ayırıcı | ⚠️ **ZAYIFLADI** | Kesinti-regain var ama mekanizmasız → R1/R3 aynı eğri; G02 tek ipucu (n-of-1) |
| Ö4 — bırakma-kanıtı bulunur | ✅ **TUTTU** | Arroyo doz-yanıtı + NWCR/Look AHEAD yapışma-farkları (K5) |
| Ö5 — Dulloo+Hall + VA | ⚠️ **KISMEN** | Dulloo tavanlı; Hall k ledger-bağlı (1121); VA-197 açıldı |
| En çok yanlış çıkan öngörü | Ö1 | Tartılı alım-kaydı varsayımım boş çıktı |
| Kendi hatam | Literatürde plato-fenotipi varsayımı | Hiçbir çalışma alım-sabit plato fenotiplememiş; "bitiş-nedeni" literatürde yok, VA-197 bunun kaydı |

---

## 4. YENİ İDDİALAR (1138–1143) + VA-197

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1138 | SURMOUNT-4 kesinti +%14.0/+11.1 kg; alım/EE yok | D2/E1 | contributory | kanıtlı (eğri) |
| 1139 | STEP-4 + STEP-1-ext regain + dağılım; mekanizma yok | D2/E1 | contributory | kanıtlı (regain) |
| 1140 | NWCR + Look AHEAD yapışma-farkı; R3 ölçülmedi | D3/E1 | korele | olası |
| 1141 | K5 Arroyo doz-yanıt (R1-parsimoni) + Dulloo-tavan | D3/E1 + D4/E3 | korele | olası |
| 1142 | İlaç-dönemi ayrıştırmaz (mekanizmasız) | D9 | necessary (negatif) | olası/veri yok |
| 1143 | S01.16 kısmi-olumsuz: plato 0/10 → R1 elenemedi | D9 | necessary (negatif) | olası/veri yok |

Stale-check: VA raporu yeniden hesaplanmadı; sayılar birincil Fig/Tab'lardan; 420/Fothergill ledger-bağlı (yeniden okunmadı); iç VA serisi kullanılmadı.

## 5. AÇILAN BORÇLAR
- **VA-197:** Bitiş-nedeni fenotipli döngü kohortu + G11 eşleşmesi; kesinti-sırası alım+EE.
- **Okuma borcu (VA-197):** Arroyo supplement + Fig-hücreleri; Dulloo tam-metni; Rutigliani (PMID 42641845) tam-metni; G11-kronoloji boşluk-kapatması.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile **8 PMID** taranacak: 38078870, 33755728, 35441470, 40950752, 24307184, 38529540, 9062520, 40415394 (Stage 4'te).
- `uret.py` + `sentez_uret.py --check`, `python -m unittest discover -s tests -v`, `kontrol.ps1` (§1b dahil).
- K14: sayılar birincil Fig/Tab'lardan (kayıtlarda erişim-bayraklı); 1143 yokluk-hükmü (olası/veri yok); künyeler Europe PMC ile doğrulandı.

## 7. KAYNAKLAR
- Aronne LJ et al. JAMA. 2024;331:38–48. PMID 38078870 (PMC10714284).
- Rubino et al. JAMA. 2021 (STEP-4). PMID 33755728.
- Wilding et al. DOM. 2022 (STEP-1-ext). PMID 35441470 (PMC9542252).
- Goldstein CM et al. J Technol Behav Sci. 2024/2025. PMID 40950752 (PMC12425467).
- Look AHEAD Research Group. Obesity. 2014;22:5–13. PMID 24307184 (PMC3904491).
- Arroyo KM et al. Obesity. 2024;32:655–659. PMID 38529540 (PMC10972539).
- Dulloo AG et al. Am J Clin Nutr. 1997;65:717–723. PMID 9062520 (tavanlı).
- K5 havuzu: Roordink (PMID 40415394); Crochiere 2026; Burke 2025 SMARTER; Prater 2026 Look-AHEAD sekonder; L1 21677/L2 570/K5 2103/K5b 6 tarama kayıtları.
