# VA-26c · KOLAJEN VI / MMP FİBROZİS YOLU: İNSAN GENETİK DESTEĞİ — ANALİZ RAPORU

**Tarih:** 2026-09-25 (2026-09-25'te tablo düzeltildi — bkz. not) · **Kanıt kodu:** D3/E1 (Open Targets — genetik ilişki skoru, birleştirilmiş GWAS)

> ⚠ **DÜZELTME (2026-09-25, doğrulama turunda bulundu):** Kalibrasyon tablosunda FTO/MC4R'ın Obez-genetik/Obez-literatür sütunları ve ACTB'nin Obez-literatür sütunu "—" (veri yok) gösteriliyordu; CSV'de bu hücrelerin **gerçek değerleri** vardı (FTO 0.974/0.987, MC4R 0.916/0.976, ACTB literatür 0.169) — yalnızca ACTB'nin obez-genetik hücresi gerçekten boş. Tablo düzeltildi; ana bulgu (kollajen VI/MMP genlerinde BMI-genetik kaydı yok) değişmedi.
**Kaynak:** Open Targets Platform v4, VA-26 ile aynı boru hattı ve kalibrasyon
**Betik:** [va26c_kolajen_fibrozis.py](betik/va26c_kolajen_fibrozis.py) · **Test ettiği:** [S13.2](../01_SORULAR/tur-13-pfk-hipotalamus-mmp-interstisyel.md) (kolajen VI/endotrofin × [VA-22](VA22-RAPOR.md) yakınsaması)

---

## 1. SORU VE ÖNGÖRÜ (K13)

[Tur 13](../01_SORULAR/tur-13-pfk-hipotalamus-mmp-interstisyel.md) Ö3, kollajen VI'nın (fare KO, Khan 2009) adipoz genişleyebilirliğini kısıtladığını ve bunun [VA-22](VA22-RAPOR.md)'nin bağımsız "subkutan kilitleniyor, fazlası visserale taşıyor" bulgusuyla yapısal olarak örtüştüğünü bulmuştu. Ama bu ikisi de **fare KO deneyi** ve **tanımlayıcı insan DXA verisi** — hiçbiri insan **genetik** kanıtı değil. VA-26'nın 59 genlik taramasında kolajen VI/MMP ailesi yoktu.

**Önceden yazılan öngörü:** Kollajen VI genlerinin FTO/MC4R düzeyinde güçlü bir GWAS sinyali **taşımayacağını** bekliyordum — yapısal ECM genleri tipik olarak GWAS'ta sessiz kalan sınıftandır (VA-26'nın kendi NNMT/AVPR1A örnekleri gibi), ve BMI GWAS'ı fibrozis gibi spesifik bir fenotipi yakalamak için tasarlanmamıştır.

## 2. BULGU — öngörü doğrulandı, ama beklenenden de sert: kayıt bile yok

| Gen | BMI-genetik | Obez-genetik | Obez-literatür | Not |
|---|---|---|---|---|
| FTO *(kontrol)* | **0.987** | 0.974 | 0.987 | Ölçeğin üst ucu |
| MC4R *(kontrol)* | **0.980** | 0.916 | 0.976 | Ölçeğin üst ucu |
| ACTB *(negatif kontrol)* | 0.106 | — *(gerçekten boş)* | 0.169 | — |
| MMP2 | **0.299** | — | 0.380 | Tek zayıf/orta sinyal |
| COL6A1 | **— (kayıt yok)** | — | 0.046 | |
| COL6A2 | **— (kayıt yok)** | — | 0.052 | |
| COL6A3 | **— (kayıt yok)** | — | 0.436 | Endotrofin kaynağı, yine de kayıt yok |
| MMP9 | **— (kayıt yok)** | — | 0.446 | |
| MMP14 | **— (kayıt yok)** | — | **0.849** | En yüksek literatür skoru, sıfır genetik kayıt |
| TGFB1 | **— (kayıt yok)** | — | 0.774 | Endotrofin sinyal yolu, sıfır genetik kayıt |

**Öngörülenden farklı olan şey:** "Zayıf skor" değil, **çoğu gende BMI için hiç GWAS ilişki kaydı bile yok** (VA-26'daki en düşük skorlar bile 0.04-0.07 gibi küçük ama var olan sayılardı; burada altısı tamamen boş). Yalnızca MMP2 ölçülebilir bir skor (0.299, "zayıf/orta") taşıyor.

**⚠ En çarpıcı ayrıntı — literatür/genetik ayrışması:** MMP14 ve TGFB1, obezite literatüründe en çok yazılan iki gen (literatür skoru 0.849 ve 0.774 — VA-26'daki en yüksek literatür skorlarıyla kıyaslanabilir düzeyde) ama **ikisinin de BMI için hiçbir GWAS kaydı yok**. Bu, projenin kendi VA-26 uyarısını (§39 "`literature` skoru kanıt değildir — o gen-hastalık çiftinin ne kadar YAZILDIĞINI ölçer, ne kadar DOĞRU olduğunu değil") kendi verisiyle bir kez daha doğruluyor: mekanizma literatürde çok tartışılan bir gen, popülasyon genetiğinde tamamen sessiz olabilir.

## 3. YORUM — ⚠⚠ YOKLUK ÇÜRÜTME DEĞİLDİR (VA-26 kuralı aynen geçerli)

Bu sonuç, kollajen VI/endotrofin mekanizmasını **çürütmüyor**. GWAS, yaygın varyantların popülasyon varyansına toplamsal katkısını ölçer; ECM yapı proteinleri (kollajen VI gibi) güçlü arındırıcı seçilime tabi temel genler olabilir — varyasyon nadiren yaygınlaşır, dolayısıyla GWAS'ta görünmez. Endotrofin etkisi de muhtemelen **GxE** (yüksek kalori/obezite maruziyeti altında ortaya çıkan bir etki) olabilir, ki bu genel popülasyon BMI GWAS'ında zayıf yakalanır.

**Ama bu, S13.2'nin sorduğu soruya dürüst bir cevap:** kollajen VI/endotrofin ↔ VA-22 yakınsaması şu an yalnızca (a) fare nedensel deneyi ve (b) insan tanımlayıcı DXA korelasyonu düzeyinde duruyor; **insan popülasyon genetiği bu köprüyü henüz desteklemiyor** (VA-25b/VA-26'daki ADRA2A, GDF15, LPL gibi genetik-destekli adaylardan farklı olarak).

## 4. H33 VE S13.2'YE ETKİSİ

[Envanter](../03_HIPOTEZLER/aday-mekanizma-envanteri.md)'deki H33 notu güncellenecek: kollajen VI/endotrofin yapısal yakınsaması **genetik destek katmanında test edildi ve boş çıktı** — mekanizma envanterde kalır (fare kanıtı D5/E2 kalitesinde sağlam) ama "üç bağımsız kanıt türü" (fare + insan tanımlayıcı + insan genetik) iddiası **yapılamaz**, yalnızca ilk ikisi elde var.

**S13.2 kapandı** — soru "test edilebilir mi" idi, cevap "evet, test edildi, sonuç boş/zayıf" oldu.

## 5. SINIRLAMALAR

1. Open Targets `genetic_association` skoru **birleştirilmiş** bir metrik (GWAS Catalog + FinnGen + UKB); kayıt yokluğu "hiç çalışılmadı" ile "çalışıldı ama sinyal yok" arasını ayırt etmez.
2. Yalnızca BMI/obezite/bel-kalça oranı EFO terimleri sorgulandı; kollajen VI genleri **kas hastalıkları** (Bethlem miyopati, Ullrich konjenital musküler distrofi) için güçlü genetik kayıt taşıyabilir — bu proje kapsamı dışı, sorgulanmadı.
3. Tek zamanlı sorgu (2026-09-25); Open Targets veritabanı güncellendikçe skorlar değişebilir.

## 6. ÜRETİLEN

`cikti/va26c_kolajen_fibrozis.csv` — 11 gen için BMI/obezite/BKO genetik ve literatür skorları
