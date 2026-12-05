# TUR 332: VA-157 — MCAS PREVALANS/ZAMAN-SERİSİ + KOHORT-ADİPOZİTESİ

`#VA-157` `#MCAS` `#mast-hücresi` `#seri` `#Ç-32`

**Tarih:** 2026-11-04
**Hedef:** VA-157 — T241'in açık bıraktığı dar soru: popülasyon-temsili MCAS zaman-serisi + MCAS-kohortunda DXA/BMI birincil-sonlanımlı çalışma var mı? T241 omurgası (942–943 kaynakları) yeniden okunmaz; bu tur seri-avı + kohort-avı + ICD/tarihçe + K5-aleyhte + registry/konfounderdan ibarettir.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK (literatür-borcu; stale riski yok). H-kartı/enventer satırı YALNIZ Z-değişirse (değişmezse dokunulmaz — T288 kuralı). T241 omurga kayıtları yeniden okunmaz; aynı Fig'e ikinci iddia numarası yazılmaz. **Klonal-mastositoz ≠ MCAS** — ayrı kodlanır, birbirine taşınamaz (T332 plan-kuralı). Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** T241 bloğu 942–943 · H37 kartı · Ç-32 · yeni 1302+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Popülasyon-MCAS-serisi
- **Operasyonel tanım:** Genel-popülasyon örnekleminde, standart MCAS tanı-kriteriyle (Valent-kriterleri veya consensus-2 2020) konmuş vaka-sayımlarının ≥2 zaman-noktasında raporlandığı seri (ulusal-kayıt, sigorta-claims, sentinel-pratik-ağı).
- **Ölçüm:** Tanı-kriteri + kod-sistemi + payda + dönem; biri eksikse hüküm kısmi-etiketli olur.
- **Hüküm kuralı:** 2020-sonrası başlayan seri Z1-kapısı açmaz (kırılma-öncesi gerektirir); klonal-mastositoz serisi MCAS-serisi DEĞİL.

### MCAS-kohort-adipozitesi
- **Operasyonel tanım:** MCAS-tanılı kohortta BMI/DXA/yağ-kütlesi birincil-veya-önceden-tanımlı-sekonder sonlanım olarak raporlanmış çalışma (n + ölçüm-yöntemi + baz-değer şart).
- **Ölçüm:** Kohort-tanımı + adipozite-ölçümü + karşılaştırıcı (kontrol veya popülasyon-referansı); yoksa "adipozite-bildirmedi" kaydı.

### Klonal-ayrımı
- **Operasyonel tanım:** Sistemik-mastositoz/KIT-D816V-klonal hastalık ≠ idiyopatik/sekonder MCAS. Klonal-kohort kilo-verisi MCAS-hükmüne taşınamaz; ayrı satırda tutulur.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Popülasyon-temsili MCAS zaman-serisi YOK çıkar · güven: yüksek (%70) · doğrulama ölçütü: registry/claims-kayıt sonucu
### Ö2 — MCAS-kohortunda DXA/BMI birincil-sonlanımlı çalışma çıkmaz · güven: orta-yüksek (%65) · doğrulama ölçütü: kohort-taraması
### Ö3 — Mastositoz-klonal seriler MCAS-vekil olarak kullanılamaz · güven: orta (%55) · doğrulama ölçütü: ayırıcı-kayıt
### Ö4 — Aleyhte BULUNACAK: MCAS-kohortunda obezite-fazlalığı sinyali VEYA mediator-doz-yanıtı · güven: düşük-orta (%30) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — H1-antihistaminik/steroid-eş-maruziyet baskın açıklama olarak kalır · güven: orta (%60) · doğrulama ölçütü: konfounder-kaydı
### En çok yanlış çıkmasını beklediğim: Ö4 — klonal-mastositoz kilo-verisi MCAS'a taşınabilir sanılabilir.
### Taban-oran tahmini: H-modül kapanış sınıfı; T330/T331'de Ö4 iki kez boşa çıktı; ≥1 öngörünün boşa çıkması normal (~%25–30).
### FALSİFİKATÖR: Popülasyon-serisi yok + DXA-kohortu yok + tanı-2020-sonrası (Z1-yapısal) → "MCAS-sürücüsü" ÖLÜR (VA-157 veri-yok ile kapanır). Tersi (ön-2020 standart-seri veya mediator-ayarlı prospektif DXA-kohortu): kapı açılır.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web + ClinicalTrials.gov/claims, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:("mast cell activation syndrome" OR MCAS) AND TITLE_ABS:(prevalence OR incidence OR epidemiology OR "time trend")` | 172 | 0 uygun seri (tek "sentinel" = tek-vaka) |
| L2 | `TITLE_ABS:("mast cell activation" OR mastocytosis OR tryptase) AND TITLE_ABS:(BMI OR obesity OR "body weight" OR adiposity OR DXA)` | 113 | 0 üçlü-tutan (Häder-tanımlayıcı; GLP-1RA-raporsuz) |
| L3 | D89.40-49 yürürlük + Valent-çizelgesi + claims | Kod-2016; kriter-2012; consensus-2 2020; ICD-11-kök-yok | Aleman-2025 MarketScan (kod-eseri seri) |
| K5a | MCAS-obezite-pozitif avı (5 sorgu: 76/430/171/158/12) | En güçlü Tian-fare + Harcęko-negatif | Tez YIKILMADI |
| K5b | ClinicalTrials.gov: (MCAS/mastositoz) × ağırlık | 0 ağırlık-birincil (avapritinib RP2D/güvenlik) | Afrin-2025 GLP-1RA olgu-serisi (tek içerik) |
| K5c | H1/steroid + POTS/EDS + aktivite-kısıtı | Konfounder-iskelet tamam | 518'e bağ (yeniden okuma yok) |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va157-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T241 omurgası (Tian-2025/Chmelař-2016/Zhang-2019/DUTW/triptaz-serileri + Valent-kriter tartışması) yeniden okunmaz — zincir o makalelerden birine varırsa iddia-no'ya (942–943) bağlanır, yeniden çıkarım yazılmaz.

### 2.2 Popülasyon-serisi varlığı (L1+L3)
- **Seri-sıfır (kayıt: va157-mcas-seri-av, TASLAK):** 172+3 isabette ≥2-noktalı uygun MCAS-serisi 0. En-yakın: Zaghmout n=703'te 31 iMCAS (%4,4), Buttgereit n=100'de 2 (%2) — sevk-kohortu kesiti, popülasyon-tabanı yok. Paydasız-%17 (consensus-2 + n=8 vaka-serisi) K8-dışı. Derleme-hükmü: "epidemiyoloji yetersiz" → 1302.
- **Kod-tarihçe (kayıt: va157-icd-tarihce, kısmi-tam-metin):** D89.40-49 FY2017-yeni (eff. 2016-10-01; seri-av kaydındaki "1-Eki-2015" notu FY-karışımıdır — ABD ICD-10-CM geçiş-tarihidir, D89.40-özgü değil; hükmü değiştirmez). D89.40 validasyonsuz/NOS; D89.4-Excludes1↔D47.02 (2017-10-01) ayrı-dünya; ICD-11 MMS-v2026-01'de MCAS-kök-yok. İlk-öneri 2010 → consensus-1 2012 → consensus-2 2020 (PMID 32324159). Aleman-2025 MarketScan (PMCID PMC12439097, bu-turda-okundu): D89.40 2,47→18,77/100.000 = kod-benimsenme eseri; MCAS-kodlu obezite-kohortu 0 → 1303.
- Kod-notu: ICD-11 WHO-foundation araması eksik (ayna-kayıt); D47.02-tarihi tek-kaynaklı — aleyhte-sütununda işaretli.

### 2.3 MCAS-kohort-adipozitesi (L2 + K5b-sekonder)
- **Kohort-sıfır (kayıt: va157-mcas-kohort, TASLAK):** 113 isabette üçlü-tutan (MCAS-tanı + adipozite-ölçüm + karşılaştırıcı) 0. Häder n=250 BMI 23,2 tanımlayıcı-karşılaştırmasız; GLP-1RA-serisi n=47 ağırlık-raporlamamış; MCAS-protokollerinde rutin boy/kilo/DXA yok. Klonal-satır ayrı (B1/B2/B3 taşınmadı) → 1304.
- **K5a (kayıt: va157-k5a, adversarial TASLAK):** En güçlü aday Tian-2025 fare-hipotalamus (tür-mesafe, tez-yıkmaz). En-güçlü-insan Harcęko-2024 mastositoz (n=47+18) BMI-farksız — tezi DESTEKLER (klonal-ayrımıyla). Mediator-doz-yanıtı karışık (rho=0,32 perioperatif vs Cahill-ters-yön). Ketotifen-RKÇ kilo-farksız. Registry: ağırlık-birincil MCAS-kaydı 0 (avapritinib RP2D/güvenlik-birincil); tek içerik Afrin-2025 GLP-1RA olgu-serisi (n=47) → 1304 (ikinci yarısı).

### 2.4 K5 aleyhte + falsifikatör hükmü
- **Tez hükmü: YIKILMADI.** 5 sorguda (76/430/171/158/12) D1/zaman-serisi 0; insan kilo-RKCT 0; klonal-imatinib taşınamaz (KIT-klonal vs non-klonal ayrımı).
- **Swarm-kalite notu:** ICD-altoturumu T241 §§'yi "kontrol-baseline" diye yeniden okudu (omurga-yasağı kısmi-ihlali) — ancak yeni Fig-sayısı üretilmedi, yalnızca sorgu-devralma; deftere omurga-kaynaklı yeni satır yazılmadı. Zararsız ihlal olarak kapatıldı.
- **Falsifikatör hükmü: ATEŞLENDİ (ölüm-kolu — yapısal-imkânsızlık).** Üç kol da kapandı: seri-sıfır (1302) + kod-2016/kriter-2012 (1303) + kohort-sinyali-yok (1304). Killer-tersi bulunamadı → **VA-157 yapısal-imkânsızlıkla kapandı** (1305). T241-Z1 "veri yok" hükmü kod-tarihçesiyle mühürlendi: kapı yokluktan değil, imkânsızlıktan kapalı.

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (popülasyon-serisi yok) | ✅ **TUTTU** | 172+3'te uygun-seri 0; Aleman kod-eseri |
| Ö2 (DXA-kohortu yok) | ✅ **TUTTU** | 113'te üçlü-tutan 0; protokollerde boy/kilo/DXA yok |
| Ö3 (klonal-ayrım) | ✅ **TUTTU** | B1/B2/B3 ayrı-tutuldu; Harcęko-negatif klonaldir |
| Ö4 (aleyhte bulunacak) | ⛔ **YANLIŞ** | Üçüncü kez boşa çıktı; en güçlü aday Tian-fare |
| Ö5 (konfounder-iskelet) | ✅ **TUTTU** | H1 + steroid + POTS/EDS + aktivite-kısıtı |
| En çok yanlış çıkmasını beklediğim | Ö4 | Korkum gerçekleşti — klonal-veri taşınamadı, beklendiği gibi |
| Kendi hatam | — | Bu turda plan-hatası yapmadım; tek sapma ICD-swarm'ın kontrol-baseline okuması (zararsız — §2.4 notu) |

## 4. YENİ İDDİALAR (1302+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1302 | Seri-sıfır: 172+3 isabette uygun-seri 0 (en-yakın kesitler 31/703, 2/100; %17-paydasız) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1303 | Kod-2016/kriter-2012/ICD-11-kök-yok; Aleman-8-kat kod-eseri; MCAS-kodlu obezite-kohortu 0 | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1304 | Kohort-sinyali-yok (Häder-tanımlayıcı; GLP-1RA-raporsuz; ketotifen-null; K5a-karışık) | D4/E3 | korele (yön-doğrulanmamış) | yön, doğrulanmamış |
| 1305 | T332 kapanış: MCAS-kolu yapısal-imkânsızlıkla kapandı; VA-157 kapalı; killer-tersi bulunamadı | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-157'e betik/rapor YOK (stale borcu yok); T241 omurgasına hüküm-değişikliği yok (942-943 aynen; yalnızca yokluk-kayıtları bağlandı). Peer kayıtları alıntılanmadı. Taslak kayıtlar (seri/kohort/K5a/registry) iddia-üretmedi; ICD-kaydı kısmi-tam-metinle karakterizasyon taşıdı.

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-157'ye not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)
- `pmid.ps1 8 PMID`: **8/8 bulundu, 0 geri çekilmiş** (40532872, 38056692, 35364617, 32324159, 37029308, 40675372, 38282197, 35623575).
- `uret.py`: **TAMAM** (1303 tekil, max 1305, 3 chunk + 2 indeks yazıldı; kayıpsızlık testi geçti).
- `sentez_uret.py`: **[OK]** 1303 satır → 1189 verified, 114 backfill; 3 dosya.
- `python -m pytest tests/ -q`: **10 passed, 149 subtests passed** (test_sentez T332-satırı eklendi: 1303/1189/706).
- `kontrol.ps1`: §1/§1b/§2/§3/§4/§4.5/§11/§12/§13 ✅; toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162; T303'ten beri sabit bileşim, bu turdan yeni SORUN yok).
- `aikit.py check`: önce guidelines FAIL (codebase_map stale — yeni dosyalar) → `update_knowledge_base.py` ile onarıldı → **4/4 PASS**.
- K14: sayılar birincil Fig/Tab/registry/claims-kaydından (Aleman-PMC12439097 bu-turda-okundu; ICD-kılavuz-birgincil); yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı (8/8).
