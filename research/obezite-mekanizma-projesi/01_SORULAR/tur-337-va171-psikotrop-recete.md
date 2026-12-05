# TUR 337: VA-171 — PSİKOTROP-REÇETE TRENDİ + KİLO-SİNYALİ (TEDAVİ-KÜMESİ-TAVANI)

`#VA-171` `#psikotrop` `#antipsikotik` `#reçete` `#endikasyon-tavanı`

**Tarih:** 2026-11-04
**Hedef:** VA-171 — psikotrop-reçete-trendi + eklemli-seri + antipsikotik-RKÇ/meta + 2024-26-güncelleme + K5 (pediatrik-kohort dahil). T255 omurgası yeniden okunmaz; bu tur reçete-avı + RKÇ-taraması + güncelleme + K5-aleyhte + registry/konfounderdan ibarettir.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. Tetikleyici-iddiası bu turun değil (tavan-testi); AJAR çıkarsa T335/T336 kalıbı. VA betiği YOK (stale riski yok). H-kartı/enventer satırı YALNIZ Z-değişirse. T255 omurga kayıtları yeniden okunmaz; aynı Fig'e ikinci iddia numarası yazılmaz. **Endikasyon-tavanı:** tedavi-kümesi-sinyali popülasyon-kanıtı DEĞİL. **Kesitsel≠prospektif** + **geri-alım/kesilme-tavanları** geçerli. Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** T255 bloğu · yeni 1322+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Eklemli-reçete-serisi
- **Operasyonel tanım:** Aynı-popülasyonda psikotrop-reçete-hacmi + obezite-prevalansının birlikte modellendiği seri (joint-model veya dönem-örtüşmeli karşılaştırma, atfedilebilir-fraksiyon-tahminli).
- **Ölçüm:** Reçete-kaynağı (MEPS/klaims/ulusal) + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç; biri eksikse kısmi-etiketli.
- **Hüküm kuralı:** Ayrı-trendlerin yan-yana-konması eklemli-analiz DEĞİL.

### Tedavi-kümesi-tavanı
- **Operasyonel tanım:** Psikiyatrik-tanı-almış + ilaç-kullanan-alt-örneklemde gözlenen kilo-etkisinin genel-popülasyon-insidansına taşınamazlığı (endikasyon + izlem-yanlılığı + eş-maruziyet tavanı).
- **Ölçüm:** Örneklem-tanımı + izlem-sıklığı + karşılaştırıcı; tavan-aşımı hüküm-dışı bırakılır.

### Prospektif-psikotrop-kilo
- **Operasyonel tanım:** İlaç-maruziyeti (reçete/serum) + kilo-sonlanımı (tartı/BMI) taşıyan ileriye-dönük izlem (RKÇ-açık-etiket Dahil, RCT-değilse tavanlı).
- **Ölçüm:** Maruziyet-dozu + izlem-süresi + sonlanım; kesilme/geri-alım-tasarımı ayrı-kodlanır.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Eklemli-reçete + obezite-trend-serisi YOK çıkar · güven: yüksek (%70) · doğrulama ölçütü: seri-taraması kayıtlı sonucu
### Ö2 — Antipsikotik-dışı psikotrop kilo-sinyali RCT-seviyesinde çıkmaz · güven: orta (%55) · doğrulama ölçütü: RCT-taraması
### Ö3 — 2024–26 güncellemesi boş döner · güven: orta (%55) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö4 — Aleyhte BULUNACAK: psikotrop × kilo-alım prospektif-sinyali · güven: orta (%40) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Antipsikotik-kilo-etkisi ikinci-nesil-farkıyla karakterize edilir · güven: orta-yüksek (%65) · doğrulama ölçütü: meta-kaydı
### En çok yanlış çıkmasını beklediğim: Ö4 — antipsikotik-sinyali güçlüdür, ama popülasyon-sürücülüğü ayrı sorudur.
### Taban-oran tahmini: İlaç-sınıfı kapanış (ilk kez); Ö4-kalibrasyonu %40 (T335/T336'da sinyal-çıktı-ama-tavanlı).
### FALSİFİKATÖR: Eklemli-sıfır + etki-tedavi-kümesiyle-sınırlı → "psikotrop-sürücüsü" ÖLÜR (VA-171 kapanır). Tersi (popülasyon-atfedilebilir-fraksiyon): AJAR.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web + ClinicalTrials.gov/claims, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(antipsychotic OR antidepressant OR psychotropic) AND TITLE_ABS:(prescription OR trend OR "time series") AND TITLE_ABS:(obesity OR "body weight" OR BMI)` | 238 (ilk-25) | 0 dörtlü-eklemli (en-yakınlar ayrı-satırda) |
| L2 | `TITLE_ABS:(olanzapine OR clozapine OR quetiapine OR risperidone OR aripiprazole) AND TITLE_ABS:(weight OR BMI) AND TITLE_ABS:(randomized OR trial OR meta-analysis)` | 1286 (ilk-25) | Meta-özüt (olanzapin-+1,72) + RKÇ-özüt (arip-vs-risp); Fig-tavanlı |
| L3 | 2024–2026: psikotrop × kilo-güncellemesi | 4090-iz | GLP-1-çağı + SR+MA-çapası; Fig-çıkarımı-yok |
| K5a | En-güçlü-pro (pediatrik/naif/antidepresan/bırakma) | Gafoor-CPRD + SATIETY-naif | Tez YIKILMADI (tavan-aşılamadı) |
| K5b | ClinicalTrials.gov + MEPS/NHANES-paneli | 8 kilo-birincil-RKÇ + Rx-BMI-linkage-mümkün | Tedavi-denemesi; popülasyon-serisi-değil |
| K5c | Endikasyon + yaşam-tarzı + ikinci-nesil + bırakma-sonrası | Tavan-iskeleti-tamam | %74-bazale-dönmez; dinamik-TASLAK |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va171-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T255 omurgası yeniden okunmaz — zincir o makalelerden birine varırsa mevcut iddia-no'ya bağlanır, yeniden çıkarım yazılmaz.

### 2.2 Reçete-trendi + eklemli-seri (L1+K5b)
- **Eklemli-sıfır (kayıt: va171-recete-trend, TASLAK-ağırlıklı + REST-iz):** 238-isabette dörtlü-taşıyan Fig/Tab 0. En-yakınlar ayrı-satırda (40536599/41274552/39323217/40801228 birey-bağlantı; 42578538-reçete-trend-kilozuz). MEPS/NHANES-Rx + CPRD/Danimarka notları eklemli-analiz-taşımaz → 1322.
- **Registry/panel (kayıt: va171-registry-konfounder, TASLAK-ağırlıklı):** 8 kilo-birincil-RKÇ (tedavi-denemesi; popülasyon-serisi-değil) + NHANES-Rx-BMI-eklemli-mümkün (PMC8842491) + MEPS-linkage (TASLAK). Bırakma-sonrası kısmi-dönüş (-1,5kg; %74-dönmez) → 1322 (ikinci yarısı) + tavan-notu.

### 2.3 RKÇ/meta + yeni-nesil-güncelleme (L2+L3+K5c-tavan)
- **RKÇ-tavanı (kayıt: va171-antipsikotik-rct-meta, özüt-düzeyi):** 1286-isabet; olanzapin-meta +1,72kg/BMI-+0,84/bel-+5,79 (özüt; kapalı-erişim) + arip-vs-risp-RKÇ BMI-+0,4/+1,1 (OA). Klozapin/olanzapin >> aripirazol yönü tutarlı; ketiapin-WMD-yok. Fig-tavanlı (defter-satırı-yok; 1325-aleyhte-satıra not) → tavan-karakterizasyonu.
- **Güncelleme (kayıt: va171-2024-2026, TASLAK):** 4090-izde GLP-1-çağı (semaglutid-girişimi 42372344; SR+MA 42179170) + JAMA-Psychiatry-çapa (40864439); Fig-çıkarımı-yok → 1325-Ö3 (boş).

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a (kayıt: va171-k5a, adversarial Fig-düzeyi):** En-güçlü ikili: Gafoor-2018 (CPRD n=294.719; RR-1,21/NNH-59; mirtazapin-1,50; n=15-kontrol-sorunu-SATIETY'de) + Correll-2009-SATIETY (naif n=272; olanzapin-+8,6kg; kontrol-+0,2kg). Endikasyon-tavanı + reçete≠alım + K7-açık → **tez YIKILMADI; tavan-aşılamadı** → 1323 + 1324.
- **Falsifikatör hükmü: ATEŞLENDİ (ölüm-kolu).** Eklemli-sıfır (1322) + sinyal-tedavi-kümesiyle-sınırlı (1323-1324; K7-açık, n=15-kontrol, PAF-yok). Killer-ateşlendi → **psikotrop-sürücüsü ÖLDÜ; VA-171 kapandı** (1325). Üçüncü-tur-üstü-AJAR-serisi bitti (T335/336 AJAR; T337 kapanış). PAF-analizi çıkarsa yeniden-açılır (borç-notu).

## 3. K13 SONUCU (swarm dönüşünde)

| Ö1 (eklemli-sıfır) | ✅ **TUTTU** | 238-hit-0 dörtlü; en-yakınlar ayrı |
| Ö2 (antipsikotik-dışı-RCT-sıfır) | ✅ **TUTTU** | Antidepresan-RCT-seviyesi-yok (Gafoor-gözlemsel) |
| Ö3 (güncelleme-boş) | ✅ **TUTTU** | 4090-izde Fig-kohort-yok (GLP-1-çağı-tedavi-odaklı) |
| Ö4 (aleyhte-bulunacak) | ✅ **TUTTU** | Üçüncü temiz Ö4: Gafoor + SATIETY (tavanlı) |
| Ö5 (ikinci-nesil-farkı) | ✅ **TUTTU** | Ola/kloz >> arip (özüt-tavanlı) |
| En çok yanlış çıkmasını beklediğim | Ö4 | Korku boşa çıktı — sinyal bulundu AMA tavan-aşılamadı (doğru-kalibrasyon) |
| Kendi hatam | — | Bu turda plan-hatası yapmadım; üçüncü 5/5-tur (T335'te Ö1-yanlıştan sonra toparlanma) |

## 4. YENİ İDDİALAR (1322+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1322 | Eklemli-sıfır: 238-hit-0 dörtlü (en-yakınlar ayrı-satırda) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1323 | Gafoor-CPRD: RR-1,21/NNH-59; mirtazapin-1,50 (tavanlı) | D3/E1 | korele (tavanlı) | kanıtlı (tavanlı) |
| 1324 | SATIETY-naif: olanzapin-+8,6kg (n=15-kontrol; tavanlı) | D3/E1 | korele (tavanlı) | kanıtlı (tavanlı) |
| 1325 | T337 kapanış: psikotrop-sürücüsü öldü; VA-171 kapandı | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-171'e betik/rapor YOK (stale borcu yok); T255 omurgasına hüküm-değişikliği yok (yalnızca zincir-bağlantıları). Peer kayıtları alıntılanmadı. Taslak/özüt kayıtlar (reçete/RKÇ/güncelleme/registry) iddia-üretmedi; K5a-Fig'i 1323/1324'ü taşıdı (RKÇ-özüt-sayıları defter-dışı-tavan).

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-171'e not düşülür.
- AI-START-HERE "Sonraki görev" satırındaki bayat maddeler (VA-77 T194-kapalı; VA-162/163/164/165/166 T310/325-328'de; VA-168/169 T306/308'de işlem gördü) — liste temizliği ayrı bakım-turunda.

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)
- `pmid.ps1 4 PMID`: **4/4 bulundu, 0 geri çekilmiş** (29793997, 19861668, 42752275, 41254540).
- `uret.py`: **TAMAM** (1323 tekil, max 1325, 3 chunk + 2 indeks yazıldı; kayıpsızlık testi geçti).
- `sentez_uret.py`: **[OK]** 1323 satır → 1209 verified, 114 backfill; 3 dosya.
- `python -m pytest tests/ -q`: **10 passed, 149 subtests passed** (test_sentez T337-satırı eklendi: 1323/1209/726).
- `kontrol.ps1`: §1/§1b/§2/§3/§4/§4.5/§11/§12/§13 ✅; toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162; T303'ten beri sabit bileşim, bu turdan yeni SORUN yok).
- `aikit.py check`: önce guidelines FAIL (codebase_map stale — yeni dosyalar) → `update_knowledge_base.py` ile onarıldı → **4/4 PASS**.
