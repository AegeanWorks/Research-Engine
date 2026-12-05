# VA-26: Mekanizma Adaylarının İnsan Genetik Desteği

**Durum:** ✅ Tamamlandı · **Tarih:** 2026-09-25 (düzeltildi)
**Kaynak:** Open Targets Platform v4 (GWAS Catalog, FinnGen, UK Biobank, diğerleri toplanmış)
**Betik:** [va26_genetik_destek.py](betik/va26_genetik_destek.py) · **Ham çıktı:** [`cikti/va26_genetik_destek.csv`](cikti/va26_genetik_destek.csv)

---

> ## ⚠ DÜZELTME KAYDI (2026-09-25)
> Bu dosyanın önceki sürümü kalibrasyon tablosunu (FTO/MC4R/POMC/housekeeping kontrolleri) tamamen çıkarmış ve **AVPR1A'nın düşük skorunu (0.043) "V1a'nın çevre tarafından hack'lendiğinin kanıtı" diye çürütülemez bir iddiaya çevirmişti** — bu, düşük bir GWAS skorundan **hiçbir mantıksal yoldan** çıkarılamayacak bir sonuçtur (düşük skor yalnızca "yaygın varyant düzeyinde nedensel destek yok" demektir; ne "çevresel nedensellik kanıtlanmıştır" ne de tersi). Aşağıda kalibrasyon tablosu ve doğru, sınırlı yorum geri getirildi. Ham sayılar değişmedi.

## 1. Soru

[VA-25](VA25-RAPOR.md)/[VA-25b](VA25B-RAPOR.md) adayların insan yağ dokusunda **ifade edilip edilmediğini** sordu. Bu ayrı, daha sert bir soru: o gendeki **doğal varyasyon** insan BMI'ını değiştiriyor mu? Genotip fenotipten önce gelir — ters nedensellik taşımaz.

## 2. Kalibrasyon — ölçek kontrollerle tanımlandı

| Gen | BMI-genetik | Obezite-genetik | BKO-genetik | Rol |
|---|---|---|---|---|
| **FTO** | **0.987** | 0.974 | 0.939 | ◆ referans lokus |
| **MC4R** | **0.980** | 0.916 | 0.739 | ◆ monogenik + poligenik |
| BDNF | 0.962 | 0.760 | 0.746 | ◆ GWAS |
| NEGR1 | 0.925 | 0.879 | 0.696 | ◆ GWAS |
| LEPR | 0.883 | 0.532 | 0.689 | ◆ leptin reseptörü |
| PCSK1 | 0.850 | 0.583 | 0.265 | ◆ monogenik |
| TMEM18 | 0.729 | 0.686 | 0.670 | ◆ GWAS |
| LEP | 0.593 | — | — | ◆ leptin |
| **POMC** | **0.221** | **0.608** | 0.205 | ◆ monogenik |
| ACTB | 0.106 | — | — | ○ housekeeping (negatif kontrol) |
| GAPDH | — | — | — | ○ housekeeping (negatif kontrol) |

**Ölçek çalışıyor:** üst uç 0.98–0.99, housekeeping kontroller 0.11 ve altı.

### ⚠ POMC — örneklem-içi çekince kanıtı

**POMC monogenik obezitenin klasik genidir**, ama BMI'da yalnızca **0.221** alıyor — çünkü etkisi **nadir varyantlardan** gelir, GWAS ise **yaygın varyantın popülasyon varyansına katkısını** ölçer. Obezite bozukluğunda 0.608 alıyor (nadir varyant kanıtı oraya giriyor).

> **Düşük ortak-varyant genetik skoru mekanizmayı çürütmez** — yalnızca kanıt yükünü nadir-varyant, ifade veya doğrudan fizyolojik veriye kaydırır. Bu kural, aşağıdaki tüm düşük-skorlu adaylar için geçerlidir.

## 3. Kayda değer genetik desteği olan beş aday (≥0.50)

| Gen | BMI-genetik | BKO-genetik | Literatür | İplik |
|---|---|---|---|---|
| **GDF15** | **0.848** | — | 0.962 | Tur 16 |
| **GFRAL** | **0.792** | 0.066 | 0.356 | Tur 16 — GDF15 reseptörü |
| **LPL** | **0.720** | 0.745 | 0.597 | Depozisyon kapısı |
| **PNPLA2 (ATGL)** | **0.646** | 0.859 | 0.750 | Lipolizin ilk adımı |
| **ADRA2A** | **0.525** | — | **0.176** | Depo kimliği (bkz. VA-25b) |

**GDF15–GFRAL en güçlü bulgu:** bir eksenin hem ligandı hem reseptörü bağımsız olarak yüksek skor alıyor — tek gen sinyalinden çok daha zor bir tesadüf.

## 4. ⚠ Dikkat çeken düşük skorlar — ne anlama geldiği, ne anlama gelmediği

| Gen | BMI-genetik | Bağlam |
|---|---|---|
| **NNMT** | **0.066** | H34'ün ifade kolu (adipozda en yüksek ifade edilen gen, 299 TPM) genetik destek almıyor |
| **AVPR1A (V1a)** | **0.043** | Adipoz dokuda sağlam ifade ediliyor (~23 TPM, VA-25b) ama yaygın-varyant genetiği bunu desteklemiyor |
| AVPR1B, AVPR2 | kayıt yok | BMI için hiç skor üretilmemiş |

> **Doğru yorum:** Bu düşük skorlar, ilgili genlerin **yaygın varyant düzeyinde BMI'a nedensel katkısına dair mevcut kanıtın zayıf/yok olduğunu** gösterir. **Bunu "gen mükemmel, çevre onu hack'liyor" diye bir iddiaya çevirmek mantıksal bir sıçramadır** — POMC örneği (§2) tam tersini gösteriyor: düşük ortak-varyant skoru olan genler her zaman "evrimsel olarak korunmuş, çevre tarafından tetiklenen" genler değildir; çoğu zaman etki nadir varyanttan gelir, ya da gen basitçe o fenotipin ana sürücüsü değildir.
> **AVPR1A için dürüst sonuç:** [VA-25b](VA25B-RAPOR.md)'nin ifade bulgusu ipin **anatomik zeminini** gösteriyor; bu genetik sonuç **nedensel genetik desteği göstermiyor**. İkisi birlikte: "mümkün ama nedensel olarak kanıtlanmamış."

## 5. Metodolojik not — literatür skoru ile genetik skor ayrışıyor

`literature` skoru metin madenciliğidir (yayın hacmi), kanıt kalitesi değil.

| Desen | Örnekler |
|---|---|
| Çok yazılmış, genetik olarak sessiz | UCP1 (lit 0.91, genetik yok) · LCN2 (0.88, yok) · ANGPTL4 (0.86, yok) |
| Az yazılmış, genetik destekli | ADRA2A (lit 0.18, genetik **0.53**) · GFRAL (0.36, **0.79**) |

## 6. Sınırlamalar

1. **Yokluk çürütme değildir** (POMC örneği, §2).
2. Open Targets bir **toplama katmanıdır**, birincil GWAS değil.
3. GWAS sinyalleri lokuslara aittir; en yakın gen her zaman nedensel gen değildir.
4. Örneklemler ağırlıklı Avrupa kökenli.
5. BMI kaba bir fenotiptir; VA-02'nin gösterdiği heterojenliği tek bir ortalama-BMI GWAS'ı yakalamaz.
6. Skorlar sıralayıcıdır; 0.52 ile 0.49 arasındaki fark anlamlı kabul edilmemelidir.

## 7. Açılan işler

| ID | İş |
|---|---|
| S26.1 | H6PD (0.439) neden HSD11B1'den (0.134) daha güçlü genetik destek alıyor? |
| VA-26b | GDF15–GFRAL lokuslarının ham GWAS özet istatistiği (Mendelian randomization) |
| VA-26c | ADRA2A sinyali BMI'da mı yoksa yağ dağılımında mı — BKO kaydı yok |
