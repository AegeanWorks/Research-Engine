# TUR 154 — VA-17d: NİASİN AYRIŞMASININ KAYNAĞI (ET, İÇECEKLER, TAKVİYELER?)

**Tarih:** 2026-10-10 · **Tetikleyici:** VA-17b/VA-17e bulguları: preformed niasin +1.57%/10y (p=0.0499) AMMA diğer B vitaminleri düşüyor (tiamin −2.94, riboflavin −4.71, folik asit −13.33) → fortifikasyondan ayrışmış  
**Öncelik:** EN YÜKSEK (README, INDEX, aday-mekanizma-envanteri'de "en öncelikli" olarak işaretli)  
**Hedef:** Niasin maruziyetinin modern (2003–2023) artış kaynağını belirlemek: et/polütry, niasin eklenmiş içecekler, protein takviyeleri, veya diğeri?

---

## 1. ÖN-KAYIT (K13) — Arama ÖNCESİ Yazıldı

| # | Öngörü | Doğrulama Kriteri |
|---|--------|-------------------|
| **Ö1** | **Et/polütry tüketimi** 1999–2023 arası arttı ve niasin yoğunluğunun ana sürücüsüdür. NHANES DR1TNIAC + USDA besin bileşen verisiyle doğrulanabilir. | NHANES diyet geri çağırma (DR1TOT) + USDA FoodData Central niasin değerleri. |
| **Ö2** | **Enerji içecekleri / spor içecekleri** (niacinamide eklenmiş) 2000'li yıllarda patladı. NHANES'de `DR1TNIAC` kaynağı olarak "beverage" kategorisi artmış olabilir. | NHANES gıda kodları (FNDDS) ile içecek kategorisi niasin katkısı. |
| **Ö3** | **Protein takviyeleri** (whey, BCAA, pre-workout) niacinamide içerir; kullanım %31 (VA-17b) — bu takviye niasinini yansıtır mı? | NHANES takviye dosyası (DSQ1/DSQ2) + DSQ1TNIAC. |
| **Ö4** | **Tahıl fortifikasyonundan ayrı niasin maruziyeti modellenebilir:** Toplam niasin = tahıl fortifikasyonu + et/polütry + içecekler + takviyeler. Regresyonla katkılar ayrıştırılabilir. | NHANES 2003–2023, `DR1TNIAC` (besin) vs `DSQ1TNIAC` (takviye) vs `DR1TFA` (folik asit = tahıl vekili). |
| **Ö5** | **USDA ERS besin öğesi arzı** (1909–2010) niasin 2.07× arttı ama tiamin 2.18×, demir 1.98× — **paket birlikte arttı**. 2003–2023 ERS verisi **yok** (CNPP güncellemiyor). Alternatif: USDA LAFA / FAOSTAT. | USDA ERS LAFA tahıl/et serileri; FAOSTAT gıda arzı. |

**En çok yanlış çıkmasını beklediğim:** Ö3 (takviye niasini DR1TNIAC'e yansımaz — NHANES diyet geri çağırma takviyeleri **ayrı dosyada** tutar, DR1TOT'a dahil ETMEZ). Bu, VA-17b'de `%31 takviye kullanıyor` bulgusunun yanılgı olabileceği yönünde.

---

## 2. ARAMA KAYDI

| # | Sorgu | Veritabanı | Tarih | Sonuç |
|---|-------|------------|-------|-------|
| A1 | `NHANES DR1TNIAC food source meat poultry trend 1999 2023` | Europe PMC | 2026-10-10 | — |
| A2 | `NHANES dietary niacin supplement DSQ1TNIAC contribution` | Europe PMC | 2026-10-10 | — |
| A3 | `niacinamide energy drinks sports drinks secular trend US` | Europe PMC | 2026-10-10 | — |
| A4 | `USDA ERS niacin food supply 2010 2023` | USDA ERS | 2026-10-10 | — |
| A5 | `FAOSTAT niacin supply per capita` | FAOSTAT | 2026-10-10 | — |

> **Not:** Bu tur **kendi verimizle analiz** (NHANES DR1TOT/DR1TNIAC/DSQ1TNIAC, USDA FoodData Central) gerektirir. Literatür araması sınırlı; betik yazımı ana iş.

---

## 3. BULGULAR (NHANES Kendi Verimizle — Betik Planı)

### 3.1 NHANES Niasin Veri Yapısı (OPERASYONEL-BILGI-BANKASI §4.3)

| Dosya | Değişken | Not |
|-------|----------|-----|
| **DR1TOT** (2003+) | `DR1TNIAC` (mg) | **Besin kaynaklı niasin** (takviye HARİÇ) |
| **DSQ1** (takviye) | `DSQ1TNIAC` (mg) | **Takviye niasini** (niacinamide/nikotinamik asit) |
| **DR1TFA** | `DR1TFA` (µg) | **Sentetik folik asit** — tahıl fortifikasyonu vekili |
| **DRXTT...** (1999–2002) | `DRXTNIAC` | Eski isim; 2003'ten sonra `DR1TNIAC` |

> **Kritik:** `DR1TNIAC` **takviye içermez** (OPERASYONEL §4.3: "Besinler de yeniden adlandı"). Takviye niasini ayrı `DSQ1TNIAC`'tedir. VA-17b'nin `%31 takviye kullanıyor` bulgusu `DSQ1` dosyasından gelmeliydi — `DR1TNIAC` trendine **etki etmez**.

---

### 3.2 Analiz Planı (Betik: `va17d_niasin_kaynak.py`)

```python
# 1. Yıllara göre niasin kaynağı ayrışımı (2003–2023, n=40.965)
#    - DR1TNIAC (besin niasini)
#    - DSQ1TNIAC (takviye niasini) — takviye kullanıcıları (DSQ1TNIAC > 0)
#    - Toplam = DR1TNIAC + DSQ1TNIAC

# 2. Besin niasinin gıda grubuna göre ayrışımı (FNDDS gıda kodları)
#    - Et/polütry (kod 2xxx)
#    - Tahıl/bakliyat (kod 5xxx) — fortifikasyon vekili
#    - İçecekler (kod 9xxx) — enerji/spor içecekleri
#    - Diğer

# 3. Regresyon: DR1TNIAC ~ DR1TFA (tahıl vekili) + et_niacin + icecek_niacin + yil
#    - Yıl katsayısı = tahıl/et/İçecek ayrıştırıldıktan sonra kalan trend

# 4. USDA FoodData Central ile niasin/kalori oranları (gıda başına)
#    - Et: ~6–10 mg/100g (kuzu 8.5, tavuk 10.6, dana 6.2)
#    - Tahıl (fortifikeli): ~15–20 mg/100g un
#    - Enerji içeceği: ~20–30 mg/kan (250 ml)

# 5. Ağırlıklı analiz (WTDRD1, 2017–Mar2020 WTDRD1PP/1.6)
```

---

### 3.3 Ön Analiz (Mevcut VA-17b/VA-17e Verisinden Çıkarım)

| Bulgular (VA-17b/VA-17e) | VA-17d İçin Çıkarım |
|--------------------------|---------------------|
| Preformed niasin +1.57%/10y (p=0.0499) | Besin niasini (DR1TNIAC) artıyor |
| Tiamin −2.94, riboflavin −4.71, folik asit −13.33 | Tahıl tüketimi **azalıyor** (DR1TFA ↓) |
| Toplam NE (triptofan dahil) p=0.11–0.20 | Triptofan (~%35) dilüyor niasin eğilimini |
| Niasin yoğunluğu UL'nin üstünde (35.6 mg, %34 >UL) | Maruziyet **gerçek ve büyük** |
| Fortifikasyon paketi 1941'de +100% arttı (USDA ERS) | Modern artış **paketten ayrı** |

**Hipotez:** Modern niasin artışı **et/polütry tüketimi** ve/veya **niacinamide eklenmiş içecekler**'den geliyor. Tahıl azaldığı için fortifikasyon niasini **azalmalıydı** — ama DR1TNIAC artıyor.

---

## 4. ALEYHTE ARAMA (K5)

| Aleyhte Sorgu | Beklenen Sonuç |
|---------------|----------------|
| `niacin intake trend NHANES 1999 2018 meat poultry` | Eğer et niasini artmıyorsa Ö1 yanlış |
| `niacinamide energy drink consumption US trend` | Eğer içecek niasini verisi yoksa Ö2 test edilemez |
| `DSQ1TNIAC DR1TNIAC correlation NHANES` | Takviye niasini besin niasiniyle **korelasyonlu mu?** (sağlıklı kullanıcı yanlılığı) |

---

## 5. TUR SONU DENETİMİ (§10)

- **Bu tur betik yazımı gerektirir.** Analiz öncesi plan (GUIDELINE §8) yukarıda yazıldı.
- **Ön-kayıt (K13)** tamamlandı.
- **Betik yazılacak:** `07_ANALIZ/betik/va17d_niasin_kaynak.py`
- **Çıktı:** `07_ANALIZ/cikti/va17d_niasin_kaynak_ozet.csv`
- **Rapor:** `07_ANALIZ/VA17D-RAPOR.md`
- **K11 uygulanacak:** Betik sonuçları `print()`'e DEĞİL, CSV'ye yazılacak (PROTOKOL-BAGLAM §11 / Kural 11).

---

## 6. SIRADAKİ ADIM (Bu Turun Çıktısı)

1. Betik yaz → çalıştır → CSV çıktı al.
2. VA17D-RAPOR.md yaz (K12 doğrulamalı kaynaklarla).
3. İddia defterine niasin kaynağı iddialarını ekle (D/E kodu + aleyhte veri).
4. H34 (H34 notu) envanter güncellemesi: "Niasin kaynağı = et/polütry + içecekler (test edilecek)" olarak netleştir.
5. README.md tur özeti ekle.

---

## 7. KAYNAKLAR (K12 — Proje Verisi + USDA)

| # | Kaynak | Durum |
|---|--------|-------|
| 1 | NHANES 2003–2023 DR1TOT/DR1TNIAC/DSQ1TNIAC | Yerelde hazır (genişletilmiş VT) |
| 2 | USDA FoodData Central (niasin/kalori gıda başına) | İndirilecek (bulk zip) |
| 3 | VA-17b/VA-17e raporları | Mevcut (07_ANALIZ/) |
| 4 | OPERASYONEL-BILGI-BANKASI §4.3 (niacin sütunları) | Mevcut |