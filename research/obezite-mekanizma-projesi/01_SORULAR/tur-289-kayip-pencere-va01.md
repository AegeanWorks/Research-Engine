# TUR 289: VA-01 — KAYIP ULUSAL PENCERE 1980–88 (ÖLÇÜMLÜ KAYNAK AVI)

`#VA-01` `#Z1` `#pencere` `#olcum`

**Tarih:** 2026-11-04
**Hedef:** VA-01 (kayıp ulusal pencere 1980–88) — 1980–88 obezite eğrisini sabitleyecek ÖLÇÜMLÜ ulusal kaynak var mı? Kaynak-avı turu (tarih-altyapısı). Eleme değil; Z1-tavan hükmü.
**Kullanılan operasyonel tanımlar:** ölçümlü-pencere + öz-bildirim-tavanı (T289, okuma ÖNCESİ yazıldı).
**Kapsam kilidi:** Yeni VA açılmayacak. VA betiği YOK (hesap dalgası kapalı). `veri/dis/` salt-envanter (liste okuması, analiz yok). S01.22 (peer T286) sınır-dışı.
**İlgili iddialar:** VA-02 kırılma-tarihi referansları · T288 bloğu 1162–1166 · yeni 1167+ · VA-01'e not.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — 1980–88 için ulusal-temsili ÖLÇÜMLÜ seri BULUNAMAZ; doldurulan her aday öz-bildirime (D3z) düşer · güven: orta-yüksek (%65) · doğrulama ölçütü: taramada ölçülen-kaynak yokluğu + adayların tasarım-tablosu
### Ö2 — En güçlü adaylar: askerlik-giriş ölçümleri (seçilmiş genç-erkek) + BRFSS-1984-sonrası öz-bildirim + NHIS öz-bildirim · güven: orta (%60) · doğrulama ölçütü: her adayın temsil-kapsam tablosu (yaş/cinsiyet/ölçüm-türü)
### Ö3 — Boşluk Z1 hükümlerini D3z-tavanına kilitler; hiçbir hipotezin Z1'i "ölçülen-kırılma" sayılmaz · güven: orta (%55) · doğrulama ölçütü: Z1-kartlarındaki pencere-dayanaklarının envanteri
### Ö4 — Aleyhte BULUNACAK: ≥1 gözden-kaçmış ölçümlü ulusal seri (örn. eyalet-birleştirme, okul-tarama, işyeri-sürveyansı) · güven: orta (%50) · doğrulama ölçütü: K5 ayrı geçişte ≥1 Fig/Tab-düzeyinde aday
### Ö5 — NHIS/BRFSS öz-bildirim düzeltme-katsayıları pencereyi kapatmaya yetmez (ölçüm-yanlılığı zamanla değişir) · güven: orta (%55) · doğrulama ölçütü: düzeltme-katsayısı zaman-trendi Fig'i
### En çok yanlış çıkmasını beklediğim: Ö4 — "bir şey mutlaka vardır" iyimserliği; askerlik-kayıtlarının kapsama-darlığı beni şaşırtabilir.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 öngörünün yanlış çıkması normaldir.
### FALSİFİKATÖR: 1980–88'i kapsayan ulusal-temsili ölçümlü seri (n-büyük, yaş-cinsiyet-kapsayıcı) bulunursa → "pencere kapalı" ÖLÜR (ilgili Z1'ler ölçülen-kırılmaya yükselir, VA-01 kapanır). Tersi: tüm adaylar D3z/seçilmiş-alt-örnek çıkarsa → "pencere doldurulabilir" ÖLÜR (VA-01 yapısal-boşluk olarak kalır; Z1'ler D3z-tavanında kilitlenir).

---

## 2. LİTERATÜR + ENVANTER (swarm çıktıları buraya işlenecek — Stage 3)

### 2.1 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(obesity OR "body mass index" OR overweight) AND TITLE_ABS:(1980 OR 1985 OR "1988" OR trend) AND TITLE_ABS:(survey OR surveillance OR NHANES OR NHIS OR military OR conscript)` | — | — |
| L2 | `TITLE_ABS:(self-report OR self-reported) AND TITLE_ABS:(height OR weight OR BMI) AND TITLE_ABS:(bias OR correction OR validation) AND TITLE_ABS:(trend OR time)` | — | — |
| K5a | `TITLE_ABS:(BRFSS OR NHIS) AND TITLE_ABS:(obesity) AND TITLE_ABS:(trend OR 1980 OR 1990)` | — | öz-bildirim-yeter savunucuları |
| K5b | `TITLE_ABS:(military OR conscript OR recruit OR school) AND TITLE_ABS:(BMI OR obesity) AND TITLE_ABS:(trend OR surveillance)` | — | ölçümlü-alternatif avı |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir.

### 2.2 Envanter-okuma (ana-oturum, analiz YOK)
- `07_ANALIZ/veri/dis/` listelemesi → 1980–88 kapsayan ölçümlü girdi var mı (dosya adı + yıl-aralığı + ölçüm-türü).

### 2.3 Kaynak-avı (L1 + K5b)
- **L1 üç-şart tablosu (4186 tarama):** NHEFS (boy-yok), HHANES (3-Hispanik), NHIS (bildirim), BRFSS (15-eyalet/1984), CARDIA (4-şehir/18-30), Knapik (seçili-genç/tek-kesit) → üç-şartı geçen pencere-içi ÖLÇÜMLÜ-ulusal seri **n=0**. Köprü-yazın (Kuczmarski 1994 PMID 8022039, Flegal 1998 PMID 9481598) pencere-içi ölçüm-noktası içermez (1167; tam-metin ödeme-duvarlı → sayı alınmadı).
- **K5b:** 8 aday değerlendirildi; en yakın ıska PedNSS (ölçüm EVET + yıl EVET + ulusal HAYIR — düşük-gelirli-klinik). Troiano/HHANES/CARDIA/Shear/Freedman/Nicklas/Morrison/Yip/Mei/Rasmussen/Avusturya/Potter elendi (1170).
- **Envanter-okuma (ana-oturum):** dis/'de 1980-88 ölçümlü-obezite dosyası yok (brfss_*: öz-bildirim/1984+; who/ncdrisc/owid: modelli; ers_*: arz). NHIS-mikro ham-veri analiz edilmedi (ayrı hesap turu borcu).

### 2.4 Öz-bildirim-tavanı (L2 + K5a)
- **Hayes 2011 (PMID 21943041):** BMI-hatası 13 yılda yarıya (E -1.18→-0.62, K -1.40→-0.74); 2007-08 denklemleri eskiye transfer edilemez.
- **Shiely 2013 (PMID 23372717):** boy-biası sabitken kilo-biası obezde büyüdü (kadın <35: +0.15→-2.22 kg) (1168).
- **Ezzati 2006 (PMID 16672759):** düzeltme-doğrusu iki dönemde çakışık ama düzey telefon>yüz-yüze.
- **K5a:** Hattori/Sturm eğim-paralelliği + katsayı-sabitliği GERÇEK ama mutlak-seviye 2-11pp aşağıda + anket-ikamesi geçersiz; kararlılık 1999-2016, 1980-88 kalibrasyonu YOK → pencere KAPANMAZ (1169).

### 2.5 Sentez + falsifikatör hükmü
- **Falsifikatörün 'doldurulabilir' kolu ÖLDÜ** (1167+1170) → VA-01 yapısal-boşluk olarak kalır (1171).
- Tüm Z1'ler 'köprü-yazın + öz-bildirim-tavanı' düzeyindedir; 'pencere kapandı' dili yasak. Açık iş: NHIS-mikroveri hesap turu.

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ✅ **TUTTU** | Üç-şartı geçen yok (n=0/9); envanter-okuması aynı yönde |
| Ö2 | ✅ **TUTTU** | Adaylar tam listelendi (askerlik dahil, peşin eleme yok); hepsi tabloda elendi |
| Ö3 | ✅ **TUTTU** | Z1-tavan hükmü kuruldu; 'kapanış' dili kullanılmadı |
| Ö4 | ⚠️ **KISMEN** | Ölçümlü-seri bulunamadı ama K5b PedNSS-yönü + K5a eğim-paralelliği üretildi (boş dönülmedi) |
| Ö5 | ✅ **TUTTU** | Katsayılar zamansal-kararsız (Hayes yarılanma; Shiely obez-büyüme) |
| En çok yanlış çıkmasını beklediğim | Ö4 | Korkum gerçekleşti (bir şey çıktı) ama yön değişmedi — PedNSS en-yakın-ıska, pencere kapamadı |
| Kendi hatam | — | Bu turda plan-PMID hatası yapmadım (26 aday PMID Europe PMC batch-doğrulamasından geçti) |

## 4. YENİ İDDİALAR (1167+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1167 | Üç-şartı geçen yok (n=0/9); köprü-yazın pencere-içi noktasız | D9/E4 | necessary (negatif) | olası/veri yok |
| 1168 | Katsayılar zamansal-kararsız (Hayes/Shiely/Ezzati) | D3/E1 | korele (tavan) | kanıtlı |
| 1169 | Eğim-paralel ama seviye-aşağıda + 1980-88-kalibrasyonsuz | D3/E1 | korele (aleyhte) | olası |
| 1170 | En yakın ıska PedNSS (ulusal-değil) | D3-D9/E4 | necessary (negatif) | olası/veri yok |
| 1171 | T289 kapanış: VA-01 yapısal-boşluk; Z1'ler D3z-tavanında | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA betiği çalıştırılmadı; VA raporuna dokunulmadı. Peer kayıtları alıntılanmadı.

## 5. AÇILAN BORÇLAR
- (swarm dönüşünde; yeni VA açılmayacak ilkesi — borç VA-01'e not düşülür)

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py --check`; `python -m pytest tests/ -q`; `kontrol.ps1` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan; yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı (gri-literatür: rapor-no/URL kimliği + Fig-şartı aynen).
