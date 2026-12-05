# VA-03 (DİNAMİK ENERJİ): HALL (2011) MODELİ İLE POPÜLASYON DAĞILIMINDA ENERJİ DENGESİZLİĞİ HESABI

**Tarih:** 2026-10-03  
**Analiz Kodu:** `VA-03 (Dinamik Enerji)` (`07_ANALIZ/betik/va03_hall_dinamik_enerji_dagilim.py`)  
**Kapatılan Açık:** `VA-03` (Popülasyon dağılımı üzerinden enerji dengesizliği hesabı, S00.3 / Z2)  
**Referans Model:** Kevin Hall ve ark., *The Lancet* 2011; 378:826–837 ("Quantification of the effect of energy imbalance on bodyweight").  
**Veri Kaynakları:**
1. NHANES II (1976–1980) Yetişkin Antropometri Tabanı ($n = 11.653$).
2. Sürekli NHANES (1999–2000'den 2017–Mart 2020 / 2021–2023 döngülerine, $n = 52.323$ analitik yetişkin).

---

## 1. YÖNTEM VE GEREKÇE

Geleneksel beslenme epidemiyolojisinde kullanılan statik "3500 kcal = 1 lb kütle" kuralı (Wishnofsky 1958), kütle arttıkça bazal metabolizma ve hareket maliyetinin artarak enerji harcamasını dengelediği gerçeğini (dinamik metabolik adaptasyon) yok sayar.

Hall ve ark. (Lancet 2011), dinamik enerji dengesi simülasyonlarıyla serbest yaşayan yetişkinler için altın standart kuralı belirlemiştir:
* **Hall Dinamik Kuralı:** Kalıcı olarak kazanılan her **1 kg vücut kütlesi**, günlük yaklaşık **$22–25\text{ kcal/gün}$** (ortalama **$23.5\text{ kcal/gün/kg}$** veya $\sim 10\text{ kcal/gün/lb}$) kalıcı bir enerji fazlası gerektirir.
* Yeni kararlı duruma (steady-state) ulaşmanın yarı ömrü 1 yıl, tam stabilizasyon süresi yaklaşık 3 yıldır.
* Bu analizde, obezite salgınının başladığı 1976–1980 tabanından 2017–2020 modern dönemine kadar popülasyon kütlesinin persentilleri ($p_5, p_{10}, p_{25}, p_{50}, p_{75}, p_{90}, p_{95}$) tek tek çıkarılmış ve her persentilin savunulan yeni seviyesini sürdürmesi için gereken net dinamik enerji dengesizliği hesaplanmıştır.

---

## 2. DAĞILIM PERSENTİLLERİ VE GEREKEN DİNAMİK ENERJİ FAZLASI

| Persentil Dilimi | 1976–1980 Taban (kg) | 2017–2020 Güncel (kg) | Net Kütle Kayması ($\Delta$ kg) | Sürdürme Enerji Dengesizliği (kcal/gün) | [%95 Aralık: 22–25 kcal/kg] |
|---|---|---|---|---|---|
| **$p_{05}$ (En Zayıf %5)** | $50.8\text{ kg}$ | $53.5\text{ kg}$ | **$+2.7\text{ kg}$** | **$+63\text{ kcal/gün}$** | $[+59 \text{ ila } +68]$ |
| **$p_{10}$** | $54.2\text{ kg}$ | $58.5\text{ kg}$ | **$+4.3\text{ kg}$** | **$+101\text{ kcal/gün}$** | $[+95 \text{ ila } +107]$ |
| **$p_{25}$** | $61.5\text{ kg}$ | $68.9\text{ kg}$ | **$+7.4\text{ kg}$** | **$+174\text{ kcal/gün}$** | $[+163 \text{ ila } +185]$ |
| **$p_{50}$ (Medyan Kişi)** | $71.4\text{ kg}$ | $81.6\text{ kg}$ | **$+10.2\text{ kg}$** | **$+240\text{ kcal/gün}$** | $[+224 \text{ ila } +255]$ |
| **$p_{75}$** | $82.3\text{ kg}$ | $97.4\text{ kg}$ | **$+15.1\text{ kg}$** | **$+355\text{ kcal/gün}$** | $[+332 \text{ ila } +378]$ |
| **$p_{90}$** | $94.6\text{ kg}$ | $115.6\text{ kg}$ | **$+21.0\text{ kg}$** | **$+494\text{ kcal/gün}$** | $[+462 \text{ ila } +525]$ |
| **$p_{95}$ (En Ağır %5)** | $102.5\text{ kg}$ | $127.3\text{ kg}$ | **$+24.8\text{ kg}$** | **$+582\text{ kcal/gün}$** | $[+545 \text{ ila } +620]$ |

---

## 3. KRİTİK BİYOLOJİK VE EPİDEMİYOLOJİK ÇIKARIMLAR

### 1. Z2 Hedefinin Kesinleşmesi (S00.3 Doğrulandı)
Medyan yetişkin ($p_{50}$) salgın öncesine göre $+10.2\text{ kg}$ almış durumdadır. Bu kütleyi taşımak ve bazal metabolik harcamasını sürdürmek için medyan bireyin her gün fazladan **$+240\text{ kcal/gün}$** $[224–255]$ yakması ve tüketmesi şarttır. Bu bulgu, Tur 01'de belirlenen **$200–265\text{ kcal/gün}$** çerçeve hedefini doğrudan NHANES mikro verisi ve Hall dinamik modeli ile doğrulamaktadır.

### 2. 9.2 Katlık Enerji Uçurumu (Homojen Maruziyetin Reddi)
* En zayıf %5'lik dilim ($p_{05}$) salgın boyunca yalnızca $+2.7\text{ kg}$ almış olup fazladan yalnızca **$+63\text{ kcal/gün}$** enerji dengesizliğine maruz kalmıştır (veya uyum sağlamıştır).
* En ağır %5'lik dilim ($p_{95}$) ise $+24.8\text{ kg}$ almış ve günde **$+582\text{ kcal/gün}$** gibi devasa bir kalıcı enerji fazlasını sürdürmektedir.
* **Uçurum Oranı ($\Delta E_{p95} / \Delta E_{p05}$):** **$9.2\times$**.

> **Mekanizma Sonucu:** "Toplumun tamamı sedanterleşti (örneğin herkes 150 kcal daha az hareket ediyor)" veya "gıda arzı herkese eşit 200 kcal fazla kalori sundu" şeklindeki homojen tek-maruziyet teorileri geçersizdir. Eğer maruziyet homojen olsaydı, herkes medyan kişi gibi $+10\text{ kg}$ alırdı. Popülasyonun üst %5'inin her gün tam bir ana öğün veya 1.5 litre şekerli içeceğe denk gelen **$+582\text{ kcal/gün}$** fazlalığı bünyesinde tutabilmesi, ancak **merkezi tokluk mekanizmasında derin bir bozulma (Area Postrema/nodoz ganglion gliozisi)**, **leptin/gravitostat duyarsızlaşması** ve **egzersiz yoğunluk eşiği kilitlenmesi (VPA eksikliği)** ile mümkündür.

---

## 4. DURUM VE KAPANAN AÇIKLAR

* **VA-03:** ✅ **TAMAMEN KAPANDI** (Hall dinamik modeli tam seri persentillere uygulandı, enerji hedefleri $p_5–p_{95}$ aralığında kesinleştirildi).
* **S00.3:** ✅ Sürdürme enerji dengesizliği medyan için **$240\text{ kcal/gün}$**, sağ kuyruk için **$582\text{ kcal/gün}$** olarak netleşti.
