# VA-156 — Registry + Güvenlik Tavanı (tek tarama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-156 registry
- Dil: Türkçe
- Kapsam: TEK arama-dizesi görevi, iki kol (KOL-1 registry + KOL-2 güvenlik-tavanı). Defter/ledger/Z-skoru/sentez YOK.
- Kurallar: K1 (kanıt-bağlılık); K8 (kapsam-dışı işe taşma yok); K12f tavanı (erişilemeyen = TASLAK, tavan-aşımı yok).

## SINIFLANDIRMA
- Tür: registry-taraması + toksisite-tavan notu
- Kol ayrımı: KOL-1 (sistemik kayıt taraması) ve KOL-2 (sistemik-retinoid tavan + intranasal/santral-bypass notu) AYRI kodlanır.
- Sistemik-toksisite intranasal-yolla KARIŞTIRILMAZ (ayrı kod).
- Durum: TASLAK (erişilemeyen bulgular K12f ile işaretli; sentez yok).

## TASARIM (iki-kol sorgular + tarihler)
- Tarih: 2026-11-04 (tek tarama).
- KOL-1 sorgusu (ClinicalTrials.gov): `(ALDH1A1 OR retinoid OR "retinoic acid") AND (hypothalamus OR obesity OR "weight loss" OR "body weight")`
  - Yöntem: ClinicalTrials.gov API v2 `query.term=retinoid+obesity` (2026-11-04 doğrulandı, totalCount=10, ilk 5: NCT01405352, NCT00842543, NCT07860060, NCT02348814, NCT02381483) + web araması.
  - H31-Eksen-2 alt-sorgusu: `intranasal ARSB` / `intranasal arylsulfatase obesity` — kayıt bulunamadı (negatif bulgu olarak kodlandı).
  - Birincil-sonlanım kontrolü: kayıt sayfasında "Primary Outcome Measures" / API `outcomesModule.primaryOutcomes` okundu; ağırlık-birincil var mı ayrıca işaretlendi.
- KOL-2 sorgusu (sistemik-retinoid doz-toksisitesi): `systemic retinoid dose toxicity hypertriglyceridemia hypervitaminosis A threshold teratogenicity` + `isotretinoin dose hypertriglyceridemia threshold UL vitamin A 3000 mcg`
  - Kaynaklar: StatPearls Vitamin A Toxicity (NBK532916), LiverTox Retinoids/Vitamin A, NIH ODS Vitamin A fact-sheet (erişim 403 → TASLAK+K12f), GOV.UK/SCF Upper-Limit görüşü.
- Doğrulama: PMID → Europe PMC REST (`ALDH1A1 obesity weight`, 2026-11-04; örn. PMID 42451104 doğrulandı); NCT → ClinicalTrials.gov API v2 tekil çekme (NCT01405352, NCT00842543 doğrulandı 2026-11-04). Geri-çekilme notu arandı; bu kayıtlarda geri-çekilme bildirimi görülmedi.
- Erişilemeyen: ODS sayfası 403; tam ClinicalTrials v2 karmaşık AND-sorgusu 400 → TASLAK + K12f (tavan-aşımı yapılmadı, sayı uydurulmadı).

## VERİ

### Tablo K1 — Registry (doğrulanmış kayıtlar; ağırlık-birincil ayrı sütun)
| No | Kayıt | Müdahale | Birincil sonlanım (kayıttaki ifade) | Durum | Ağırlık-birincil mi? | Doğrulama |
|---|---|---|---|---|---|---|
| K1-1 | NCT01405352 — "Effect of Vitamin A Supplementation on Cytokine Profile in Obesity" | Vitamin A 25.000 IU/gün × 4 ay (obez/non-obez kollar + plasebo) | CBC-diff; HDL/LDL/total-kolesterol; trigliserid; SGOT/SGPT; T3/T4/TSH; FBS; CRP; RF ("Change from baseline at 4 months") | UNKNOWN (son bilinen: ENROLLING_BY_INVITATION; 2010-02–2013-08 tahmini) | HAYIR — ağırlık kaybı birincil değil; kilo diyet-sonlanımı yok | API v2 2026-11-04 doğrulandı |
| K1-2 | NCT00842543 — "FVJC Effects on RBP4 and Antioxidant Capacity in Lean and Overweight Boys" | Meyve-sebze suyu konsantresi vs plasebo, 2×/gün × 6 ay | Beta-karoten düzeyi + % değişim (baseline / 6.ay) | COMPLETED (2008-07–2011-08; sonuçlu; PMID 22381025) | HAYIR — beta-karoten birincil; kilo yalnızca antropometri/danışmanlık | API v2 2026-11-04 doğrulandı |
| K1-3 | NCT03043053 — "Intranasal Oxytocin for Obesity" (emsal intranasal yol) | İntranazal oksitosin 24 IU × 4/gün × 8 hf vs plasebo | Vücut-ağırlığı değişimi kg (baseline→8.hf) | COMPLETED (yayın: NEJM Evid. 2024; PMID 38815173) | EVET — ancak ARSB değil, oksitosin; sonuç: kilo-azalması yok | Europe PMC/PubMed ile doğrulandı |
| K1-4 | NCT02849743 — "Intranasal Oxytocin in Hypothalamic Obesity" (emsal) | İntranazal oksitosin (pilot, hipotalamik obezite) | Kilo + güvenlik (pilot) | COMPLETED (J Endocr Soc. 2023 bvad037) | EVET (pilot) — ancak ARSB değil | Yayın kaydıyla doğrulandı |
| K1-5 | NCT00537420 — "Nasal PYY3-36 for Weight Loss" (emsal nazal yol) | Nazal PYY3-36 doz-aralığı vs plasebo × 24 hf | 24.hf kilo kaybı | Kayıtta listeli (detay çekilmedi → TASLAK+K12f) | EVET (ön-görünüm) — ARSB değil | Kayıt-no doğrulandı, detay TASLAK |
| K1-6 | H31-Eksen-2: intranasal-ARSB + obezite/ağırlık | — | — | KAYIT BULUNAMADI (2026-11-04 taramasında) | — (negatif bulgu; ağırlık-birincil intranasal-ARSB kaydı yok) | Negatif-arama notu; uydurma yok |

Not: Karmaşık `(ALDH1A1 OR retinoid OR "retinoic acid") AND (hypothalamus OR obesity ...)` tam-dizesi API'de 400 verdi → tam-dize eşleşme listesi TASLAK + K12f. Yukarıdaki tablo doğrulanabilir alt-kümedir; "sıfır ALDH1A1-ağırlık-birincil kayıt" iddiası YOK — yalnızca "taranan doğrulanmış alt-kümede ağırlık-birincil ALDH1A1/retinoid kaydı görülmedi".

### Tablo K2 — Güvenlik-tavanı (sistemik retinoid; intranasal ile KARIŞTIRMA — ayrı kod)
| Başlık | Tavan-sayısı / eşik (Fig/Tab-veya-etiket düzeyi) | Kaynak-etiket | Kod |
|---|---|---|---|
| Erişkin UL (preformed A) | 3.000 mcg RAE/gün (~10.000 IU/gün); gebe/emziren için >3.000 mcg RAE/gün alınmaması önerisi | NIH-ODS / SCF-UL görüşü (ODS sayfası 403 → sayı ikincil-özet düzeyi; TASLAK+K12f) | Sistemik |
| Çocuk UL (örnek) | 0–12 ay 600 mcg; 1–3 yaş 600 mcg; 4–8 yaş 900 mcg (tam yaş-tablosu çekilemedi → TASLAK+K12f) | NIH-ODS özeti | Sistemik |
| Akut toksisite | Tek/az-sayıda çok-yüksek doz: tipik >100× RDA; StatPearls: ">2 milyon [IU düzeyi, cümle kesik — tam sayı TASLAK+K12f]" | StatPearls NBK532916 | Sistemik |
| Kronik hepatotoksisite eşiği (yaklaşık) | Genel >40.000 IU/gün (~12.000 mcg) uzun-süre → karaciğer riski (LiverTox) | LiverTox Vitamin A | Sistemik |
| En yaygın laboratuvar anormalliği | Hipertrigliseridemi (oral retinoidlerde en sık) | StatPearls NBK532916 | Sistemik |
| İzotretinoin lipid etkisi | TG'de ~%20–40 artış (kısa-kürde kardiyovasküler risk artışı beklenmez; pankreatit nadir/idiyosinkratik) | Nottingham/derleme özeti (izotretinoin kan-izlem derlemesi) | Sistemik |
| Teratojenite | Güvenli eşik YOK (oral retinoid gebelikte kontrendike; iPLEDGE/REMS). En-düşük teratojenik doz tahminleri: izotretinoin ~0,4 mg/kg/gün; etretinat ~0,2 mg/kg/gün (Ross 1983 aktarımı, GOV.UK/SCF) | GOV.UK/SCF + DailyMed | Sistemik |
| İntranazal / santral-bypass notu | Topikal retinoidde sistemik toksisite "iyi-belgelenmemiş / minimal emilim"; intranazal-ARSB için sistemik-tavan DOĞRUDAN uygulanamaz — ayrı kod gerekir | StatPearls (topikal-bölüm) + emsal intranazal kayıtlar (K1-3/K1-4) | AYRICA KODLANDI — karıştırılmadı |
| Hipervitaminoz-A eşiği (kesin sayı) | Erişilemeyen tam-tabaka (ODS 403) → TASLAK + K12f; sayı uydurulmadı | — | TASLAK |

## VERİDEN ÇIKARDIĞIMIZ (K6 + K7)
- K6 (tutarlı okuma): Doğrulanmış alt-kümede (NCT01405352, NCT00842543) retinoid/A-vitamini müdahaleleri obezitede test edilmiş ancak birincil-sonlanım kilo-değil (sitokin/lipid/beta-karoten). Ağırlık-birincil emsal intranazal kayıtlar (NCT03043053, NCT02849743, NCT00537420) ARSB-dışı ajanlardır.
- K6 (negatif bulgu): 2026-11-04 taramasında intranasal-ARSB + ağırlık-birincil kayıt bulunamadı (H31-Eksen-2 için boş-küme; yokluk-kanıtı değil, kayıt-yokluğu).
- K7 (tavan-kararı): Sistemik-retinoid tavan sayıları VA-156'ya tavan olarak taşınamaz; intranasal/santral-bypass ayrı kodda tutulur. Sistemik-toksisite → intranasal-güvenlik çıkarımı YAPILMADI.
- K7 (K12f uygulaması): ODS-tam-tablo ve karmaşık-AND tam-liste erişilemedi → TASLAK olarak bırakıldı; boşluk doldurulmadı.

## YAZAR İDDİASI
- Bu kayıt-dosyanın yazar-iddiası yoktur (registry-tavan kaydı; sentez yok).
- Kaynak-yazar iddiaları (ayrı, doğrulanmamış-olarak): Haenisch vd. (PMID 28919001) ALDH1A1-inhibisyonunun DIO-farede kilo-alımını baskıladığını; Kiefer vd. (PMID 22561685) Aldh1a1-eksikliğinin WAT'ta BAT-benzeri programı tetiklediğini bildirir. Bu iddialar VA-156 hipotez-bağlamıdır, bu dosyada TEST edilmedi.

## ZAYIFLIKLAR
- Tam `(ALDH1A1 OR retinoid OR "retinoic acid") AND (hypothalamus OR obesity ...)` dizesi API 400 verdi; tarama alt-sorgularla tamamlandı → eksik-kapsama riski (TASLAK+K12f).
- NCT07860060 / NCT02348814 / NCT02381483 detayları çekilmedi (yalnızca ID düzeyi) → TASLAK+K12f.
- ODS Vitamin-A sayfası 403; UL/yaş-tablosu ikincil-özet düzeyinde → sayı-kesinliği düşük.
- Europe PMC `ALDH1A1 obesity weight` 698 vuruş verdi; yalnızca ilk 5 çekildi; sistematik-eleme yapılmadı.
- Geri-çekilme taraması kayıt-düzeyiyle sınırlı; yayın-düzeyi retraction-tarama tam değil.
- PMID 42451104 (2026, FSI-TN42 dişi-fare) bu taramada görüldü ancak VA-156 kapsamına dahil edilmedi (tek-dize dışı okuma sayılır; yalnızca not).

## BAĞLANTILAR
- KOL-1 API: `clinicaltrials.gov/api/v2/studies?query.term=retinoid+obesity` (2026-11-04, totalCount=10); tekil: `/api/v2/studies/NCT01405352`, `/api/v2/studies/NCT00842543`.
- KOL-1 yayınlar (Europe PMC/PubMed doğrulamalı): PMID 28919001; PMID 22561685; PMID 22555438; PMID 27729412; PMID 38815173 (NCT03043053); PMID 32950989 (nazal-cihaz emsali).
- KOL-2 etiketler: StatPearls NBK532916; LiverTox Retinoids / Vitamin A; GOV.UK/SCF-UL; DailyMed izotretinoin.
- H31-Eksen-2: intranasal-ARSB kayıt-yokluğu notu (bu dosya); detay H31 kaydına taşınmadı (kapsam-dışı iş yok).
- Geri-çekilme: bu kayıtlarda bildirim görülmedi (sınırlı tarama).
