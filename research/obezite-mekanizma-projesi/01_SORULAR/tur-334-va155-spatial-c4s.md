# TUR 334: VA-155 — AgRP-PNN C4S SPATIAL-MAPPING COĞRAFYASI

`#VA-155` `#PNN` `#C4S` `#spatial` `#H31`

**Tarih:** 2026-11-04
**Hedef:** VA-155 — AgRP-çevresi C4S-skarı gerçekten AgRP-spesifik mi, yoksa yaygın-bir-matris-paterni mi? T239/T240 omurgası (Beddows-WFA, Alonge-tandem-MS, bulk-sülfasyon) yeniden okunmaz; bu tur spatial-sülfasyon + MALDI-IMS-teknik + Beddows-citedby + K5-aleyhte + ekspresyon-vekil/metodoloji-tavanından ibarettir.
**Kullanılan operasyonel tanımlar:** aşağıda §0 (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. Tetikleyici-iddiası YOK (coğrafya-kapanışı). VA betiği YOK (stale riski yok). H-kartı/enventer satırı YALNIZ Z-değişirse. T239/T240 omurgası yeniden okunmaz; aynı Fig'e ikinci iddia numarası yazılmaz. **WFA≠C4S:** WFA genel-CS-GAG bağlar; C4S-iddiası antikor/MS-ister. **mRNA≠sülfasyon:** CHST-ekspresyonu sülfasyon-kanıtı değildir (proxy-tavanı). Peer dosya/kayıtlarına dokunulmayacak.
**İlgili iddialar:** T239/T240 bloğu · H31 kartı · yeni 1310+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### AgRP-spesifik-C4S
- **Operasyonel tanım:** AgRP-nöron-çevresinde C4S-antikoru veya disakkarit-MS ile gösterilmiş, komşu-çekirdek-kontrollü zenginleşme (AgRP+ vs AgRP− veya ARC vs VMH/DMH/PVN karşılaştırmalı).
- **Ölçüm:** Antikor/MS-yöntemi + karşılaştırıcı-çekirdek + kantitasyon; biri eksikse hüküm kısmi-etiketli olur.
- **Hüküm kuralı:** Yalnız-WFA haritası AgRP-spesifik-C4S-kanıtı DEĞİL (tavan: genel-PNN-yoğunluğu).

### Spatial-sülfasyon
- **Operasyonel tanım:** Doku-kesitinde korunmuş-konumlu 4S/6S-disakkarit veya sülfotransferaz-aktivite ölçümü (MALDI-IMS, LCM-MS, seq-tabanlı-spatial + enzim-histokimyası).
- **Ölçüm:** Konum-çözünürlüğü + disakkarit-türü + kantitasyon-yöntemi; bulk-homojenat bu tanıma girmez.

### WFA-tavanı
- **Operasyonel tanım:** Wisteria-floribunda-aglütinin boyası CS-GAG-genelini işaretler; C4S/S4S-ayrımı yapmaz. WFA-artışı = "PNN-yoğunluğu-arttı", C4S-spesifik-hüküm kurulamaz.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — AgRP-spesifik C4S-haritası YOK çıkar · güven: yüksek (%70) · doğrulama ölçütü: dar-tarama kayıtlı sonucu
### Ö2 — 2024–26 MALDI-IMS/seq-sülfasyon çalışmaları hipotalamik-C4S vermez · güven: orta (%60) · doğrulama ölçütü: tarih-filtreli kayıt
### Ö3 — En-iyi coğrafya Beddows-WFA + Alonge-tandem-MS olarak kalır · güven: orta-yüksek (%65) · doğrulama ölçütü: takip-taraması (omurga yeniden okunmaz)
### Ö4 — Aleyhte BULUNACAK: AgRP-spesifik C4S/S4S-oran haritası veya ARC-dışı C4S-skarı · güven: düşük (%25) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig-kaydı
### Ö5 — S4S-koruyucu/C4S-patojenik ayrımı spatial-düzeyde test-edilmemiş kalır · güven: orta (%55) · doğrulama ölçütü: metodoloji-kaydı
### En çok yanlış çıkmasını beklediğim: Ö4 — spatial-lipidomik patlayabilir.
### Taban-oran tahmini: Coğrafya-kapanış sınıfı (ilk kez); Ö4-kalibrasyonu uygulanır (%25); ≥1 öngörünün boşa çıkması normal (~%25–30).
### FALSİFİKATÖR: AgRP-dışı yaygın-C4S veya uniform-S4S/C4S-oranı → "AgRP-özgül-skar" coğrafyası çöker. Tersi (AgRP-spesifik C4S-haritası): coğrafya mühürlenir, VA-155 kapanır.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:("chondroitin sulfate" OR "perineuronal net" OR aggrecan OR CHST11 OR CHST15) AND TITLE_ABS:(hypothalamus OR AgRP OR arcuate) AND TITLE_ABS:(mapping OR spatial OR distribution OR "single-cell" OR "single-nucleus")` | 4 | 0 üçlü-tutan (Aalling-WFA-ayrı; 3 TASLAK/coğrafya-dışı) |
| L2 | `TITLE_ABS:("imaging mass spectrometry" OR MALDI OR "spatial lipidomics" OR "spatial glycomics") AND TITLE_ABS:(brain OR hypothalamus) AND TITLE_ABS:(sulfation OR "chondroitin" OR "glycosaminoglycan")` (2024–2026) | 2 | 0 (korteks-platform + spatial-sız elendi) |
| L3 | Beddows-2024 cited-by (spatial-takip; WFA-ötesi C4S-antikor/MS) | 54/65 | 0 (sistemik/FSTL1/aynı-lab elendi) |
| K5a | ARC-dışı-C4S / uniform-oran / WFA-C4S-uyumsuzluğu avı (9 sorgu) | 2/5/26/52 | 0 (Kuczynski-WFA; Huang-CA2) |
| K5b | MERFISH/snRNA-ekspresyon-coğrafyası: CHST11/CHST15/ARSB | portal-açılamadı | proxy-tavanı (mRNA≠sülfasyon) |
| K5c | WFA-vs-C4S-antikor-vs-MS metodoloji-tavanı | duvar-kurulu | Beddows-WFA-yorumu tavanlı |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/va155-*.md` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T239/T240 omurgası yeniden okunmaz — zincir o makalelerden birine varırsa mevcut iddia-no'ya bağlanır, yeniden çıkarım yazılmaz.

### 2.2 Spatial-sülfasyon varlığı (L1+L2+L3)
- **Harita-sıfır (kayıt: va155-spatial-sulfasyon-av, TASLAK-ağırlıklı + 1-OA-Fig):** L1 4-hit-0 üçlü. Aalling-2026 (PMID 41371441, PMC12808567 fullTextXML-okundu): dorsal-AgRP + WFA-1,6x + transkript (Chst11/Dsel/Ptprz1) AMA anti-C4S/MS/karşılaştırıcı-kantitasyon YOK → WFA-satırı ayrı (WFA≠C4S). Diğer-3 TASLAK/coğrafya-dışı → 1310.
- **Teknik-takip-sıfır (kayıtlar: va155-maldi-teknik + va155-beddows-citedby, TASLAK):** MALDI-pencere 2-hit-0 (Nigro-korteks, Hirose-spatial-sız). Beddows-citedby 54/65'te spatial-C4S-takip 0 → 1311.

### 2.3 Ekspresyon-vekil + metodoloji-tavanı (K5b + K5c)
- **Vekil-tavanı (kayıt: va155-ekspresyon-metodoloji, TASLAK):** AgRP-Chst11 yalnızca Belmont-Rausch-mRNA-anması; portal-sorguları açılamadı (ABC/HypoMap). mRNA≠sülfasyon tavanı açık. WFA: Härtig/Nadanaka O–O-sülfatsız-tercihi; Belliveau-WFL≠kod; 2B6-stub-only/4C3-domain-seçici → Beddows-tipi WFA→C4S-yorumu YASAK → 1312 (ikinci yarısı).

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a (kayıt: va155-k5a, adversarial TASLAK + Fig-lejant):** 9-sorgu-izinde AgRP-C4S-haritası 0. En-güçlü Kuczynski-2024 (Npy-Acan-bariyeri, WFA/aggrecan — C4S-ölçmez) + Huang-2023 (S4S/C4S-ayrımı hipokampus-CA2 — bölge-uyumsuz). C4S-spesifik-antikor-sorgusu 1-ilgisiz → 1312 (birinci yarısı).
- **Falsifikatör hükmü: İKİ KOL DA ATEŞLENMEDİ — saf-yokluk-kapanışı.** Ne mühürleyen-haritalar (AgRP-spesifik-C4S) ne çürüten-haritalar (yaygın-C4S/uniform-oran) bulunamadı. H31-coğrafyası ne güçlendi ne zayıfladı → **VA-155 veri-yok ile kapandı** (1313). T239/T240-omurgasına hüküm-değişikliği yok.

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (AgRP-spesifik-C4S-haritası yok) | ✅ **TUTTU** | L1 4-hit-0 üçlü; Aalling-WFA-ayrı |
| Ö2 (MALDI-pencere boş) | ✅ **TUTTU** | 2024-26 2-hit-0 hipotalamik-C4S |
| Ö3 (Beddows/Alonge-kalır) | ✅ **TUTTU** | Cited-by 0/54 spatial-C4S-takip |
| Ö4 (aleyhte bulunacak) | ⛔ **YANLIŞ** | Dördüncü kez boşa çıktı; Kuczynski-WFA/Huang-CA2 elendi |
| Ö5 (S4S/C4S-test-edilmedi) | ✅ **TUTTU** | CA2'de var, hipotalamusta yok |
| En çok yanlış çıkmasını beklediğim | Ö4 | |
| Kendi hatam | — | |

## 4. YENİ İDDİALAR (1310+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1310 | Harita-sıfır: 4-hit-0 üçlü (Aalling-WFA-ayrı; 3 TASLAK/coğrafya-dışı) | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1311 | Teknik-takip-sıfır: MALDI 2-hit-0; Beddows-citedby 0/54 | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1312 | Karşı-harita-sıfır: Kuczynski-WFA-değil-C4S; Huang-yanlış-bölge; WFA-duvarı | D9/E4 | korele (yokluk) | kanıtlı (yokluk-dahil) |
| 1313 | T334 kapanış: coğrafya-haritasız; VA-155 kapandı; killer-ikisi-de-ateşlenmedi | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-155'e betik/rapor YOK (stale borcu yok); T239/T240 omurgasına hüküm-değişikliği yok (yalnızca zincir-bağlantıları). Peer kayıtları alıntılanmadı. Taslak kayıtlar (coğrafya/teknik/citedby/K5a/vekil) iddia-üretmedi; Aalling-OA-Fig'i 1310'un WFA-ayrımını taşıdı.

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-155'e not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4 sonuçları)
- `pmid.ps1 9 PMID`: **9/9 bulundu, 0 geri çekilmiş** (41371441, 24561092, 15261112, 12379262, 41760936, 41751780, 39112471, 37279269, 38001338).
- `uret.py`: **TAMAM** (1311 tekil, max 1313, 3 chunk + 2 indeks yazıldı; kayıpsızlık testi geçti).
- `sentez_uret.py`: **[OK]** 1311 satır → 1197 verified, 114 backfill; 3 dosya.
- `python -m pytest tests/ -q`: **10 passed, 149 subtests passed** (test_sentez T334-satırı eklendi: 1311/1197/714).
- `kontrol.ps1`: §1/§1b/§2/§3/§4/§4.5/§11/§12/§13 ✅; toplam **24 SORUN — tamamı tur-dışı ön-borç** (23× §6 VA-RAPOR + K12d-1162; T303'ten beri sabit bileşim, bu turdan yeni SORUN yok).
- `aikit.py check`: önce guidelines FAIL (codebase_map stale — yeni dosyalar) → `update_knowledge_base.py` ile onarıldı → **4/4 PASS**.
