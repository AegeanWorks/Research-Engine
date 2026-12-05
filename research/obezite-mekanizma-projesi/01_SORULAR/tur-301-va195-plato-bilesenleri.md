# TUR 301: VA-195 — PLATO-BİLEŞENLERİ BİREYSEL-DÜZEYDE (SU/GÜRÜLTÜ/GERÇEK)

`#VA-195` `#S01.11` `#plato` `#DLW` `#Hall-k`

**Tarih:** 2026-11-04
**Hedef:** VA-195 — T280 kısmi-cevabının açık-kalanı: POWERS-tasarımı (seri DLW+DXA + ağırlık-stabilite-pencereleri) prospektif ayrıştırma; Heymsfield tam-metni; bireysel Hall-k fitleri; G05 bant-koşullu yorumu.
**Kullanılan operasyonel tanımlar:** POWERS-tasarımı + seri-DLW+DXA + stabilite-penceresi + G05 (VA-195 satırı, T280) + REE/DLW ölçüm-tanımları (tanimlar.md) + aşağıda 1 tur-kapsamlı tanım (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. H-kartı YOK (ölçüm-ayrıştırma; envanter değişmez). Peer dosya/kayıtlarına dokunulmayacak. T280 omurga kayıtları (Breit/Lichtman/Siroux) yeniden okunmaz.
**İlgili iddialar:** T280 bloğu 1128–1131 + Ç-69 · yeni 1214+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIM (okuma öncesi)

### Bireysel-k-fiti
- **Operasyonel tanım:** Tek-birey ağırlık-yörüngesine uydurulmuş Hall-dinamik-modeli hız-sabiti; başarı = RMSE + kapsama + bant-dışı-ekstrapolasyon-yasağı ile raporlanır.
- **Ölçüm:** k (1/gün) + RMSE (kg) + %95 kapsama; grup-k + bireysel-artık-analizi muhafazakar alternatiftir.
- **Hüküm kuralı:** Uyum-istatistiği ve dış-örneklem/çapraz-geçerleme notu yoksa bireysel-k hükmü kurulmaz (overfit-tavanı); grup-k + artık-analizi tavanı D3'te kalır.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Bireysel su-bölmesi plato-varyansının ≥%30'unu açıklar · güven: orta (%50) · doğrulama ölçütü: su-litre vs plato-kg Fig-hücresi
### Ö2 — REE/k bireysel-fitleri Hall-k yayılımını daraltır · güven: orta (%50) · doğrulama ölçütü: k-dağılım + RMSE + kapsama
### Ö3 — POWERS-tasarımı prospektif kohort YOK çıkar · güven: orta-yüksek (%60) · doğrulama ölçütü: en-iyi-tasarımın pencere-kapsama tablosu (boş-hücreli)
### Ö4 — Aleyhte BULUNACAK: su-açıklamalı-plato-null VEYA gürültü-baskın-kanıt · güven: orta-yüksek (%60) · doğrulama ölçütü: K5a/K5b ayrı geçişte ≥1 Fig-kaydı
### Ö5 — G05 bant-dışı bireysel-yorum hatası literatürde yaygındır · güven: orta (%55) · doğrulama ölçütü: bant-ihlalli çıkarım sayımı
### En çok yanlış çıkmasını beklediğim: Ö3 — seri-DLW kohortları (STEP-4 uzantısı, inpatient seriler) POWERS'a yaklaşabilir; yokluk-iddiam güçlü olabilir.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Seri-DLW+DXA bireysel-izlemde plato-tamamı su-bölmesi + ölçüm-gürültüsüyle kapanırsa → "gerçek-plato-bileşeni" ÖLÜR (S01.11 suээл-kapanır). Tersi (stabil-pencerede yağ-kütlesi platosu): gerçek-bileşen yaşar.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:("doubly labeled water" OR DLW) AND TITLE_ABS:(weight OR plateau OR "weight loss") AND TITLE_ABS:(longitudinal OR serial OR trajectory)` | — | — |
| L2 | `TITLE_ABS:(Hall OR "dynamic model") AND TITLE_ABS:(weight) AND TITLE_ABS:(individual OR personalized OR "k value" OR fit)` | — | — |
| K5a | `TITLE_ABS:(plateau OR stall) AND TITLE_ABS:(weight OR "weight loss") AND TITLE_ABS:(water OR "body water" OR glycogen OR sodium)` | — | — |
| K5b | `TITLE_ABS:(plateau OR stall) AND TITLE_ABS:(weight OR "weight loss") AND TITLE_ABS:(noise OR "measurement error" OR artifact OR "scale fluctuation")` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T280 omurgası (Breit 2025/Lichtman/Siroux) yeniden okunmaz, yalnızca bağlanır.

### 2.2 Seri-DLW bireysel-yörünge (L1)
- **Fothergill 2016 (PMID 27136388, D3/E1, n=14, 6yıl, 3-nokta):** değişim ~%80 FM (Fig3, tercihli-regain YOK); RMR −704 kcal/gün kalıcı (vs 30hf p=.3481 ns); adaptasyon −499 (p=.0075); 2-hf stabilite-penceresi −37g/gün ns (1202: TEE–FM tümü ns). Gerçek-plato/geri-alım yağ-baskın (1216).
- **Rimbach 2022 IAEA (PMID 35013190, D3/E1, N=348+47):** TEE-tekrarlanabilirlik R 0.64; bazal-TEE→Δkilo p=.541 ns; ΔTEE→Δkilo ters-yön %2; kısa-aralık hidrasyon-hatası uyarısı (1217).
- **Bhutani 2-hf (PMID 28676555, D3/E1, N=46):** Δkilo→ΔFFM %84 (r=.80 p<.0001); enerji-yoğunluğu 2380 kcal/kg; <500 kcal/gün 2-hf ayırt-edilemez (1217).
- Kayıtlar: `va195-2016-fothergill-biggestloser-6yil.md` · `va195-2022-rimbach-dlw-tekrarlanabilirlik.md` · `va195-2017-bhutani-ikihafta-agirlik-bilesimi.md`.

### 2.3 Hall-k bireysel-fit (L2)
- **Hiçbirinde bireysel-k-dağılımı YOK** (üçü de grup-parametre + bireysel-rezidü). **Guo 2018 (PMID 29635495, D2/E4, n=113, prospektif dış-doğrulama):** grup-kapsama altın; bireysel rezidü SD 2.6/3.2kg (%55-58'i ΔEI-belirsizliği). **Sanghvi 2015 (PMID 26040640, D2/E4, n=140):** grup ΔEI <40 ns; bireysel RMSD 215; r 0.57→0.19 erir. **Thomas 2011 (PMID 24707319, D2/E4):** MAE 1.8 vs 4.5kg (RMSE/kapsama YOK, overfit-capped) (1218).
- Kayıtlar: `va195-2018-guo-nih-bwp-calerie.md` · `va195-2015-sanghvi-delta-ei-dogrulama.md` · `va195-2011-thomas-bireysel-kilo.md`.

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a-su-maskesi (3 kayıt):** Hall-RF 2015 (PMID 26278052, D1/E1): tartı RC-kazanır AMA yağ RF %80-önde; türetilmiş su ~0.77kg/6gün (sodyum-eşli); DXA 218g-farkı yakalayamadı; yazarın modeli RF-tartısını öngöremedi. Yang 1976 keto (PMID 956398, D1/E1, n=6): tartı-farkı 1.89kg'a karşı yağ ~0, su ~%97. Powers kreatin (PMID 12937471, D2/E1): TBW +2.04L, tartı +1.31kg (yağ-ölçümü YOK) (1219).
- **K5b-gürültü (3 kayıt):** Turicchi (PMID 32353079, D3/E4): ritim ~0.30kg/hf; Noel +1.14kg; kısa-pencere k-eğimi bandın altında ezilir. Hall-CI 2011 (PMID 21562087, D2/E4): SD(ΔEI)=180 → %95CI ±350; CI<300 için >28gün günlük-tartı. Biltoft 2023 (PMID 36805853, D3/E1): FD-yanlılığı −478; bireysel-LOA ±1195 (sinyalin 2.4×i) (1219). Not: K5b dizgesi 14 vuruşta 0 insan-plato isabeti (absence-holding değil).
- **Falsifikatör hükmü:** tam-form ÜRETİLMEDİ — uzun-plato yağ-baskın + kalıcı-adaptasyon gerçek-bileşeni yaşatır (Fothergill); K5a vakaları kısa-pencere/özel-durum. "Gerçek-plato-bileşeni" SINIRLI-YAŞAR: kısa-plato su-baskın, uzun-plato yağ-baskın. Killer durur: POWERS-tasarımı (1220).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (su ≥%30 plato-varyansı) | ✅ **TUTTU** | Hall-RF %80-tersi + Yang %97 + kreatin + Bhutani %84-FFM + ritim |
| Ö2 (REE/k daraltır) | ⚠️ **KISMEN** | Grupta altın (Guo prospektif); bireyselde dağılım YOK + RMSD 215 |
| Ö3 (POWERS YOK) | ✅ **TUTTU** | En-yakın Fothergill 3-nokta; Bhutani 2-nokta/2-hf |
| Ö4 (aleyhte bulunacak) | ✅ **TUTTU** | Su-maskesi üçlüsü + ritim/CI/öz-bildirim-çöküşü |
| Ö5 (G05 bant-dışı yaygın) | ⚠️ **KISMEN** | Doğrudan sayım yok; dolaylı destek (kısa-pencere + CI-koşulu + LOA) |
| En çok yanlış çıkmasını beklediğim | Ö3 | Korkum gerçekleşmedi |
| Kendi hatam | — | Bu turda plan-PMID hatası yok (11/11 batch-doğrulandı); sıra-disiplini korundu (disk max 1215 → 1216+) |

## 4. YENİ İDDİALAR (1216-1220; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1216 | Fothergill 6yıl (%80-FM + kalıcı-adaptasyon) | D3/E1 | korele | kanıtlı |
| 1217 | Kısa-pencere su-baskınlığı (Rimbach/Bhutani/Turicchi) | D3/E1-E4 | korele | kanıtlı |
| 1218 | Grup-altın, bireysel-tavan (Thomas/Sanghvi/Guo+Hall-CI) | D2/E4 | korele | kanıtlı |
| 1219 | Su-maskesi + öz-bildirim-çöküşü (K5a+K5b) | D1+D3/E1 | korele (aleyhte) | kanıtlı |
| 1220 | T301 kapanış: gerçek-bileşen sınırlı-yaşar | D9 | contributory | olası/veri yok (kapanış) |

Stale-check: VA-195'e betik/rapor YOK (stale borcu yok); sayılar birincil Fig/Tab'lardan; T280 omurgasına dokunulmadı (yalnız bağlandı). Peer kayıtlarına/dosyalarına dokunulmadı (s01-14-T300-* ve 1214/1215 ayrık).

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-195'e not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py`; `python -m pytest tests/ -q`; `kontrol.ps1 -Yeni <yeni-nolar>` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı. Tur-sayısı T301 (diskten çakışma-kontrolü yapıldı); defter-sıra-çakışması kapanışta diskten kontrol edilir.
