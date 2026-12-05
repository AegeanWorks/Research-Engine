# TUR 290: VA-01-NHIS — ÖZ-BİLDİRİM KÖPRÜSÜ HESAP TURU

`#VA-01` `#NHIS` `#hesap`

**Tarih:** 2026-11-04
**Hedef:** VA-01-NHIS kolu — (a) hangi-yılda-var envanter-refresh + (b) NHANES-çakışan yıllarda yanlılık-ölçümü. (b) yoksa (a) hükme dönüşmez (betiğin kilidi).
**Kullanılan operasyonel tanım:** NHIS-köprüsü-kullanım-kuralı (T290, koşum ÖNCESİ yazıldı).
**Kapsam kilidi:** Mevcut betikler + okuma; yeni analiz kodu YOK. S01.22 (peer T286) sınır-dışı.
**İlgili iddialar:** T289 bloğu 1167–1171 · yeni 1172+.

---

## 1. K13 ÖN-KAYIT (ARAMA ÖNCESİ — Stage 1'de yazıldı, aynen)

### Ö1 — Boy/kilo taşıyan NHIS ekleri: 1976 HLTHHABS + 1985 HPDPSMKG + 1990 HPDPSAMP + 1997+ samadult (envanter aynen üretilir) · güven: yüksek (%75) · doğrulama ölçütü: betik çıktısı CSV
### Ö2 — Çakışan yıllarda (1988–94, 1999+) NHIS-NHANES yanlılığı ölçülür ve 1980'lere taşınamaz (yanlılık zaman-kararsız, T289-L2) · güven: orta (%60) · doğrulama ölçütü: çakışma-yılları fark tablosu
### Ö3 — 1980–88 yönü (yükseliş) NHIS'te görülür ama D3z-tavanını aşmaz · güven: orta (%55) · doğrulama ölçütü: ek-yılları prevalans serisi + yanlılık-şerhi
### Ö4 — Aleyhte BULUNACAK: indirilemeyen ek / açılamayan EXE-zip / 1985-ekinde boy-kilo yokluğu · güven: orta (%50) · doğrulama ölçütü: K5 mini-dalgası + koşum-logu
### Ö5 — CDC-FTP erişimi düşerse tur envanter-hükmüne iner (STALE değil, borç) · güven: orta (%50) · doğrulama ölçütü: koşum-logu HTTP-kodu
### En çok yanlış çıkmasını beklediğim: Ö3 — yön-kontrolüne güvenmek istiyorum; T289-L2'nin katsayı-kayması uyarısını hafife alıyor olabilirim.
### Taban-oran tahmini: S01-sınıfı ~%25–30; ≥1 yanlış normaldir.
### FALSİFİKATÖR: Çakışan-yıllarda NHIS-NHANES farkı sistematik ve kararlı çıkarsa (±1pp bandı, 3+ çakışma-yılı) → "yanlılık taşınamaz" ÖLÜR (1980'ler NHIS-düzeltmeli seriye yükselir, VA-01 kısmen kapanır). Tersi: fark kararsızsa veya veri inmezse → "NHIS köprüsü" ÖLÜR (VA-01'e hesap-katkısı yok; borç gelecek tura).

---

## 2. HESAP + LİTERATÜR (koşum-logu + swarm çıktıları — Stage 3)

### 2.1 Koşum-logu (ana-oturum, ARDIŞIK: W1 → W2)

| Adım | Komut | Sonuç |
|---|---|---|
| W1 | `python 07_ANALIZ/betik/nhis_boy_kilo_ara.py` | 12/12 'zip değil' → `cikti/nhis_boy_kilo_arama.csv` üretildi (1172) |
| Teşhis | `python 07_ANALIZ/betik/_nhis_teshis.py` | HTTP 200 + ilk-bayt MZ (kendinden-açılan EXE); 1997/1998 dahil tüm arşiv MZ → format-kilitlenmesi, ağ değil |
| 7z kontrolü | `Get-Command 7z` | yok; EXE çalıştırma reddedildi (güvenlik) → W2 çalışamaz (betiğin kilidi) |
| W2 | çakışma-yılları yanlılık-ölçümü | YAPILAMADI — ön-koşul (b) düştü; borç: EXE-açma-aleti veya NCHS-alternatif-erişim |

### 2.2 Arama kaydı (Europe PMC REST + web, 2026-11-04 damgalı)

| # | Sorgu | Dönen | Dahil |
|---|---|---|---|
| L1 | `TITLE_ABS:(NHIS) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(1985 OR 1990 OR trend)` | — | — |
| K5m | `TITLE_ABS:(NHIS) AND TITLE_ABS:(bias OR validity) AND TITLE_ABS:(self-report)` | — | yanlılık-taşınamaz savı |

Figür+supplement düzeyinde okuma → `02_LITERATUR/kayitlar/` (bir makale = bir dosya, şablon `99_SABLONLAR/calisma-kaydi.md`). Chat özeti kayıt değildir.

### 2.3 NHIS-kullanımı (L1)
- **Singh 2011 (PMID 20549318):** 1976→2008 NHIS öz-bildirim obezite %8.7→%27.4 (üç-kat); Stommel-kalibrasyonuyla ~2-5pp aşağıda. 1985/1990 ekleri prevalans değil davranış-köprüsü (boy-kilo yok, D3z) (1173).

### 2.4 K5m köprü-karşıtı üçlü
- **Stommel 2009 (PMID 19922675):** BMIDIS=2.283-0.102xBMI; NHIS %24.0 vs ölçülen %31.6.
- **Flegal 2019 (PMID 31544344):** NHANES-düzeltmesi NHIS'e taşınamaz (M/K 0.91 vs 1.03).
- **Lee 2011 (PMID 22098770):** bias 1980-2000'de dramatik-arttı; yazarlar öz-veriyi trendden dışladı (1174).

### 2.5 Sentez + falsifikatör hükmü
- **'Köprü' kolu ÖLDÜ** (hesap + epistemik çift-kilit) → VA-01'e hesap-katkısı yok (1175). Z-skoru değişmedi (kart yok).

## 3. K13 SONUCU (swarm dönüşünde)

| Öngörü | Sonuç | Not |
|---|---|---|
| Ö1 | ❌ **YANLIŞ-YÖN** | Envanter üretildi ama 12/12 MZ-kilitli — ek-listesi doğru, erişim yok |
| Ö2 | ❌ **ÖLDÜ** | Yanlılık ölçülemedi (W2 ön-koşulu düştü); çakışma-farkı tablosu yok |
| Ö3 | ⚠️ **KISMEN** | Yön görüldü (L1 %8.7→27.4) ama D3z-tavanını aşamadı (K5m üçlüsü) |
| Ö4 | ✅ **TUTTU** | EXE-kilit + transfer-imkânsızlığı + bias-artışı üretildi |
| Ö5 | ✅ **TUTTU** | FTP ölmedi (HTTP 200), format öldürdü — envanter-hükmüne inildi |
| En çok yanlış çıkmasını beklediğim | Ö3 | Korkum gerçekleşti (yön var, tavan aşılamadı) — ama Ö1/Ö2'nin ölümünü öngöremedim |
| Kendi hatam | — | Bu turda plan-PMID hatası yapmadım (4/4 batch-doğrulandı); ama W1'in '12/12 başarısızlığını' K13'te 'kısmi' değil 'tam-kilit' diye daha sert yazmalıydım |

## 4. YENİ İDDİALAR (1172+; ≤400 krk, D/E + aleyhte dolu)

| # | İddia | D/E | K6 | Durum |
|---|---|---|---|---|
| 1172 | W1: 12/12 MZ-kilitli; 7z yok; EXE-reddi → W2 yok | D9/E4 | necessary (negatif) | olası/veri yok |
| 1173 | NHIS %8.7→%27.4; ~2-5pp aşağıda; 1985/1990 boy-kilo yok | D3/E1 | korele (yön) | olası |
| 1174 | K5m üçlü: seviye-açığı + transfer-imkânsızlığı + bias-artışı | D3/E1 | korele (aleyhte) | olası |
| 1175 | T290 kapanış: NHIS köprüsü öldü; VA-01'e hesap-katkısı yok | D9 | necessary (negatif) | olası/veri yok (kapanış) |

Stale-check: VA betiği yeniden-koşuldu (çıktı CSV üretildi/üretilemedi — sonuç §2.1'de); VA raporuna dokunulmadı. Peer kayıtları alıntılanmadı.

## 5. AÇILAN BORÇLAR
- (swarm dönüşünde; yeni VA açılmayacak ilkesi — borç VA-01'e not düşülür)

## 6. TUR SONU DENETİMİ (Stage-4'e hazırlık)
- `pmid.ps1` ile yeni PMID'ler taranacak; `uret.py` + `sentez_uret.py --check`; `python -m pytest tests/ -q`; `kontrol.ps1` (§1b dahil).
- K14: sayılar birincil Fig/Tab'dan (betik-koşumu: CSV hücresi + betik-satırı); yokluk-hükümleri `olası/veri yok` tavanında; künyeler Europe PMC ile doğrulandı.
