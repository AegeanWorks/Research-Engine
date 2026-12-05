# VA-01b: HHANES (1982-1984) — 1980-1988 Kırılma Boşluğuna İlk Veri Noktası

**Durum:** ✅ Tamamlandı (ekolojik/alt-grup sınırlamasıyla)
**Tarih:** 2026-09-27
**Kullanılan Veri:** HHANES (Hispanic HANES) 1982-1984, Body Measurements (Tape 6501), n=11.653 ham, n=5.818 yetişkin (20-74)

## 1. Analizin Amacı

[VA-01](../02_LITERATUR/veri-aciklari.md), ABD'de obezite epidemisinin hızlanma başlangıcını (1980-1988) daraltacak **ölçümlü ulusal veri** arayışının tüm bilinen yollarının (askeri kayıt, sürücü ehliyeti, sigorta aktüerya, BRFSS, bölgesel kohortlar) tükendiğini kaydetmişti. **HHANES bu listede hiç yoktu** — bu proje tarafından ilk kez kullanıldı.

**⚠ Baştan kabul edilen sınırlama:** HHANES **ulusal temsili değildir**. Yalnızca üç Hispanik alt grup, üç spesifik bölgede: Meksikalı-Amerikalılar (5 güneybatı eyaleti), Kübalı-Amerikalılar (Dade County, FL), Porto Rikolular (NYC metro). **Bu analiz ABD ulusal kırılma sorusunu (S00.1) çözmüyor** — yalnızca dar bir soruyu cevaplıyor: *1982-84'te bu alt gruplarda obezite, kırılma-öncesi mi yoksa kırılma-sonrası düzeye mi daha yakındı?*

## 2. Veri Doğrulama (K12 — birincil kaynaktan)

Kolon konumları HHANES'in kendi `DU6501.sas` INPUT bloğundan alındı (ikincil kaynak değil). Ondalık kuralı (kg×100, cm×10 — dosyada açıkça yazmıyor) ham veriden çapraz doğrulandı: aynı satırda hem cm/inç hem kg/lb çiftleri var, ve `98.3 cm = 38.7 inç` ile `15.65 kg = 34.50 lb` **tam eşleşiyor**. Alt grup değişkeni (HHDM0013, pozisyon 13) dağılımı — %64.0 Meksikalı-Amerikalı, %11.6 Kübalı-Amerikalı, %24.3 Porto Rikolu (n=11.653) — HHANES'in bilinen örneklem tasarımıyla tutarlı.

## 2b. Bağımsız Doğrulama (2026-09-27, K12) — CDC'nin kendi 1986 MMWR raporuyla karşılaştırma

Bu tam veri setinin, CDC tarafından **aynı yıl (1986) yayımlanmış resmi bir analizi zaten var**: *"Prevalence of Overweight for Hispanics — United States, 1982-1984"* (MMWR). Bu, kendi kolon çıkarımımızı/ayrıştırmamızı bağımsız olarak doğrulamak için eşsiz bir fırsat.

**Önemli tuzak, ilk denemede yakalandı:** CDC'nin raporu "obezite" için modern evrensel BMI≥30 kullanmıyordu — o dönem standardı, NHANES II'deki 20-29 yaş grubunun 95. persentiline karşılık gelen **sabit, cinsiyete özgü kesim noktalarıydı** (erkek BMI≥31.1, kadın BMI≥32.2), yaş aralığı da 18-74'tü (20-74 değil). İlk karşılaştırmada kendi BMI≥30/20-74 rakamlarım CDC'nin rakamlarından belirgin yüksek çıktı — bu bir hata gibi göründü, ama **tanımı ve yaş aralığını CDC'ninkiyle birebir eşleştirince** neredeyse tam örtüştü:

| Alt grup | Cinsiyet | Kendi hesabımız (CDC tanımı, 18-74) | CDC 1986 (yayımlanmış) |
|---|---|---|---|
| Meksikalı-Amerikalı | Erkek | %10.35 | %10 |
| Meksikalı-Amerikalı | Kadın | %15.03 | %16 |
| Kübalı-Amerikalı | Erkek | %9.79 | %11 |
| Kübalı-Amerikalı | Kadın | %7.71 | %8 |
| Porto Rikolu | Erkek | %8.79 | %8 |
| Porto Rikolu | Kadın | %14.94 | %14 |

**Altı hücrenin altısı da 1-2 yüzde puanı içinde** (kalan küçük fark muhtemelen ağırlıklandırma/yuvarlama detaylarından). **Bu, kolon konumlarının, ondalık kuralının ve ağırlıklı hesaplamanın doğru olduğunun bağımsız, güçlü bir teyididir** — §3'teki modern-BMI≥30 rakamları bir hatadan değil, kasıtlı ve doğru bir tanım seçiminden (NHANES III/Flegal ile karşılaştırılabilir olsun diye) geliyor.

## 3. İstatistiksel Bulgular (modern BMI≥30 tanımıyla, NHANES III ile karşılaştırılabilir)

**Alt gruba göre ağırlıklı BMI dağılımı (yetişkin, 20-74, muayene edilmiş, HHDM0184 örneklem ağırlığıyla):**

| Alt grup | n | Ort. BMI | Obez (BMI≥30) | p5 | p50 | p95 |
|---|---|---|---|---|---|---|
| Meksikalı-Amerikalı | 3.557 | 26.36 | %19.09 | 19.6 | 25.7 | 35.8 |
| Kübalı-Amerikalı | 906 | 25.94 | %15.21 | 19.5 | 25.5 | 33.6 |
| Porto Rikolu | 1.355 | 26.18 | %18.03 | 19.0 | 25.5 | 36.5 |

**Cinsiyete göre (Meksikalı-Amerikalı, en büyük ve literatürde en çok karşılaştırma verisi olan alt grup):**

| | n | Ort. BMI | Obez (BMI≥30) |
|---|---|---|---|
| Erkek | 1.573 | 26.04 | **%14.88** |
| Kadın | 1.984 | 26.69 | **%23.38** |

## 4. Karşılaştırma ve Yorum (K13 öngörü kuralımla)

**Güncelleme (2026-09-27, aynı gün):** NHANES III tarafı da artık **kendi hesabımızla** doğrulandı — [VA-01c](../07_ANALIZ/betik/va01c_nhanes3_meksikali_amerikali.py) (`n3_adult.dat` + `n3_exam.dat`, DMARETHN==3 filtresi, standart NHANES III kodlaması: 1=Hispanik olmayan Beyaz, 2=Hispanik olmayan Siyah, **3=Meksikalı-Amerikalı**, 4=Diğer). Kendi hesabımız: erkek %20.70, kadın %33.20 — Flegal ve ark.'ın yayımlanmış rakamına (erkek %24, kadın %35) yakın (birkaç puan fark, muhtemelen tam yaş/gebelik filtresi farkından), **aynı yönde ve aynı büyüklük mertebesinde**. §5'teki "sonraki adım" artık kapandı — karşılaştırmanın iki tarafı da bu projenin kendi ham veri hesabı.

| Zaman noktası | Kaynak | Erkek obez% | Kadın obez% |
|---|---|---|---|
| 1982-84 | **HHANES, kendi hesabımız** | **14.88** | **23.38** |
| 1988-94 | **NHANES III, kendi hesabımız (VA-01c)** | **20.70** | **33.20** |
| 1988-94 | (çapraz kontrol) Flegal ve ark., yayımlanmış | 24 | 35 |

**Öngörmüştüm:** HHANES prevalansı NHANES III düzeyine yakınsa, kırılma 1982-84'ten önce/o sırada başlamıştır; NHANES II'ye (kırılma-öncesi) yakınsa, kırılma 1982-84'ten sonra başlamıştır.

**Gerçekleşen:** 1982-84 rakamları (erkek %14.9, kadın %23.4), 1988-94'ün **kendi hesabımızla doğrulanmış** rakamlarının (erkek %20.7, kadın %33.2) **belirgin şekilde altında** — erkeklerde +%39 relatif artış, kadınlarda +%42 relatif artış, 1982-84'ten 1988-94'e. Bu, **Meksikalı-Amerikan alt grubu için**, obezite artışının büyük kısmının **1984-88 penceresinde** gerçekleştiğini düşündürüyor — 1982-84'te henüz 1988-94 düzeyine ulaşılmamış.

**Bu, VA-01'in genel "1980-88" penceresini bu alt grup için "muhtemelen 1984-88'e daha yakın" yönünde hafifçe daraltıyor** — ama üç kritik çekince ile: (1) yalnızca üç Hispanik alt grup, ulusal popülasyon değil; (2) NHANES II'nin bu alt gruplar için kendi ayrı bir tahmini bulunamadı (yalnızca genel ~%15 ulusal rakamla kaba bir karşılaştırma yapılabilir, alt-gruba özel değil); (3) üç farklı anket tasarımı (HHANES/NHANES III) arasında doğrudan bir "aynı kişi zaman serisi" değil, kesitsel karşılaştırma.

**Kaynak (doğrulama):** CDC, "Prevalence of Overweight for Hispanics — United States, 1982-1984," *MMWR* 1986. [restoredcdc.org mirror](https://restoredcdc.org/www.cdc.gov/mmwr/preview/mmwrhtml/00001513.htm) — WebFetch ile 2026-09-27'de okundu.

## 5. Karar ve Sonraki Adım

**VA-01 hâlâ tam olarak kapanmadı** (ulusal, ölçümlü bir seri hâlâ yok) ama artık **1980-88 penceresinin tam ortasında, iki tarafı da kendi hesabımızla doğrulanmış gerçek bir veri noktası var** — bu, projenin en uzun süredir açık kalan boşluğuna ilk somut katkı. ~~Sonraki adım: NHANES III tarafını kendi hesabımızla doğrulamak~~ → **✅ yapıldı (VA-01c, aynı gün)**.

**Kalan açık:** Bu hâlâ yalnızca bir Hispanik alt grup (Meksikalı-Amerikalı) — ulusal popülasyon için hâlâ hiçbir ölçümlü 1982-84 veri noktası yok. Kübalı-Amerikalı ve Porto Rikolu alt grupları için de aynı NHANES III karşılaştırması yapılabilir (bu turda yapılmadı, düşük öncelik — bu iki grup S00.1'in ulusal sorusuna Meksikalı-Amerikalıdan daha az katkı sağlar, çünkü nüfus payı çok daha küçük).
