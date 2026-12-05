# TUR 310: VA-162 — ANTİBİYOTİK ZAMAN-SERİSİ + H17 ZAMAN-KAPISI

`#VA-162` `#H17` `#antibiyotik` `#erken-maruziyet`

**Tarih:** 2026-11-04
**Hedef:** VA-162 — T246 H17-kapanışının açık-kalanı: (a) antibiyotik tüketim-serileri (tıbbi-reçete + veteriner-tonaj + gıda-kalıntısı), (b) erken-pencere prospektif kohortlar (kurs-sayısı/DDD doz-yanıtlı), (c) H17 popülasyon-atfedilebilir-riski kurulabilirliği. Z1/Z2 zaman-kapısı turu (tetikleyici adayı sınanmaz).
**Kullanılan operasyonel tanımlar:** Antibiyotik-maruziyet (tanimlar.md, T246) + aşağıda 2 tur-kapsamlı tanım (okuma ÖNCESİ).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK. H-kartı YOK (çerçeve-sorusu; envanter değişmez). Peer dosya/kayıtlarına dokunulmayacak. T246 omurga kayıtları yeniden okunmaz.
**İlgili iddialar:** T246 bloğu 966–971 + Ç-36 · yeni 1241+.

---

## 0. TUR-KAPSAMLI OPERASYONEL TANIMLAR (okuma öncesi)

### Erken-pencere
- **Operasyonel tanım:** Doğumdan itibaren ilk maruziyet-penceresi: neonatal (0–28g) / bebeklik (0–6ay, 6–24ay) / erken-çocukluk (2–5y) — ayrı bantlar, tek torbada değil.
- **Ölçüm:** Pencere-başına kurs-sayısı + toplam-gün; pencere belirtilmeden erken-maruziyet hükmü kurulmaz.

### Doz-birimi
- **Operasyonel tanım:** Reçete-kursu-sayısı (birincil) / DDD (yetişkin-eşdeğeri, çocukta şerhli) / kurs-günü; kalıntı-vekil = gıda-ölçümlü kalıntı-düzeyi (varsa).
- **Ölçüm:** Birim + payda (kişi-yıl) + yaş-standardizasyonu; veteriner-tonaj insan-dozuna çevrilmez (evren-ayrı notu).
- **Hüküm kuralı:** Doz-birimi belirtilmeden doz-yanıt hükmü kurulmaz; kalıntı-kolu ölçüm-yokluğunda `olası/veri yok` tavanında kalır.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 2'de yazıldı, aynen)

### Ö1 — Pediatrik antibiyotik-reçetesi 1980s→2000s artar · güven: orta-yüksek (%60) · doğrulama ölçütü: ulusal-reçete-serisi Fig/Tab hücresi
### Ö2 — Artış obezite-kırılmasını ÖNCELER · güven: orta-düşük (%40) · doğrulama ölçütü: kırılma-yılı vs reçete-dönüm-noktası
### Ö3 — Veteriner/gıda-kalıntı kolu veri-yokluğunda kapanır · güven: orta-yüksek (%60) · doğrulama ölçütü: kalıntı-serisi yokluğu (kayıtlı arama-sonucu)
### Ö4 — Aleyhte BULUNACAK: ayarlı-kohort-null VEYA doz-yanıt-yok · güven: orta-yüksek (%60) · doğrulama ölçütü: K5a/K5b ayrı geçişte ≥1 Fig-kaydı
### Ö5 — Endikasyon-karışması (enfeksiyon-eğilimi) tavanı bireysel-atfı öldürür · güven: orta (%55) · doğrulama ölçütü: kardeş/negatif-kontrol-tasarımı + D3z-tavanı notu
### En çok yanlış çıkmasını beklediğim: Ö2 — reçete-serisi kırılmayı izleyebilir (bakım-erişim-genişlemesi karıştırıcısı).
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: Ulusal antibiyotik-serisi flat/azalan çıkarsa veya doz-ayarlı-kohort null verirse → "antibiyotik-sürücüsü" ÖLÜR (H17 zaman-koluna daralır). Tersi (önden-artış + doz-yanıtlı-prospektif): zaman-kapısı açılır.

---

## 2. LİTERATÜR (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(antibiotic) AND TITLE_ABS:(consumption OR prescription OR sales) AND TITLE_ABS:(trend OR secular OR "time series")` | — | — |
| L2 | `TITLE_ABS:(antibiotic*) AND TITLE_ABS:(obesity OR "weight gain" OR BMI) AND TITLE_ABS:(child* OR infant OR early) AND TITLE_ABS:(prospective OR cohort)` | — | — |
| K5a | `TITLE_ABS:(antibiotic*) AND TITLE_ABS:(obesity OR "weight gain" OR BMI) AND TITLE_ABS:(null OR "no association" OR "dose-response" OR "no effect")` | — | — |
| K5b | `TITLE_ABS:(antibiotic*) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(indication OR confounding OR sibling OR "negative control")` | — | — |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir. T246 omurgası yeniden okunmaz.

### 2.2 Tüketim/reçete zaman-serisi (L1)
- **Elli 2026 Lombardy (PMID 42203922, D9/E4, 148.5M reçete, 2000–24):** %33.7 → %32–35 stabil → %22 (2021) → %29.6 rebound; dönümler 2018-FQ + 2020-COVID; kombine-penisilin %15.7→%36.6; çocuk Access>Watch. Veteriner YOK (1243).
- **Trinh 2026 (PMID 42313421, D9/E4, ~5.5M çocuk, ITS):** Mart-2020 −%45/−%53 + rebound; Norveç geniş-spektrum-oran +%20 (0–1y +%51); Japonya bazal 120–200/1000/ay vs Norveç 10–20 (1243).
- **Lim 2026 (PMID 42180297, D9/E4, Malezya satış):** DDD CAGR −%0.25 ns; Access %56 (<WHO %60) (1243).
- Kayıtlar: `va162-2026-elli-lombardia.md` · `va162-2026-trinh-pediatrik.md` · `va162-2026-lim-malezya.md`.

### 2.3 Erken-pencere prospektif kohortlar (L2)
- **Goodwin 2026 (PMID 42449280, D3/E1, n=10.4k):** 0–24ay aOR 1.362 + reçete-başına 1.058 (p-trend .0001); kategorik non-monoton (8-kolu dip); prenatal null (1244).
- **Sing 2026 (PMID 42165540, D3/E1, n=428, alerji-seçilimli):** geniş ≥3 AIVH 3.36/PH 3.29 ama 2-kurs > ≥3 (non-monoton); ref-hücre n=4; enfeksiyon-kovaryatı en-iyi (1244).
- **Chelimo 2020 (PMID 31968112, D3/E1, n=5.1k):** ayarlı zBMI eşik+plato (1–3 ns → >9: 1.08; >9 obezite aOR 2.41); gebelik-dispensing +0.12; enfeksiyon-sayısı YOK (1244).
- Kayıtlar: `va162-2026-goodwin-bradford.md` · `va162-2026-sing-atopy-trajektori.md` · `va162-2020-chelimotekrar-doz.md`.

### 2.4 K5 aleyhte + falsifikatör hükmü
- **K5a-null (3 kayıt, D3):** Leong 2020 (PMID 31968118, n=150k + 6.2k-kardeş + 522-ikiz): popülasyon-doz 1.04–1.11 → kardeş 0.95/1.02 + ikiz 0.91 TÜMÜ null. Gerber (PMID 27002447, n=38.5k + 46-ikiz): doz non-monoton-ters; ikiz −0.09 p=.30. Sejersen (PMID 31891142, n=661, diary+DXA): BMI-z −0.06 p=.33; doz −0.02 p=.58; DXA null (1245).
- **K5b-endikasyon (3 kayıt):** Leong-tasarım-yönü (aynı PMID): prekonsepsiyon-negatif-kontrol popülasyonda null + sibling-tam-sönümlenme. Jess 2019 (PMID 31395930, DNBC prenatal): genel/dar-spektrum/doz null + 7→11 sönümlenme. Li 2020 TASLAK (PMID 31804609): ilaç 0.97 null vs enfeksiyon 1.09 (hükümsüz — Fig-borcu) (1246).
- **Falsifikatör hükmü:** ÜRETİLDİ (her iki kolu da) — seri flat/azalan + dönümler kırılma-sonrası; doz-merdivenleri sibling-sabit-etkide sönüyor; DXA-üçgeni null. "Antibiyotik-sürücüsü" ÖLDÜ. Killer-tersi BULUNAMADI (1247).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 (pediatrik reçete artar) | ❌ **YANLIŞ** | Seriler düz/azalan + COVID-çukuru; 2018/2020 dönümleri kırılmadan ~40yıl sonra |
| Ö2 (önceler) | ❌ **YANLIŞ** | Monoton-artış yok; dönüm-noktaları kırılma-sonrası |
| Ö3 (veteriner/kalıntı kapanır) | ✅ **TUTTU** | Üç seride de veteriner YOK |
| Ö4 (aleyhte bulunacak) | ✅ **TUTTU** | Kardeş/ikiz-null + doz-null + DXA-null + endikasyon-ayrışması |
| Ö5 (endikasyon-tavanı) | ✅ **TUTTU** | Maternal-BMI + enfeksiyon-doğrudan-ölçümü yok; Li-taslak ilaç-null/enfeksiyon-pozitif |
| En çok yanlış çıkmasını beklediğim | Ö2 | Korkum gerçekleşti — reçete-serisi kırılmayı izlemiyor, dönem-çukurları var |
| Kendi hatam | — | Bu turda plan-PMID hatası yok (12/12 batch-doğrulandı); sıra-disiplini korundu (disk max 1242 → 1243+) |

## 4. YENİ İDDİALAR (1243-1247; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1243 | Tüketim-serilerinde monoton-artış yok | D9/E4 | korele | kanıtlı |
| 1244 | Kohort-merdivenleri sibling-sönümlü | D3/E1 | korele | kanıtlı |
| 1245 | K5a prospektif-null (DXA-üçgenli) | D3/E1 | korele (aleyhte) | kanıtlı (taslak-hariç) |
| 1246 | K5b ilaç-null/enfeksiyon-pozitif ayrışması | D3+D4/E1 | korele (aleyhte) | kanıtlı (taslak-yönü-hariç) |
| 1247 | T310 kapanış: antibiyotik-sürücüsü öldü | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA-162'ye betik/rapor YOK (stale borcu yok); sayılar birincil Fig/Tab'lardan; T246 omurgasına dokunulmadı (yalnız bağlandı). Peer kayıtlarına/dosyalarına dokunulmadı (s01-2-T311 + 1241-1242 ayrık). NOT: Leong PMID 31968118 K5a-doz-null ve K5b-tasarım-yönü kayıtlarında ortak — ledger'da tek künye (1244/1246), tur §2'de çift-açı notu.

## 5. AÇILAN BORÇLAR
- Yeni VA YOK ilkesi — borç VA-162'ye not düşülür.

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py`; `python -m pytest tests/ -q`; `kontrol.ps1 -Yeni <yeni-nolar>` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı. Tur-sayısı T310; defter-sıra-çakışması kapanışta diskten kontrol edilir.
