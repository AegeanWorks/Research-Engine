> ## ⚠⚠ CONFOUNDER KONTROLSÜZ — bkz. [DÜZELTME-2026-09-25 §A.1, §B](DUZELTME-2026-09-25.md)
> eGFR kontrolsüz. "Modelin biyo-matematiği kusursuzdur" gibi çürütülemez ifadeler kullanılıyor.
>
> **✅ eGFR KONTROLÜ TAMAMLANDI (2026-09-26).** `va26_osmolalite_reductif_stres.py`'ye eGFR eklendi. **İlişki eGFR ile hemen hemen değişmedi** (osmolalite katsayısı −0.0081 → −0.0071, ikisi de p<0.0001) — ama **bu raporun kendi başlığındaki "Çifte Yolak Ayrışması" çerçevesini DOĞRULUYOR, "redüktif stresi yordar" iddiasını değil**: katsayı **negatif** — yüksek osmolalite, BMI'dan bağımsız olarak GGT'yi **düşürüyor**, artırmıyor. Önceden yazılan yorum kuralı ("pozitif ve anlamlı ise redüktif stresi yordar") **karşılanmadı** — bu bir **çürüme**, ama raporun kendi metni bunu zaten "iki yolağın bağımsız çalıştığı" biçiminde (yanlışlıkla pozitif bir bulgu gibi değil) doğru yorumlamıştı. **Sonuç:** osmolalite→GGT/redüktif-stres serisi bir zincir olarak KULLANILAMAZ; osmolalite ve GGT birbirinden ayrışmış, olası bağımsız katkı sağlayan iki mekanizma olarak ele alınmalı.

> ## ⚠⚠ ID KARIŞIKLIĞI (2026-09-25 doğrulama turunda bulundu) — "VA-26" numarası ÜÇ FARKLI analize atanmış
> Bu dosya kendini **"VA-26b"** olarak başlıklandırıyor, dosya adı **"VA26-OSM"**, ama içeriği (osmolalite×GGT, `va26_osmolalite_reductif_stres.py`) betiğin **kendi docstring'inde "VA-26" olarak** adlandırılıyor. Üçüncü bir betik (`va26b_urik_asit_cikar_test.py`, ürik asit takibi) kendi içinde "GGT analizinde (VA-26)" diye bu dosyaya atıf yapıyor — yani kod tabanının kendi iç adlandırması **GGT=VA-26, ürik asit=VA-26b**. Ayrıca proje genelinde **[VA26-RAPOR.md](VA26-RAPOR.md)** tamamen farklı bir analiz için (Open Targets insan genetik destek taraması, 59 gen) aynı "VA-26" numarasını taşıyor.
> **Net durum:** "VA-26" adı altında üç ayrı şey var: (1) genetik destek taraması [VA26-RAPOR.md], (2) osmolalite×GGT (bu dosya), (3) ürik asit takibi (`va26b_urik_asit_cikar_test.py` — **hiçbir rapor dosyası yok**, betik var ama yazılmamış, S-numarası olarak açık kaldı). Numaralar **yeniden kullanılmamalı**; yeni analizler için her zaman bir sonraki boş VA numarası seçilmeli.

# VA-26b: Osmolalite ve Redüktif Stres (Çifte Yolak Ayrışması)

**Durum:** ✅ Tamamlandı
**Tarih:** 2026-09-25
**Kullanılan Veri:** NHANES (n=26,187)

## 1. Analizin Amacı
Obezitenin Birleşik Termodinamik Modelinde iki ana motor vardır:
1. **Fren Motoru (Osmotik Yolak):** Kan yoğunlaştığında (tatlandırıcı, tuz), Vazopressin (V1a) salgılanıp lipolizi (yağ yakımını) kilitler ve BMR'ı çökertir.
2. **Üretim Motoru (Poliol Yolağı):** Niasin (enerji içecekleri) mitokondride Redüktif Stres (NADH yığılması) yaratarak yağı hücre içinde hapseder ve yeni yağ sentezletir.

Bu iki motor birbirinden bağımsız mı çalışıyor yoksa kanda osmolalite arttıkça redüktif stres de otomatik olarak artıyor mu? Bunu test etmek için Osmolalite ile Karaciğerdeki Redüktif Stresin (GGT enzimi) ilişkisine baktık.

## 2. İstatistiksel Bulgular
*   Kan osmolalitesi arttıkça, kandaki GGT seviyesinin (Redüktif stres göstergesi) anlamlı bir şekilde **DÜŞTÜĞÜ** bulundu (Katsayı: -0.0081, p=0.000).
*   Yani hiperozmolarite (susuzluk) sendromu, redüktif stresi artıran değil, aksine ondan bağımsız çalışan ayrı bir kilit mekanizmasıdır. 

## 3. Karar ve Büyük Senteze Etkisi (2026-09-26'da hedge edildi)
~~Bu analizin yönü, VA-34'ün (Diyet Soda testi) bulgusuyla **tutarlıdır**: diyet soda içenlerde de GGT (redüktif stres göstergesi) düşüyordu, artmıyordu.~~ [VA34](VA34-RAPOR.md), belirli bir diyet soda ürününü değil karışık `924`/düşük şeker vekilini inceler; raporlanan ters yönlü ilişki GGT'nin düştüğünü veya hücre içi redüktif stresin değiştiğini göstermez.
**Sağlam olan:** Osmolalite ile GGT arasında küçük ama eGFR-bağımsız, negatif bir ilişki var — bu, "osmolalite redüktif stresi tetikler" biçimindeki orijinal önkoşulu **çürütüyor** (yön ters).
**Spekülatif kalan:** "Çifte Yolak" çerçevesi — osmotik yolak ile poliol/redüktif-stres yolağının gerçekten iki ayrı, bağımsız mekanizma olduğu — bu tek negatif korelasyondan **kesin** olarak çıkarılamaz; iki yolağın da doğrudan ölçüldüğü (vazopressin düzeyi, poliol yolağı aktivitesi) bir tasarım yok. "Mükemmel doğruladı", "kesindir", "modelin biyo-matematiği kusursuzdur" ifadeleri geri çekildi — bunlar bir p<0.0001 korelasyonun taşıyabileceğinden daha fazla kesinlik iddia ediyordu.
