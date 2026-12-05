# TUR 293: VA-181/H32 — HARCAMA TARAFI (NEAT DÜŞÜŞÜ + KISITLI-TDEE)

`#VA-181` `#H32` `#NEAT` `#harcama` `#Pontzer`

**Tarih:** 2026-11-04
**Hedef:** VA-181/H32 — mesleki-NEAT düşüşü + REE/BMR + Pontzer-kısıtı taraması. Harcama-tarafı ilk tur (alım-tarafı T284–T292'de kapandı). Aday: harcama-çöküşü; rakip: kısıtlı-TDEE.
**Kullanılan operasyonel tanım:** NEAT + kısıtlı-TDEE (T293, okuma ÖNCESİ yazıldı).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. H32 kartı YOK — kart açılmayacak, hüküm tur-sentezinde. `betik/va66b_ac_ses_cdd.py` untracked peer-dosyası — dokunulmayacak.
**İlgili iddialar:** T285–T292 H01-bloku arka-plan (1150–1185) · yeni 1186+.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Mesleki-aktivite düşüşü (Church: −140 kcal/gün 1960→2008) Fig-düzeyinde doğrulanır · güven: orta-yüksek (%65) · doğrulama ölçütü: Tablo/Fig kcal-serisi
### Ö2 — Serbest-yaşam NEAT/aktivite serilerinde tarihlenebilir düşüş çıkar · güven: orta (%55) · doğrulama ölçütü: Fig-düzeyi trend + kırılma-yılı
### Ö3 — Pontzer-kısıtlı-TDEE, harcama-açıklamasını sınırlar (telafi) · güven: orta (%60) · doğrulama ölçütü: DLW-telafi katsayısı Fig'i
### Ö4 — Aleyhte BULUNACAK: REE/BMR düşüşü bulunamaz VEYA aktivite-obezite ilişkisi ters-yönlü çıkar · güven: orta (%55) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — DLW-toplam-harcama serilerinde düşüş YOK çıkar (alınan-enerji artışı baskın kalır) · güven: orta (%50) · doğrulama ölçütü: DLW-zaman-serisi Fig'i
### En çok yanlış çıkmasını beklediğim: Ö2 — serbest-yaşam NEAT ölçümü gürültülüdür; öz-bildirim-aktiviteyi Fig-kanıtı sanabilirim (T289-L2 dersi).
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Tarihli, ulusal, ölçümlü harcama-düşüşü obezite-kırılmasıyla çakışırsa → "yalnızca-alım" ÖLÜR (harcama-kolu açılır, H01 tek-kalmaz). Tersi: tüm harcama-serileri null/kısıtlı-telafili çıkarsa → "harcama-çöküşü" ÖLÜR (H01-alım tek-kalır; VA-181 kapanır).

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(occupational OR "physical activity" OR NEAT OR "energy expenditure") AND TITLE_ABS:(trend OR decline OR "time series") AND TITLE_ABS:(obesity OR weight)` | — | — |
| L2 | `TITLE_ABS:("doubly labeled water" OR DLW OR "total energy expenditure") AND TITLE_ABS:(trend OR secular OR constrained)` | — | — |
| K5a | `TITLE_ABS:(Pontzer OR constrained) AND TITLE_ABS:(expenditure OR "energy expenditure")` | — | — |
| K5b | `TITLE_ABS:(activity OR exercise) AND TITLE_ABS:(obesity) AND TITLE_ABS:(null OR "no association" OR compensation)` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir.

### 2.2 Mesleki-NEAT (L1)
- **Church 2011 (PMID 21647427, D3/E2):** 1960→2008 erkek -140/kadın -124 kcal/gün (p trend<0.001); orta-şiddet pay %48→%20. Kırılma-yılı yok (monotonik); baz-ağırlık-sabit hesap konservatif.
- **Archer 2013 (PMID 23437187):** kadın HMEE 1965→2010 -265 (HM-saat 25.7→13.3); çalışmayan -360 / çalışan -132.
- **Ng-Popkin 2012 (PMID 22694051):** toplam-PA -75.7 MET-saat/hf; sedanter +11.3 s/hf; yazar kcal/gün vermez (1186).

### 2.3 DLW-kısıt (L2 + K5a)
- **Speakman 2023 (PMID 37100994):** düzeltilmiş TEE erkek -0.93/kadın -0.51 MJ-gün/30y; erkek BEE -0.96 düşüşün tamamı; düzeltilmiş AEE arttı.
- **Pontzer 2016 (PMID 26832439):** TEE_ADJ ~230 CPM-d üstü plato (eğim p=0.54); ~600 kcal-günlük gizli-telafi tabanı.
- **Prado 2024 (PMID 38977928, ana-oturum DOI-çözümü):** aditif-denklemler yüksek-TEE'de sistematik-düşük (1187).
- **K5a telafi:** Hadza-tavanı + Flanagan 24-hf %48 ExEC -308±158 + Pontzer&Trexler β=0.65 (%46-69 telafi); akut→kronik gedik açık-yazıldı. PMID-düzeltmesi: Flanagan 38854438 YANLIŞ → 38947494 (1188).

### 2.4 K5b null + falsifikatör hükmü
- **Dorling 2024 (PMID 38019946, D1/E1):** 6-ay kılavuz-dozunda bel P=.23, VAT P=.71; %82.6 kompanse edenler belde +2.5cm/VAT'te +0.23kg daha kötü. Hadza PAL~adipozite null (P=.55). Karşı-okuma: Ross yüksek-hacim + TEE P=.08 sınırı (kayıtta) (1189).
- **Falsifikatör:** ölüm-kolları kısmi — 'yalnızca-alım' ZAYIFLADI (öldürmedi; kırılma-yılı yok); 'harcama-tek-sürücü' ÖLDÜ. Hüküm: çift-katkılı tablo (1190).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **TUTTU** | Church Fig 2/3 + Tab 1; kırılma-yılı yokluğu da kayıtlı (monotonik) |
| Ö2 | ✅ **TUTTU** | Serbest-yaşam serileri çıktı; öz-bildirim-tuzağından kaçınıldı (DLW/ekolojik) |
| Ö3 | ✅ **TUTTU** | Telafi katsayıları Fig-düzeyinde; akut→kronik gedik açık-yazıldı |
| Ö4 | ✅ **TUTTU** | Dorling null + Hadza null; Ross karşı-okuması gizlenmedi |
| Ö5 | ⚠️ **KISMEN** | Speakman BEE-sürücülü çıktı — harcama düştü ama AEE değil BEE; 'alım baskın' değil 'bazal-bileşen' |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korkum boşa çıktı — DLW/ekolojik kayıtlar seçildi; yanlış çıkan Ö5'in 'alım-baskın' ayağı oldu |
| Kendi hatam | — | Bu turda plan-PMID hatası yapmadım (11/11 batch); ama K5a'nın Flanagan-PMID'i YANLIŞTI (38854438→38947494) — Europe PMC batch + abstract-çaprazıyla düzeltildi, deftere işlendi |

## 4. YENİ İDDİALAR (1186+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1186 | Church -140/-124 + Archer -265 + Ng-Popkin -75.7 MET-saat | D3/E2 | katkılı | kanıtlı |
| 1187 | Speakman BEE-sürücülü TEE-düşüşü; Pontzer plato; Prado yanlılığı | D3/E1 | korele | kanıtlı (kısmi-Fig) |
| 1188 | Telafi %46-69; dirençte yok; akut→kronik gedik (Flanagan PMID-düzeltmeli) | D1+D0/E1 | korele (aleyhte) | olası |
| 1189 | Dorling bel/VAT null; Hadza PAL null; Ross karşı-okuması | D1/E1 | etkisiz | kanıtlı |
| 1190 | T293 kapanış: harcama-kolu açıldı, tek-sürücü değil | D9 | contributory | olası/veri yok (kapanış) |

Stale-check: VA betiği çalıştırılmadı; sayılar birincil Fig/Tab'lardan; VA raporuna dokunulmadı. Peer kayıtları/dosyaları alıntılanmadı (va66b betiği dahil).

## 5. AÇILAN BORÇLAR
- (swarm dönüşünde; yeni VA açılmayacak ilkesi — borç VA-181'e not düşülür)

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py --check`; `python -m pytest tests/ -q`; `kontrol.ps1` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı.
