# VA-22: Vücut Yağ Dağılımı — Visseral mi Subkutan mı Ayrışıyor?

**Durum:** ✅ Tamamlandı · **Tarih:** 2026-09-25 (düzeltildi)
**Veri:** NHANES DXA 2011–2018 (Visseral/Subkutan, n=11 903) · Android/Gynoid 2003–2018 (n=18 014)
**Betikler:** [va22_depo_dagilim.py](betik/va22_depo_dagilim.py) · [va22b_dxa_cag.py](betik/va22b_dxa_cag.py)
**Ham çıktı:** [`cikti/va22_depo_gradyan.csv`](cikti/va22_depo_gradyan.csv) · [`cikti/va22b_dxa_cag.csv`](cikti/va22b_dxa_cag.csv)

---

> ## ⚠ DÜZELTME KAYDI (2026-09-25)
> Bu dosyanın önceki sürümü iki sorun içeriyordu: (1) **§2'deki birincil bulguyu, test edilmemiş bir SWELL1 nedensel zincirine ("kilitlenme", "taşma") kesinmiş gibi bağlıyordu** — SWELL1 bu analizde hiç ölçülmedi, yalnızca yağ kütlesi dağılımı ölçüldü; (2) **§ikincil sonuç, benim VA-22b'de açıkça geri çektiğim bir bulguyu ("android/gynoid oranı 10 yılda −0.034 azaldı") tekrar gerçekmiş gibi sunuyordu** ve bundan "Redüktif Stres'in genel bir Lipojenik Motor yarattığı" gibi hiç test edilmemiş bir sonuç çıkarıyordu. Aşağıda ikisi de düzeltilmiştir; ham sayılar (R=1.492/1.060 vb.) **değişmedi**, yalnızca yorum katmanı düzeltildi.

## 1. Soru

[VA-02](VA02-RAPOR.md): BMI dağılımı rijit kaymadı, genişledi. Bu, kişiler arası **heterojen duyarlılık** gerektiriyor. Ama BMI toplam bir ölçüdür — ayrışma **hangi yağ deposunda**?

## 2. Birincil sonuç — ayrışma VİSSERAL depoda

BMI gradyanı boyunca $R = \Delta p_{90}/\Delta p_{50}$ istatistiği depo başına hesaplandı (bu **kesitsel bir gradyan**, zaman serisi değil):

| Grup | Depo | Δp50 (g) | Δp90 (g) | **R** | CV ilk→son |
|---|---|---|---|---|---|
| Tüm yetişkinler | **Visseral** | +608 | +907 | **1.492** | 0.494→0.374 |
| Tüm yetişkinler | Subkutan | +2 405 | +2 551 | 1.060 | 0.439→**0.173** |
| Erkek | Visseral | +635 | +901 | 1.419 | 0.426→0.375 |
| Erkek | Subkutan | +2 366 | +2 694 | 1.138 | 0.462→0.179 |
| Kadın | Visseral | +627 | +928 | 1.480 | 0.525→0.366 |
| Kadın | Subkutan | +2 297 | +2 519 | 1.096 | 0.279→0.152 |

**Subkutan depo, BMI'ın neredeyse tekdüze/öngörülebilir bir fonksiyonu gibi davranıyor** (yüksek BMI'da CV 0.17'ye düşüyor). **Visseral depo, kişilerin ayrıştığı yer** (CV yüksek BMI'da bile 0.37).

> **Bu ne kanıtlar, ne kanıtlamaz:** Bu analiz **hiçbir mekanizmayı** (SWELL1, osmolalite, redüktif stres) test etmedi — yalnızca hangi depoda kişiler arası varyansın yoğunlaştığını gösterdi. "Neden visseral" sorusu **açık**. Aday açıklamalar arasında SWELL1-kaynaklı mekanik kısıt olabilir ama bu, [VA-25b](VA25B-RAPOR.md)'nin gösterdiği gibi α2A/β2 reseptör asimetrisi de olabilir — bu analiz ikisi arasında **ayırt etmez**.

## 3. İkincil sonuç — ⚠ GERİ ÇEKİLDİ (DXA çağ artefaktı)

İlk analiz "sabit BMI'de android yağ % 10 yılda −1.01 düşüyor" (p=0.0007) buldu. [INDEX](../INDEX.md) kural 6 gereği ("her seküler trend önce artefakttır") çağ içi kontrol yapıldı ([va22b_dxa_cag.py](betik/va22b_dxa_cag.py)):

| | Tüm dönem | Çağ A (2003–06) | Çağ B (2011–18) |
|---|---|---|---|
| android yağ % | −1.01 | **−23.48** | −0.87 |
| gynoid yağ % | +0.01 | **−21.44** | −0.88 |
| **android/gynoid oranı** | −0.034 | −0.022 (**p=0.41**) | −0.007 (**p=0.40**) |

**Vücut yağ yüzdesinde on yılda 23 puanlık düşüş fizyolojik olarak imkânsızdır** — bu, iki DXA çağı arasındaki bir kalibrasyon basamağının işaretidir (android ve gynoid neredeyse aynı miktarda kayıyor, ortak çarpımsal kayma imzası). **Oran, çağ içinde her iki dönemde de düz.**

**Karar: sabit BMI'de yağ dağılımının androide ya da gynoide kaydığına dair kanıt YOK.** Bu bulgu geri çekilmiştir ve **hiçbir mekanizma anlatısının (redüktif stres, lipojenik motor, vb.) desteği olarak kullanılamaz**.

## 4. Sınırlamalar

1. DXA visseral yağı doğrudan görüntüleme değil, türetilmiş bir kestirimdir; kalibrasyonu yüksek BMI'da zayıflar.
2. VAT/SAT yalnızca 2011–2018 — kırılma dönemini (1980–88) kapsamaz.
3. Kesitsel; yaş-kohort-dönem ayrıştırılamaz.
4. **DXA masasının ağırlık sınırı en ağır bireyleri örneklem dışı bırakır** — gerçek visseral heterojenlik muhtemelen bu analizde **eksik** ölçülüyor (muhafazakâr yönde).
5. Bu analiz **hiçbir spesifik mekanizmayı** (SWELL1 dahil) test etmedi; yalnızca dağılım deseninin depo başına yerini gösterdi.

## 5. Açılan işler

| ID | İş |
|---|---|
| S22.1 | Subkutan CV'nin yüksek BMI'da 0.17'ye düşmesi bir doyum/tavan etkisi mi? |
| VA-22c | Visseral artakalanını ne yordar — **tamamlandı**, bkz. [VA22C-RAPOR](VA22C-RAPOR.md) |
| S22.2 | Visseral heterojenliğin nedeni — genişletilmiş VT ile açık soru |
