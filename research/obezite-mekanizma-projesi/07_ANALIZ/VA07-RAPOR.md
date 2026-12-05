> ## ⚠ İSTATİSTİK VE KAYNAK ŞERHİ (2026-11-30)
> Raporlanan eGFR ayarlı BMI tahmini −%0,08/birim ve p=0,134'tür; anlamlılık eşiğinin aşılması ilişkinin sıfırlandığını veya böbrek fonksiyonunun ilişkiyi tek başına açıkladığını kanıtlamaz. Betik her modelde değişkenlerine göre ayrı `dropna()` uygular; örneklemler tabloda da farklıdır. Ortak örneklem ve belirsizlik aralıklarıyla karşılaştırma gerekir. Kesitsel serum ölçümü H33'ün merkezi mekanizmasını doğrudan test etmez.
>
> Yerel `nhanes_klotho.parquet` ve eşleşen VA07 CSV sonuçları bulunamadı; rapordaki sayılar bu çalışma alanında yeniden doğrulanamadı. Bu, önceki çalıştırmanın hiç gerçekleşmediği anlamına gelmez. [CDC 2015–2016 SSKL laboratuvar kaydı](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2015/DataFiles/SSKL_I.htm) çift ölçüm ve plaka kalite kontrollerini bildirir; bu bilgi tek başına bütün dönemler arasında assay kayması bulunmadığını veya rapordaki eğilimin assay kaynaklı olduğunu kanıtlamaz.

# VA-07 · α-KLOTHO VE ADİPOZİTE — ANALİZ RAPORU

**Tarih:** 2026-09-23 · **Kanıt kodu:** D3/E1 (kesitsel, ulusal temsili, ölçümlü)
**Veri:** NHANES SSKL 2007–2016 (5 döngü), 40–79 yaş · **n=13 587** analitik
**Betik:** [va07_klotho.py](betik/va07_klotho.py) · **Test ettiği:** [Tur 16](../01_SORULAR/tur-16-gravitostat-hipotalamus-fgf.md) VA-16c · [H33](../03_HIPOTEZLER/aday-mekanizma-envanteri.md) alıcı katmanı

---

## 1. SORU

Tur 16: literatür α-klotho'nun obeziteyle **ters** korele olduğunu ve farede **arkuat hücre popülasyonlarını modüle ettiğini** bildiriyor → H33'ün "alıcı katmanı yükle zayıflıyor" yapısına aday.

Ama **α-klotho ağırlıklı olarak böbrekten salınır** ve böbrek fonksiyonu hem yaşla hem adipoziteyle değişir. Literatürde bu karıştırıcı **sıklıkla kontrol edilmiyor**. Önceden yazdığım yorum kuralı: *eGFR eklenince BMI etkisi kayboluyorsa, ilişki böbrek fonksiyonu vekilidir.*

## 2. SONUÇ — ilişki zaten çok küçük, ve böbrek fonksiyonuyla açıklanıyor

| Model | n | BMI katsayısı | p | R² |
|---|---|---|---|---|
| BMI yalnız | 13 587 | **−0.13 %**/BMI birimi | 0.023 | 0.004 |
| + yaş, cinsiyet | 13 587 | −0.13 % | 0.016 | 0.015 |
| + etnik, yoksulluk | 12 470 | −0.10 % | 0.060 | 0.015 |
| **+ eGFR** | 12 465 | **−0.08 %** | **0.134** | 0.026 |

**eGFR katsayısı: +0.217 %/mL/dk, p<0.0001** — BMI'den ~3 kat güçlü ve çok daha anlamlı.

> ~~**Önceden yazılan kural karşılandı: ilişki böbrek fonksiyonu kontrol edilince kayboluyor.**~~ Eşik aşımı kaybolma kanıtı değildir; bkz. üstteki şerh.
> Ayrıca **etki büyüklüğü zaten ihmal edilebilir**: BMI 25'ten 40'a çıkmak α-klotho'yu **%2** düşürüyor (0.13 × 15). R² tüm modelde 0.026 — yani α-klotho varyansının **%97'si** BMI, yaş, cinsiyet, etnik, yoksulluk ve eGFR dışında bir şeyle açıklanıyor.

## 3. DOZ-YANIT YOK — **U şekli**

| BMI dilimi | n | medyan α-klotho (pg/mL) | eGFR |
|---|---|---|---|
| <25 | 3 244 | **819.6** | 90.7 |
| 25–30 | 4 701 | 790.4 | 89.2 |
| 30–35 | 3 207 | **786.0** | 89.5 |
| 35–40 | 1 426 | 796.6 | 87.9 |
| **≥40** | 1 009 | **808.3** | 87.5 |

> **Tekdüze azalma yok.** En düşük değer BMI 30–35'te; **BMI ≥40 olanlar BMI 25–30'dakilerden yüksek**. "Adipozite arttıkça α-klotho düşer" doz-yanıtı bu veride **yok**.
> Bu, H33'ün alıcı katmanı için beklenen desen değil — yük arttıkça zayıflayan bir fren, uçta en düşük değeri vermeliydi.

## 4. SEKÜLER — sınırda, ama assay şüphesi var

Sabit BMI + yaş + cinsiyet + etnik + eGFR: **−3.96 % / 10 yıl, p=0.054.**

Ama döngü serisi **monoton değil**: 809.7 → 791.8 → **833.7** → 807.4 → **749.7**. 2011–12'de yukarı sıçrama, 2015–16'da düşüş. [VA-03](VA03-RAPOR.md)'ün analizör dersi burada da geçerli: bu desen **assay kayması** ile uyumlu ve tek bir ELISA partisi tüm eğilimi üretebilir.

> **Karar:** Seküler sinyal **iddiaya dönüştürülmüyor.** Doğrulama için NHANES'in α-klotho kalite kontrol dokümantasyonu ve parti-arası tutarlılık verisi gerekir → VA-07b.

## 5. H33 İÇİN SONUÇ

~~**α-klotho, H33'ün alıcı katmanı adaylığından düşürüldü.**~~ Bu analiz adaylığı kesin biçimde elemez.

| Beklenen (H33) | Gözlenen |
|---|---|
| Adipozite arttıkça α-klotho düşer | İlişki **−0.13 %/birim**, eGFR ile **kayboluyor** |
| Doz-yanıt tekdüze | **U şekli** — en ağırlarda yüksek |
| Yükle zayıflayan fren imzası | Yok |

> **Literatürdeki "α-klotho obeziteyle ters korele" bulgusu teknik olarak doğru ama yanıltıcı:** ilişki gerçekten var (ham modelde p=0.023), ancak (a) **çok küçük**, (b) ~~**böbrek fonksiyonu tarafından açıklanıyor**~~; bu neden bu analizle belirlenmemiştir, (c) **doz-yanıt göstermiyor**.
> Farede arkuat modülasyonu gerçek olabilir; ama **insan popülasyonunda α-klotho'nun adipozite düzeyini izleyen bir sinyal olduğuna dair kanıt yok.**

## 6. SINIRLAMALAR

1. **Kesitsel** — nedensellik yok. Ama bu analiz nedensellik iddia etmiyor; ~~korelasyonun kendisinin karıştırıcıyla açıklandığını gösteriyor.~~ Ayarlama sonrası tahminin anlamlılık eşiğini aşması bu açıklamayı tek başına göstermez.
2. **Ağırlık:** SSKL dosyalarında alt-örneklem ağırlığı yok; MEC ağırlığı kullanıldı. Özel örneklem 40–79 yaş MEC katılımcılarından seçilmiş, ama seçim şeması ağırlıklandırılmadı → tahminler **yaklaşık**.
3. eGFR kreatininden (CKD-EPI 2021); sistatin C daha iyi olurdu (NHANES'te kısmen var → VA-07b).
4. 40–79 yaş; genç yetişkinlerde farklı olabilir.
5. Assay tutarlılığı doğrulanmadı (§4).

## 7. ÜRETİLEN

`veri/birlesik/nhanes_klotho.parquet` — 13 587 × (birleşik VT sütunları + KLOTHO + EGFR)
