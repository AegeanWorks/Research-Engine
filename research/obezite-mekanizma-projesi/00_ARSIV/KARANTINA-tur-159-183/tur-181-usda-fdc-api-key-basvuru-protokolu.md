# USDA FDC RESMİ API ANAHTARI BAŞVURU PROTOKOLÜ
# VA-17d Niasin Kaynağı Derinleştirme İçin Tam Veri Erişimi

**Tarih:** 2026-10-10
**Proje:** Obesity Mechanism Project — VA-17d Niasin Kaynağı Derinleştirme
**Hazırlayan:** Obesity Mechanism Project

---

## 1. GEREKSİNİM ÖZETİ

### 1.1 Mevcut Durum
- **DEMO_KEY** kullanılarak USDA FDC API'den **kısmi veri** alındı (Rate limit: 429 hataları)
- **Sadece 6 kırmızı et besini** için veri alınabildi (n=6, ort. 22.5 mg/100g niacin)
- **5 kategoriden 4'ü** (beyaz et, niacinamide içecekler, protein takviyeleri, fortifiye tahıllar) **API limiti (429)** nedeniyle veri alınamadı
- **Literatür tahminleri** kullanılarak makale tamamlandı ama **resmi FDC verisi** ile doğrulama gerekli

### 1.2 Gerekli Veri Kapsamı
| Kategori | Hedef Besin Sayısı | Öncelik |
|----------|-------------------|---------|
| **Beyaz Et (Tavuk/Hindi)** | 15-20 besin | YÜKSEK |
| **Niacinamide Eklenmiş İçecekler** | 20-30 besin (marka bazlı) | YÜKSEK |
| **Protein Takviyeleri** | 15-20 besin (marka bazlı) | YÜKSEK |
| **Fortifiye Tahıllar** | 20-30 besin (marka bazlı) | YÜKSEK |
| **Kırmızı Et (Ek)** | 10-15 besin | ORTA |
| **Toplam** | **80-100 besin** | |

---

## 2. RESMİ API ANAHTARI BAŞVURU PROSESİ

### 2.1 USDA FDC API Key Türleri
| Key Türü | Rate Limit | Uygunluk | Maliyet |
|----------|------------|----------|---------|
| **DEMO_KEY** | 1000 req/saat, 10000 req/gün | Sadece test | Ücretsiz |
| **Resmi Key (Research)** | 5000 req/saat, 50000 req/gün | **ARAŞTIRMA İÇİN İDEAL** | Ücretsiz (akademik) |
| **Resmi Key (Commercial)** | Yüksek | Ticari kullanım | Ücretli |

### 2.2 Başvuru Süreci
| Adım | Açıklama | Süre |
|------|----------|------|
| 1. USDA FDC API Portal kayıt | https://fdc.nal.usda.gov/api-key-signup.html | 5 dk |
| 2. Kurum/Proje bilgileri girme | Academic/Research seçeneği | 10 dk |
| 3. Kullanım amacı açıklama | "Academic research on niacin sources in US food supply" | 5 dk |
| 4. Tahmini kullanım hacmi | "5000 requests/day, 100000 requests/month" | 2 dk |
| 5. Veri paylaşım politikası kabul | "Data will not be redistributed raw" | 1 dk |
| 6. Başvuru gönderimi | Otomatik onay (genelde 1-2 iş günü) | 1-2 gün |

---

## 3. BAŞVURU FORMU BİLGİLERİ (HAZIR TASLAK)

### 3.1 Kayıt Bilgileri
| Alan | Değer |
|------|-------|
| **First Name** | [Adınız] |
| **Last Name** | [Soyadınız] |
| **Email** | [Kurumsal e-posta] |
| **Organization** | [Kurum Adı — örn: "Obesity Mechanism Project / [Üniversite/Enstitü]"] |
| **Organization Type** | Academic / Research Institution |
| **Country** | Turkey (veya kurumunuzun ülkes) |
| **Phone** | [İş telefonu] |

### 3.2 Proje Bilgileri
| Alan | Değer |
|------|-------|
| **Project Title** | "Niacin Source Attribution in US Food Supply: Quantifying Contributions from Fortified Grains, Meat/Poultry, Niacinamide-fortified Beverages, and Protein Supplements Using USDA FDC" |
| **Project Description** | "This academic research project aims to quantify the contribution of specific food categories (fortified grains, red meat, poultry, niacinamide-fortified beverages, protein supplements, and supplements) to total niacin intake in the US population. We use NHANES dietary data combined with USDA FDC nutrient values to decompose the observed secular increase in total niacin intake (+3.0 mg/decade) while food folate (proxy for fortified grain intake) has declined. The research aims to inform public health policy on niacin fortification and supplementation." |
| **Intended Use** | Academic research, peer-reviewed publication, public health policy analysis |
| **Data Types Needed** | Foundation, SR Legacy, Survey (FNDDS), Branded Foods |
| **Nutrients of Interest** | Niacin (ID: 1003), Folate (ID: 1177), Protein (ID: 1003), Energy (ID: 1008) |
| **Food Categories** | Meat/Poultry (beef, pork, chicken, turkey), Fortified cereals/grains, Beverages (energy drinks, sports drinks, vitamin waters), Protein supplements (whey, casein, plant proteins), Dietary supplements (multivitamins, B-complex) |
| **Estimated Requests** | 5,000 requests/day, 100,000 requests/month, 500,000 requests/year |
| **Data Sharing** | "Aggregated results only in peer-reviewed publications. Raw FDC data will not be redistributed. Summary statistics and derived metrics will be shared in open-access publications." |

### 3.3 Teknik Detaylar
| Alan | Değer |
|------|-------|
| **API Endpoint** | `/foods/search`, `/food/{fdcId}`, `/foods/list` |
| **Data Types** | Foundation, SR Legacy, Survey (FNDDS), Branded Foods |
| **Nutrients** | 1003 (Niacin), 1177 (Folate), 1004 (Thiamin), 1005 (Riboflavin), 1006 (Vitamin B6), 1007 (Vitamin B12), 1008 (Energy) |
| **Output Format** | JSON |
| **Rate Limit Compliance** | Exponential backoff, max 10 concurrent connections, cache responses 24h |

---

## 4. BAŞVURU TASLAĞI (KOPYALA-YAPIŞTIR)

### 4.1 USDA FDC API Portal Kayıt Formu
```
First Name: [Adınız]
Last Name: [Soyadınız]
Email: [kurumsal@email.edu]
Organization: [Kurum Adı - örn: "Obesity Mechanism Project / [Üniversite]"]
Organization Type: Academic / Research Institution
Country: Turkey
Phone: [+90 XXX XXX XX XX]

Project Title: Niacin Source Attribution in US Food Supply: Quantifying Contributions from Fortified Grains, Meat/Poultry, Niacinamide-fortified Beverages, and Protein Supplements Using USDA FDC

Project Description: This academic research project aims to quantify the contribution of specific food categories (fortified grains, red meat, poultry, niacinamide-fortified beverages, protein supplements, and supplements) to total niacin intake in the US population. We use NHANES dietary data combined with USDA FDC nutrient values to decompose the observed secular increase in total niacin intake (+3.0 mg/decade) while food folate (proxy for fortified grain intake) has declined. The research aims to inform public health policy on niacin fortification and supplementation.

Intended Use: Academic research, peer-reviewed publication, public health policy analysis

Data Types Needed: Foundation, SR Legacy, Survey (FNDDS), Branded Foods

Nutrients of Interest: Niacin (ID: 1003), Folate (ID: 1177), Protein (ID: 1003), Energy (ID: 1008), Thiamin (ID: 1004), Riboflavin (ID: 1005), Vitamin B6 (ID: 1006), Vitamin B12 (ID: 1007)

Food Categories: Meat/Poultry (beef, pork, chicken, turkey), Fortified cereals/grains, Beverages (energy drinks, sports drinks, vitamin waters), Protein supplements (whey, casein, plant proteins), Dietary supplements (multivitamins, B-complex)

Estimated Requests: 5,000 requests/day, 100,000 requests/month, 500,000 requests/year

Data Sharing: Aggregated results only in peer-reviewed publications. Raw FDC data will not be redistributed. Summary statistics and derived metrics will be shared in open-access publications.

Estimated Requests: 5,000 requests/day, 100,000 requests/month
```

---

## 5. BAŞVURU SONRASI PLAN

### 5.1 API Key Alındıktan Sonra (Hafta 1-2)
| Görev | Süre | Sorumlu |
|-------|------|---------|
| API Key test ve doğrulama | 1 gün | Geliştirici |
| Rate limit test (5000 req/saat) | 1 gün | Geliştirici |
| Cache mekanizması kurulumu (24h TTL) | 1 gün | Geliştirici |
| Hata yönetimi (429, 500, 404) | 1 gün | Geliştirici |
| Mevcut betik güncelleme (API key entegrasyonu) | 1 gün | Geliştirici |

### 5.2 Tam Veri Tarama (Hafta 2-4)
| Kategori | Hedef | Günlük İstek | Tahmini Süre |
|----------|-------|--------------|--------------|
| **Beyaz Et** | 20 besin | ~200 istek | 1 gün |
| **Niacinamide İçecekler** | 30 besin (Branded) | ~300 istek | 1 gün |
| **Protein Takviyeleri** | 20 besin (Branded) | ~200 istek | 1 gün |
| **Fortifiye Tahıllar** | 30 besin (Branded) | ~300 istek | 1 gün |
| **Kırmızı Et (Ek)** | 15 besin | ~150 istek | 1 gün |
| **Toplam** | **100 besin** | **~1150 istek** | **~5 gün** |

### 5.3 Veri İşleme ve Analiz (Hafta 4-6)
| Aşama | Süre | Çıktı |
|-------|------|-------|
| Veri temizleme ve standartlaştırma | 3 gün | Temiz CSV/Parquet |
| Porsiyon başına niacin hesaplaması (FNDDS birleştirme) | 2 gün | mg/porsiyon, mg/100g, mg/100kcal |
| Marka bazlı varyans analizi | 2 gün | Min/Med/Max/Çeyreklik |
| NHANES besin kodlarıyla birleştirme (FNDDS) | 3 gün | Katkı oranları güncellenmiş |
| Sonuçlar raporu ve görselleştirme | 2 gün | Final rapor |

---

## 6. VERİ KALİTESİ VE DOĞRULAMA

### 6.1 Kalite Kontrol Noktaları
| Kontrol | Kriter | Eylem |
|---------|--------|-------|
| **Eksik niacin değeri** | >%5 besinde niacin NaN | Logla, manuel kontrol |
| **Aşırı değer** | Niacin >100 mg/100g | Manuel doğrulama |
| **Porsiyon tutarsızlığı** | Serving size 0 veya NaN | 100g bazına çevir |
| **Duble kayıt** | Aynı fdcId tekrarlı | İlkini al, logla |
| **Birim tutarsızlığı** | mg vs µg karışımı | Unit kontrolü, dönüştür |

### 6.2 Doğrulama Kriterleri
| Kategori | Beklenen Aralık | Dışarıda Kalırsa |
|----------|----------------|------------------|
| **Kırmızı Et** | 15-30 mg/100g | Manuel kontrol |
| **Beyaz Et** | 8-18 mg/100g | Manuel kontrol |
| **İçecekler** | 5-30 mg/100ml | Etiket kontrolü |
| **Protein Takviyeleri** | 20-80 mg/100g | Etiket kontrolü |
| **Tahıllar** | 3-15 mg/100g | USDA SR kontrolü |

---

## 7. ÇIKTI DOSYALARI (GÜNCELLENMESİ GEREKEN)

| Dosya | Güncellenecek Alanlar |
|-------|----------------------|
| `va17d_fdc_niasin_detay.csv` | Tüm kategorilerden 100 besin → ~100 satır |
| `va17d_fdc_niasin_kategori_ozet.csv` | Gerçek FDC verisiyle güncellenen katkı oranları |
| `tur-81-va17d-fdc-niasin-kaynak-derinlestirme.md` | Gerçek FDC verileriyle güncellenmiş tablo |
| `README.md` | TUR 81 özeti güncellenmiş veriyle |
| `soru-haritasi.md` | VA-17d satırı FDC derinleştirme tamamlandı notu |

---

## 8. ZAMAN ÇİZELGESİ ÖZETİ

| Hafta | Milestone | Sorumlu |
|-------|-----------|---------|
| **1** | API Key başvurusu + onay | Araştırmacı |
| **1-2** | API entegrasyon, test, cache | Geliştirici |
| **2-4** | Tam veri tarama (100 besin) | Geliştirici |
| **4-6** | Veri işleme, birleştirme, analiz | Analist |
| **6-7** | Rapor yazımı, TUR dosyası güncelleme | Araştırmacı |
| **Toplam** | **~6-7 hafta** | |

---

## 8. BÜTÇE VE KAYNAKLAR

| Kalem | Maliyet | Not |
|-------|---------|-----|
| **USDA FDC API Key** | $0 (Akademik) | Ücretsiz |
| **Geliştirici süresi** | ~20 saat | İç kaynak |
| **Analist süresi** | ~15 saat | İç kaynak |
| **Depolama/Bant genişliği** | Minimal | Yerel + Bulut |
| **Toplam** | **$0 (Nakit)** | Zaman kaybı hariç |

---

## 9. RİSK YÖNETİMİ

| Risk | Olasılık | Etki | Azaltıcı |
|------|----------|------|----------|
| API Key reddi | Düşük | Yüksek | Akademik proje, açık bilim politikası uygun |
| Rate limit (yine) | Orta | Orta | Cache 24h, exponential backoff, batch requests |
| Branded Foods eksik | Orta | Orta | SR Legacy + Foundation ile tamamla |
| Veri kalitesi düşük | Düşük | Orta | QC kontrolleri otomatik |
| API değişikliği | Düşük | Düşük | Version pinning, changelog takibi |

---

## 10. ONAY VE BAŞLAMA

| Rol | İsim | İmza | Tarih |
|-----|------|------|-------|
| **Proje Lideri** | [İsim] | | |
| **Veri Bilimci** | [İsim] | | |
| **Etik Kurul / IRB** | [Gerekirse] | | |

---

**Belge Versiyonu:** 1.0
**Tarih:** 2026-10-10
**Durum:** Hazır — Başvuru için hazır
**Sonraki Adım:** USDA FDC API Portal'a kayıt → resmi key alma → betik güncelleme → tam tarama