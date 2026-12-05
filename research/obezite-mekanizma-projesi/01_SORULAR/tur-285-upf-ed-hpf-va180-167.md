# TUR 285: VA-180/VA-167 — UPF ETKİSİ ED'DEN BAĞIMSIZ MI, HPF İZOLE EDİLEBİLİR Mİ

`#s0109-devam` `#UPF` `#ED` `#HPF` `#H01` `#H06` `#H28`

**Tarih:** 2026-11-04
**Hedef:** VA-180 (HPF/UPF/HED ayrımı + prospektif obezite) + VA-167 ED-kolu (enerji arzı/porsiyon/ED zaman serisi). T284'ün açık bıraktığı iki borç: Hall ED-mediation borcu + HPF-izolasyon yokluğu. Aday: H01 (UPF/matriks proksimal tetikleyici).
**Kullanılan operasyonel tanımlar:** fruktoz-özgüllük + HPF (T283) + ED-dörtlüsü + mediation-payı (T285, okuma ÖNCESİ yazıldı).
**Kapsam kilidi:** Yeni VA açılmayacak; yeni VA betiği YOK (hesap dalgası kapalı). VA-43 ERS-onarımı kapsam dışı. Peer-7-kayıt (f9defe7) okunmadı-alıntılanmadı (sınır notu §5).
**İlgili iddialar:** H01 ~991 · H28 1052–1056 · H03-adım referansları 1092–1096 · 1146 (Hall ED-confound) · yeni 1150+ · VA-180/VA-167/VA-188'e not.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — ED-eşleşmiş tasarımlarda UPF-etkisi SÖNER (Hall etkisi ED-aracılı) · güven: orta (%55) · doğrulama ölçütü: 2×2 UPF×ED Fig-düzeyinde ED-ana-etki + UPF-marjinal-null (Barros/Gama yönü)
### Ö2 — HPF-izolasyonlu prospektif/RKÇ kanıtı BULUNAMAZ (tanım-prospektif boşluk sürer) · güven: orta-yüksek (%65) · doğrulama ölçütü: Sutton CSOD tek-kohort ikincil-analizden öteye geçilememesi
### Ö3 — Prospektif kohortlarda UPF-obezite ilişkisi enerji/lif/SES ayarıyla BÜYÜK ÖLÇÜDE SÖNER ama sıfırlanmaz · güven: orta (%50) · doğrulama ölçütü: NutriNet/SUN/UKB ayarlı-ham HR farkı (Fig/Tab)
### Ö4 — Aleyhte BULUNACAK: ≥1 ED-eşleşmiş UPF-null VEYA NOVA-geçersizlik Fig-kanıtı · güven: orta (%60) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig/Tab-düzeyinde kayıt
### Ö5 — NOVA-sınıflandırma eleştirisi (Gibney/Astrup ekseni) D0-düzeyde kalır, Fig-kanıt üretmez · güven: orta (%55) · doğrulama ölçütü: eleştirmen taramasında birincil-Fig yokluğu
### En çok yanlış çıkmasını beklediğim: Ö1 — Hall-etkisini ED'ye indirgemek istiyorum; protein-fraksiyonu/yeme-hızı alternatif aracıları hafife alıyor olabilirim.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: ED + protein-fraksiyonu + lif eşleşmiş ≥1 ward/RKÇ'te UPF-kolu ad-lib alımı anlamlı artırırsa → "UPF etkisi ED-aracılıdır" ÖLÜR (H01 bağımsız-sürücü güçlenir). Tersi: tüm eşleşmiş tasarımlar null + prospektif ilişki enerji-ayarında sıfırlanırsa → "UPF bağımsız tetikleyicidir" ÖLÜR (H01, H06-ED'nin etiketine iner).

---

## 2. LİTERATÜR TARAMASI (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(ultra-processed OR UPF) AND TITLE_ABS:("energy density" OR mediation OR "matched")` | — | Robinson 2026 (PMID 42746688), Barros 2026 (42633852), Gama 2026 (42588167), Ludwig 2026 (41500195, 42063358) adayları |
| L2 | `TITLE_ABS:(hyperpalatable) AND TITLE_ABS:(cohort OR prospective OR "weight gain" OR trial)` | — | Sutton 2024 (PMID 37794529), Fazzino-izleyenler |
| L3 | `TITLE_ABS:(ultra-processed) AND TITLE_ABS:(obesity OR BMI OR adiposity) AND TITLE_ABS:(cohort OR prospective)` | — | NutriNet-Santé/Beslay, SUN, Rauber/UKB + ilk-yazar ayarlı-analiz araması |
| K5a | `TITLE_ABS:(ultra-processed OR UPF) AND TITLE_ABS:(null OR "no association" OR "attenuated" OR "explained by")` | — | — |
| K5b | `AUTH:(Gibney OR Astrup) AND TITLE_ABS:(ultra-processed OR NOVA)` + `TITLE_ABS:(NOVA) AND TITLE_ABS:(misclassification OR validity OR criticism)` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir.

### 2.2 ED-mediation (L1 + L4)
- **Robinson 2026 meta (PMID 42746678, D1/E1, k=10):** tüm-havuz SMD 0.34 [-0.03,0.70] p=0.068 (model-duyarlı; aykırı-çıkınca 0.47 p=0.005); ED-yüksek k=4 SMD 0.71 [0.45,0.98] p<0.001 vs ED-benzer k=5 SMD 0.02 [-0.51,0.55] p=0.937; moderatör X²=4.86 p=0.028; meta-regresyon B=1.09 [0.29,1.88] p=0.008. Formal mediation YOK → ED-payı ayrıştırılmadı (1150). Kilo SMD 0.65 + yeme-hızı SMD 0.96 Fig-borçlu.
- **Barros 2026 2x2 (PMID 42633852, D1/E1, n=19):** UPF -24.5 [-87,38], ED -41.6 [-104,20.9], etkileşim NS → alım-null (1151). Tam-metin/Fig-borcu.
- **Gama 2026 2x2 (PMID 42588167, D1/E1, n=19):** gün-boyu insülin UPF-ana-etki p=0.016 (ED-bağımsız); ED-ana-etki + UPFxED NS; glukoz/TG/ghrelin/leptin NS. Keşifsel-ikincil, mutlak-değer/CI-borcu (1151). Hormon-farkı alıma yansımadı (Barros-kardeş tutarlılık).
- **L4 derin-kayıt:** Robinson havuz-alım etkisi ED ile açıklanıyor (ED-farkı-yüksek 0.71 vs ED-eşleşik 0.02); supplement 403-borcu, OSF-protokol okundu.

### 2.3 HPF-izolasyon (L2)
- **Fazzino 2021 (PMID 34245802):** CSOD oranı kilo (std β=0.354, p=.003, +0.14 kg/%1) ve yağ (β=0.247, p=.036) öngördü; >1SD marjinal +2.12 kg; FSOD/HED/UPF null. Tek-kohort ikincil-analiz (K12f D3/E3).
- **HPF-izolasyonlu kilo-RCT:** taramada YOK (Bellitti 2026 PMID 41506572 mekanistik, kilo yok) → VA-180'in çekirdek boşluğu aynen duruyor (1152). HPF/UPF/HED örtüşmesi %40–70 (Sutton PMID 37794529).

### 2.4 Prospektif kohortlar (L3)
- **SUN (PMID 27733404, n=8.451, 8.9y):** Q4 ham 1.49 → multi 1.26 → +enerji 1.27 — sönme YOK.
- **NutriNet (PMID 32853224, n=110.260):** Q4 overweight 1.26/obezite 1.15 → +lif/patern/BMI 1.22/1.15 — sönme YOK.
- **UKB (PMID 33070213, n=22.659):** obezite 1.63→1.62, abdominal 1.40→1.39 — sönme YOK; enerji/lif ayarı HİÇ test edilmedi (kilit boşluk).
- Formal mediation üçünde de YOK; maruziyet FFQ → D3z tavanı (1153).

### 2.5 K5 sentezi + falsifikatör hükmü
- **Ludwig 2019 (PMID 31230987):** Hall sönüm-eğrisi + Bell-çıpası; **Forde 2020 (PMID 32110771):** hızxED 35.5→69.4 kcal/dk; **Griffin Airwave (PMID 34308125, n=9.009):** DASH-sonrası ana-etki p=0.209, aracılık p<0.001.
- **K5b:** Gibney/Astrup ekseninde birincil Fig/Tab vuruşu YOK (tümü D0-görüş); en güçlü dolaylı vuruş Hall-RCT ikincil-atfı. Levavi 2025 PMID-borçlu → deftere girmedi (1154).
- **Falsifikatör:** iki kol da üretilmedi — ED-eşleşmiş ward-UPF-pozitifi yok; enerji-ayarında sıfırlanan prospektif de yok (UKB enerji-boşluğu yüzünden). H01 ne öldü ne bağımsız-sürücü oldu → proksimal mediatör kalır (1155). Z-skorları değişmedi (H01/H06/H28 kartı yok; envanter satırı aynen).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ⚠️ **KISMEN** | Robinson-moderasyonu destekliyor ama Barros/Gama faktöriyel-null + formal-mediation hiçbir yerde yok → "sönme" değil "ayrıştırılamama" çıktı |
| Ö2 | ✅ **TUTTU** | Tekil CSOD-pozitifi dışında izolasyon-kanıtı yok; kilo-RCT boşluğu sürüyor |
| Ö3 | ❌ **YANLIŞ** | Üç kohort da ayar-dayanıklı; enerji-sönümü görülmedi (UKB enerji-boşluğu ile) — en çok yanlış çıkmasını beklediğim Ö1 değil Ö3 oldu |
| Ö4 | ✅ **TUTTU** | Ludwig/Forde/Griffin + Hall-sergi; Levavi PMID-borcu yüzünden sayılmadı |
| Ö5 | ✅ **TUTTU** | Ampirik Fig-vuruşu yok; en güçlü eleştiri ikincil-atıf düzeyinde |
| En çok yanlış çıkmasını beklediğim | Ö1 | Korkum boşa değil ama yanlış yerde: ED-moderasyonu gerçek, fakat kohort-ayarı direndi |
| Kendi hatam | Plandaki Robinson PMID'im (42746688) YANLIŞTI (inme-hemşirelik kaydı) | L1 işçisi EXT_ID ile düzeltti (42746678); Europe PMC batch-doğrulamasında 25/25 tuttu |

## 4. YENİ İDDİALAR (1150+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1150 | Robinson ED-moderasyon: 0.71 vs 0.02; B=1.09; mediation YOK | D1/E1 | katkılı (ED-moderasyonlu) | kanıtlı |
| 1151 | Barros/Gama 2x2: alım-null + insülin-UPF-ana-etki (keşifsel) | D1/E1 | katkılı + etkisiz | kanıtlı (kısmi-Fig) |
| 1152 | Fazzino-CSOD tekil + HPF-RCT yokluğu | D3/E1 | korele / necessary (negatif) | olası |
| 1153 | SUN/NutriNet/UKB ayar-dayanıklı; UKB enerji-boşluğu | D3z/E1 | korele | kanıtlı |
| 1154 | Ludwig/Forde/Griffin + NOVA-D0 (Levavi borçlu, girmedi) | D1+D3/D0 | korele (aleyhte-sentez) | olası |
| 1155 | T285 kapanış: H01 bağımsızlık daraldı, mediatör kalır | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA betiği çalıştırılmadı; 1150-1155 sayıları birincil Fig/Tab'lardan (Robinson-kilo/yeme-hızı + Barros/Gama-mutlak-değerler Fig-borçlu, kayıtlarda işaretli). VA-180/VA-167 raporu yok (açık VA) → alıntılanmadı. Rapor-CSV kuralı işletilmedi (VA raporuna dokunulmadı). Peer-7-kayıt (f9defe7) alıntılanmadı.

## 5. AÇILAN BORÇLAR
- (swarm dönüşünde; yeni VA açılmayacak ilkesi — borç VA-180/VA-167/VA-188'e not düşülür)
- Sınır notu: f9defe7'deki 7 peer kaydı (Page/Luo bireysel + L1/L2/L3-arama + K5-aleyhte + K5b-envanter) bu turun hükümlerine girmez; sayısal çakışmada Fig-düzeyinde yeniden-doğrulama şartıyla ana-oturum kararı gerekir.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py --check`; `python -m pytest tests/ -q`; `kontrol.ps1` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı.
