# TUR 292: VA-180-TANIMLAMA — UPF'NİN ENERJİDEN BAĞIMSIZ BİLEŞENİNİ TANIMLAYAN TASARIM VAR MI

`#VA-180` `#H01` `#CDE` `#substitusyon` `#tanimlama`

**Tarih:** 2026-11-04
**Hedef:** VA-180-tanımlama — substitution / formal-mediation-% / negatif-kontrol / sabit-etki tasarımları taraması. H01-bağımsızlığın killer-sorusu (farklı estimand: CDE, koşullu-asosiasyon değil).
**Kullanılan operasyonel tanım:** CDE + teorik-substitüsyon (T292, okuma ÖNCESİ yazıldı).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. Peer-S01.22 dosyası untracked duruyor — dokunulmayacak.
**İlgili iddialar:** H01/H28 satırları · T285 bloğu 1150–1155 · T288 1162–1166 · yeni 1181+ · VA-180'e not.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Hiçbir prospektif tasarım kontrollü-direkt-etki (CDE) tanımlamaz; tüm kanıt koşullu-asosiasyon düzeyinde kalır · güven: orta-yüksek (%65) · doğrulama ölçütü: substitution/mediation/negatif-kontrol taraması boşluğu
### Ö2 — Teorik-substitüsyon çalışmaları (UPF→MPF ikamesi) enerji-ayarına duyarlı çıkar, bağımsız-pay sıfırlanır · güven: orta (%55) · doğrulama ölçütü: Fig/Tab ikame-katsayıları
### Ö3 — Formal mediation-% bildiren kohort/RKÇ bulunmaz (T285'in 0/6'sı genişler) · güven: orta (%60) · doğrulama ölçütü: mediation-% Fig'i yokluğu
### Ö4 — Aleyhte BULUNACAK: ≥1 CDE/substitution-pozitif VEYA enerji-bağımsız-quantified-pay · güven: orta (%55) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-düzeyi kayıt
### Ö5 — İkiz/kardeş-sabit-etki UPF çalışması yoktur · güven: orta (%60) · doğrulama ölçütü: tarama yokluğu
### En çok yanlış çıkmasını beklediğim: Ö2 — substitüsyon-modellerine güvensizliğim abartılı olabilir; g-formula tutarlılığı varsayımıyla pozitif bulan çıkabilir.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Enerji-sabit CDE>0 (Fig-düzeyinde, ≥1 bağımsız tasarım) → "bağımsız-bileşen-yok" ÖLÜR (H01 bağımsız-sürücü güçlenir). Tersi: tüm tanımlama-tasarımları null/boş → "bağımsızlık kanıtsız" kalır (H01 mediatör; VA-180 tasarım-borcu netleşir, hipotez değil yöntem-eksikliği hükmü).

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(ultra-processed) AND TITLE_ABS:(substitution OR substitute OR replacement) AND TITLE_ABS:(obesity OR weight OR BMI)` | — | — |
| L2 | `TITLE_ABS:(ultra-processed OR UPF) AND TITLE_ABS:(mediation OR "direct effect" OR decomposition)` | — | — |
| K5a | `TITLE_ABS:(ultra-processed) AND TITLE_ABS:(twin OR sibling OR "fixed effect" OR "negative control")` | — | — |
| K5b | `TITLE_ABS:(ultra-processed OR UPF) AND TITLE_ABS:(energy) AND TITLE_ABS:(independent OR "independent of" OR "beyond")` | — | en-güçlü-bağımsızlık-iddiası (iki-yönlü) |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir.

### 2.2 Substitüsyon (L1)
- **Yao 2024 (PMID 38932724):** %10kcal UPF→NOVA1+2 ikamesi baz-modelde null; total-kcal+uyum ayarında -0.51kg [-0.93,-0.09] (ayar-bağımlı sinyal).
- **de Fragas Hinnig 2026 (PMID 42433276):** bitki-non-UPF artışı BMI-artış HR 0.89/0.85; total-UPF→BMI besin-ayarlılıkta anlamlılığı kaybeder. Chen 2026 taslak (PMID 41629180, Fig-borçlu — alıntılanmadı) (1183).

### 2.3 Mediation-CDE (L2)
- **Costa 2021 (PMID 32888008, D3/E1):** NIE=0.07 [0.05-0.10] (%58.2 kalori-aracılı) + NDE≈0.05 (%41.8 doğrudan); kalori-ayarında β=0.05 sürer. Yazar-uyarısı: FFQ-kalori ölçüm-sınırı gerçek kalori-payını küçültür. Fig 1b/1c görüntü-içi (alınmadı) (1182).

### 2.4 K5a sabit-etki + K5b bağımsızlık
- **K5a:** ikiz/kardeş-sabit-etki + negatif-kontrol YOK (n=0; en-yakın ıskalar kataloglandı) (1184).
- **K5b SERGİ (Preston 2025, PMID 40882621, D1/E1):** sabit-sunumlu 2x2 crossover n=43: UPF-​işlenmemiş +1.4kg [0.57,2.25] / +1.3kg [0.47,2.08] İKİ kolda; sürükleyici işlenmemiş-kol-kaybı; uyum öz-bildirim; K9-ikincillik; yazar-tartışmasında ~7100 kcal tüketim-farkı (1181). Geurts 2026 taslak (PMID 42362186, hüküm üretmez).

### 2.5 Sentez + falsifikatör hükmü
- **Falsifikatörün ölüm-kolu ÜRETİLDİ** (Preston + Costa) → 'bağımsız-bileşen-yok' ÖLDÜ; H01 bağımsız-aday statüsüne yükseldi (mediatör → aday-sürücü, zayıf-kanıt, şerhli) (1185). Z-skorları değişmedi (H01 kartı yok; envanter satırı aynen).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ❌ **YANLIŞ** | CDE-tasarımları VAR (Preston + Costa) — tarama boş değil |
| Ö2 | ⚠️ **KISMEN** | Taban-null + ayar-sonrası-sinyal (ters-yönlü duyarlılık); Chen taslak |
| Ö3 | ❌ **YANLIŞ** | Costa formal NIE/NDE bildiriyor (FFQ-uyarılı ama Fig-düzeyinde) |
| Ö4 | ✅ **TUTTU** | K5b projenin en güçlü lehte-bağımsızlık kaydını buldu (Preston Fig 2A) |
| Ö5 | ✅ **TUTTU** | İkiz/kardeş-sabit-etki + negatif-kontrol yok (n=0) |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korkum kısmen gerçekleşti (ayar-duyarlılığı gördük) ama asıl yanlış Ö1/Ö3'te çıktı — falsifikatör ateşlendi |
| Kendi hatam | — | Bu turda plan-PMID hatası yapmadım (6/6 batch-doğrulandı); ama 1181-1185'i önce 1175-sonrasına yazıp sıra-bozma yaptım — reorder scriptiyle düzeltildi |

## 4. YENİ İDDİALAR (1181+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1181 | Preston: sabit-sunumlu +1.3/+1.4kg iki kolda (tüketim-boşluklu) | D1/E1 | katkılı | kanıtlı (kısmi-Fig) |
| 1182 | Costa: NIE %58.2 + NDE %41.8 (FFQ-uyarılı) | D3/E1 | katkılı | kanıtlı |
| 1183 | Yao taban-null/ayar-sinyal; de Fragas besin-duyarlı; Chen taslak-dışı | D3/E1 + taslak | korele | olası |
| 1184 | İkiz/sabit-etki/negatif-kontrol yok (n=0) | D9/E4 | necessary (negatif) | olası/veri yok |
| 1185 | T292 kapanış: ölüm-kolu üretildi; H01 bağımsız-aday (şerhli) | D9 | contributory | olası/veri yok (kapanış) |

Stale-check: VA betiği çalıştırılmadı; sayılar birincil Fig/Tab'lardan; VA raporuna dokunulmadı. Peer kayıtları alıntılanmadı. Aynı makale iki dalgada çıkarsa ana-oturum tekleştirir (soru-bağımlı ayrı iddia, K-T7 notu).

## 5. AÇILAN BORÇLAR
- (swarm dönüşünde; yeni VA açılmayacak ilkesi — borç VA-180'e not düşülür)

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py --check`; `python -m pytest tests/ -q`; `kontrol.ps1` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı.
