# USDA FDC RESMİ API ANAHTARI BAŞVURU E-POSTA ŞABLONU
# TUR 83 Protokolüne Göre Hazırlanmış

**Hazırlanma Tarihi:** 2026-10-10
**Proje:** Obesity Mechanism Project — VA-17d Niasin Kaynağı Derinleştirme
**Hazırlayan:** Obesity Mechanism Project Ekibi

---

## 1. USDA FDC API PORTAL KAYIT FORMU BİLGİLERİ

### 1.1 Kayıt Formu Alanları (Kopyala-Yapıştır Hazır)

```
First Name: [Adınız]
Last Name: [Soyadınız]
Email: [kurumsal@email.edu]
Organization: Obesity Mechanism Project / [Üniversite/Enstitü Adı]
Organization Type: Academic / Research Institution
Country: Turkey
Phone: +90 [XXX] XXX XX XX
```

### 1.2 Proje Bilgileri Formu (Kopyala-Yapıştır Hazır)

```
Project Title: 
Niacin Source Attribution in US Food Supply: Quantifying Contributions from Fortified Grains, Meat/Poultry, Niacinamide-fortified Beverages, and Protein Supplements Using USDA FDC

Project Description:
This academic research project aims to quantify the contribution of specific food categories (fortified grains, red meat, poultry, niacinamide-fortified beverages, protein supplements, and supplements) to total niacin intake in the US population. We use NHANES dietary data combined with USDA FDC nutrient values to decompose the observed secular increase in total niacin intake (+3.0 mg/decade) while food folate (proxy for fortified grain intake) has declined. The research aims to inform public health policy on niacin fortification and supplementation.

Intended Use: Academic research, peer-reviewed publication, public health policy analysis

Data Types Needed: Foundation, SR Legacy, Survey (FNDDS), Branded Foods

Nutrients of Interest: 
- Niacin (ID: 1003)
- Folate (ID: 1177) 
- Protein (ID: 1003)
- Energy (ID: 1008)
- Thiamin (ID: 1004)
- Riboflavin (ID: 1005)
- Vitamin B6 (ID: 1006)
- Vitamin B12 (ID: 1007)

Food Categories: 
Meat/Poultry (beef, pork, chicken, turkey), Fortified cereals/grains, Beverages (energy drinks, sports drinks, vitamin waters), Protein supplements (whey, casein, plant proteins), Dietary supplements (multivitamins, B-complex)

Estimated Requests: 
5,000 requests/day, 100,000 requests/month, 500,000 requests/year

Data Sharing: 
Aggregated results only in peer-reviewed publications. Raw FDC data will not be redistributed. Summary statistics and derived metrics will be shared in open-access publications.
```

---

## 2. API KEY ONAY SONRASI İLK TEST E-POSTASI (USDA Destek Ekibine)

**Konu:** FDC API Key Test — Rate Limit Verification for Research Key

**Kime:** fdc@nal.usda.gov (USDA FDC API Support)

**İçerik:**

Sayın USDA FDC API Destek Ekibi,

Academic Research Key başvurum onaylandı (Key: [API_KEY]). Key'i test ediyorum ve rate limitler hakkında doğrulama yapmak istiyorum.

**Test Planı:**
1. `/foods/search` endpoint'i ile 50 istek/dakika
2. `/food/{fdcId}` endpoint'i ile 100 istek/dakika
3. Exponential backoff implementasyonu
4. 24 saatlik cache mekanizması

**Sorular:**
1. Research Key için günlük/saatlik limitler: 5000 req/saat, 50000 req/gün doğru mu?
2. Branded Foods endpoint'inde herhangi bir ek kısıtlama var mı?
3. `/foods/list` endpoint'i için pagination limitleri nelerdir?
4. Concurrent connection limiti (max 10) doğru mu?

Test sonuçlarını paylaşacağım. Herhangi bir kısıtlama veya öneriniz varsa bildirin.

Saygılarımla,
[İsim]
[Kurum]
[E-posta]

---

## 2. API KEY ONAY SONRASI BETİK GÜNCELLEME KONTROL LİSTESİ

| Adım | Açıklama | Durum |
|------|----------|-------|
| 1 | API Key `.env` dosyasına eklendi | ☐ |
| 2 | `va17d_fdc_niasin_kaynak.py` betiğinde `FDC_API_KEY = "DEMO_KEY"` → `"[YENİ_KEY]"` güncellendi | ☐ |
| 3 | Cache mekanizması (24h TTL, SQLite/Redis) kuruldu | ☐ |
| 4 | Rate limiter (5000 req/saat, max 10 concurrent) kuruldu | ☐ |
| 5 | Exponential backoff (429, 500, 404) implement edildi | ☐ |
| 6 | Request logging (CSV/JSON) eklendi | ☐ |
| 7 | Error handling ve retry logic test edildi | ☐ |
| 8 | Betik test çalıştırması (küçük örneklem) yapıldı | ☐ |
| 9 | Tam tarama başlatıldı | ☐ |

---

## 3. TAM TARAMA PLANI (API KEY ALINDİKTAN SONRA)

### 3.1 Günlük Tarama Programı (5 Gün)

| Gün | Kategori | Hedef Besin | Tahmini İstek | Süre |
|-----|----------|-------------|---------------|------|
| **1** | Kırmızı Et (Ek) | 15 besin | ~150 istek | 1 saat |
| **2** | Beyaz Et (Tavuk/Hindi) | 20 besin | ~200 istek | 1 saat |
| **3** | Niacinamide İçecekler | 30 besin (Branded) | ~300 istek | 2 saat |
| **4** | Protein Takviyeleri | 20 besin (Branded) | ~200 istek | 1.5 saat |
| **5** | Fortifiye Tahıllar | 30 besin (Branded) | ~300 istek | 2 saat |
| **Toplam** | **5 kategori** | **~115 besin** | **~1150 istek** | **~6 saat** |

### 3.2 Arama Terimleri (Kopyala-Yapıştır)

**Kırmızı Et:**
- beef, ground, 80% lean
- beef, ground, 90% lean
- beef, chuck, trimmed
- beef, sirloin, trimmed
- beef, round, trimmed
- pork, ground
- pork, loin, chop
- pork, shoulder
- lamb, ground
- veal, ground
- beef, brisket
- beef, ribeye
- pork, tenderloin
- beef, flank steak
- beef, short ribs

**Beyaz Et (Polütri):**
- chicken, broiler, breast, skinless
- chicken, broiler, thigh, skinless
- chicken, broiler, leg, skinless
- turkey, breast, skinless
- turkey, ground
- duck, domesticated, breast
- chicken, broiler, wing, skinless
- turkey, thigh, skinless
- chicken, broiler, drumstick, skinless
- turkey, whole, roasted
- chicken, broiler, giblets
- turkey, breast, roasted
- chicken, broiler, dark meat
- turkey, dark meat
- chicken, broiler, mechanically separated

**Niacinamide İçecekler (Branded Foods):**
- energy drink
- sports drink
- vitamin water
- fortified beverage
- energy shot
- pre-workout drink
- recovery drink
- electrolyte drink
- vitamin enhanced water
- niacinamide beverage
- B vitamin drink
- energy drink, sugar free
- sports drink, low calorie
- functional beverage
- energy drink, organic

**Protein Takviyeleri (Branded Foods):**
- protein powder, whey
- protein powder, casein
- protein powder, soy
- protein powder, pea
- protein bar
- meal replacement shake
- whey protein isolate
- whey protein concentrate
- whey protein hydrolysate
- casein micellar
- plant protein blend
- vegan protein powder
- mass gainer
- whey protein, unflavored
- protein powder, egg white

**Fortifiye Tahıllar (Branded Foods):**
- breakfast cereal, fortified
- cereal, ready-to-eat, fortified
- oatmeal, instant, fortified
- bread, white, enriched
- bread, whole wheat, enriched
- pasta, enriched
- rice, white, enriched
- flour, enriched
- cornmeal, enriched
- grits, enriched
- breakfast cereal, whole grain, fortified
- granola, fortified
- breakfast bar, fortified
- toaster pastry, fortified
- crackers, enriched

---

## 3. VERİ İŞLEME VE KALİTE KONTROL ADIMLARI

### 3.1 Her Besin İçin Alınacak Veriler
```json
{
  "fdcId": 123456,
  "description": "Beef, ground, 80% lean",
  "foodCategory": "Meat",
  "dataType": "Foundation",
  "servingSize": 85,
  "servingSizeUnit": "g",
  "nutrients": {
    "1003": {"name": "Niacin", "amount": 23.6, "unit": "MG"},
    "1008": {"name": "Energy", "amount": 254, "unit": "KCAL"},
    "1003": {"name": "Protein", "amount": 17.2, "unit": "G"},
    "1004": {"name": "Thiamin", "amount": 0.05, "unit": "MG"},
    "1005": {"name": "Riboflavin", "amount": 0.15, "unit": "MG"}
  }
}
```

### 3.2 Hesaplanacak Alanlar
```python
niacin_per_100g = niacin_mg * (100 / serving_size_g)
niacin_per_kcal = niacin_mg / energy_kcal * 1000  # mg/1000kcal
niacin_per_serving = niacin_mg
```

### 3.3 Kalite Kontrol Kriterleri
| Kontrol | Eşik | Aksiyon |
|---------|------|---------|
| Eksik niacin | >%5 | Logla, manuel kontrol |
| Aşırı değer | >100 mg/100g | Manuel doğrulama |
| Porsiyon 0/NaN | Herhangi | 100g bazına çevir |
| Duble fdcId | Herhangi | İlkini al, logla |
| Birim tutarsızlığı | mg vs µg | Dönüştür (µg→mg: /1000) |

---

## 4. VERİ BİRLEŞTİRME VE ANALİZ PLANI

### 4.1 NHANES FNDDS ile Birleştirme
```python
# NHANES besin kodları (DR1IFF_*) ile FDC kodları (fdcId) eşleştirme
# FNDDS besin kodu → FDC ID mapping (USDA sağlıyor)
# Porsiyon başına niacin hesaplaması
```

### 4.2 Çıktı Dosyaları
| Dosya | İçerik |
|-------|--------|
| `va17d_fdc_niasin_detay.csv` | ~115 satır, her besin için niacin detayı |
| `va17d_fdc_niasin_kategori_ozet.csv` | Kategori bazlı katkı oranları (gerçek FDC verisi) |
| `va17d_fdc_niasin_nhanes_birlestirilmis.csv` | NHANES besin kodlarıyla birleştirilmiş |

---

## 5. RAPOR GÜNCELLEME LİSTESİ

API verisi alındıktan sonra güncellenecek dosyalar:

| Dosya | Güncellenecek Bölüm |
|-------|---------------------|
| `tur-81-va17d-fdc-niasin-kaynak-derinlestirme.md` | Tablo 3, 4, 6 (Gerçek FDC verileri) |
| `README.md` | TUR 81 özeti (gerçek verilerle) |
| `soru-haritasi.md` | VA-17d satırı (FDC derinleştirme tamamlandı) |
| `veri-aciklari.md` | S19.1b / VA-17d güncellemeleri |
| `aday-mekanizma-envanteri.md` | H34 (Niasin) kartı güncellemesi |

---

## 6. ZAMAN ÇİZELGESİ ÖZETİ

| Hafta | Milestone | Sorumlu |
|-------|-----------|---------|
| **1** | API Key başvurusu + onay | Araştırmacı |
| **1-2** | API entegrasyon, test, cache | Geliştirici |
| **2-4** | Tam veri tarama (~115 besin) | Geliştirici |
| **4-5** | Veri işleme, birleştirme, analiz | Analist |
| **5-6** | Rapor yazımı, TUR dosyası güncelleme | Araştırmacı |
| **Toplam** | **~6-7 hafta** | |

---

## 6. BAŞARI KRİTERLERİ

| Kriter | Hedef |
|--------|-------|
| **Veri kapsamı** | 5 kategori, ≥100 besin, ≥%95 niacin verisi dolu |
| **Veri kalitesi** | <1% eksik niacin, 0 duble kayıt, 0 birim hatası |
| **Kategori temsili** | Her kategori ≥15 besin |
| **NHANES birleştirme** | ≥%90 besin kodu eşleşmesi |
| **Rapor tamamlanma** | TUR 81, README, soru-haritasi güncellenmiş |

---

**Hazırlayan:** Obesity Mechanism Project  
**Tarih:** 2026-10-10  
**Durum:** Hazır — API Key onayı bekleniyor