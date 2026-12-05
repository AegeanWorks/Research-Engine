# K13 ön kayıt: VA34 yedi dönem uçtan uca kontrolü

Veriler indirilmeden önce: CDC 2005–2018 DEMO, BMX, BIOPRO ve DR1IFF dosyalarını geçici dizine indir; SHA-256 hesapla. DEMO ve BMX alanlarından `SEQN` ile bire bir eşleştirilmiş, VA34'ün gerektirdiği dar bir birleşik tablo oluştur. Gerçek VA34 beslenme ve biyokimya yükleyicilerini kullan ve güncel örneklem seçiminden geçir. Ham verileri saklama; dönemlik toplam ve pozitif vekil sayısı dışında kişi verisi kaydetme. Bu dar yeniden kurulum projenin tarihsel birleşik tablosu değildir; önceki katsayıların tekrarı veya tam anket tasarımına uygun varyans analizi sayılmaz.

Öngörüler: (1) Yedi dönemin her birinde seçilmiş yetişkin biyokimya örneklemi 1.000 kişiden fazladır (orta güven). (2) 2017–18 seçilmiş örneklemi önceki bağımsız denetimdeki 3.909 kişi ve 340 pozitif vekille aynıdır (orta güven; eşleşen koşullara bağlı). (3) Güncel VA34 betiğinin iki temel modeli dar tabloda hata vermeden çalışır (orta güven). En çok üçüncü öngörünün başarısız olmasını bekliyorum; birleştirilmiş tablo varsayımları eksik olabilir. eGFR bu dar tabloda oluşturulmayacak; eGFR modelinin doğrulandığı iddia edilmeyecek. Katsayı ve p-değerlerine ilişkin doğrulayıcı hipotez kurulmamış, nedensel yorum yapılmayacaktır.

## Sonuç — 2026-12-01

Üç öngörü de gözlendi. Aşağıdaki sayılar `DR1IFF` sınıflaması ve ağırlığı, tekil `BIOPRO` eşleşmesi ve güncel yaş, gebelik kodu, cinsiyet, tasarım, BMI ve biyokimya koşulları sonrasındaki ağırlıksız kişi sayılarıdır. Bilinmeyen gebelik durumu dışlanmadı. Toplam 29.055 kişi; iki temel WLS modeli çalıştı. 2017–18 sayısı önceki bağımsız denetimdeki 3.909 ve 340 ile eşleşti.

| Dönem | Seçilmiş kişi | Pozitif vekil |
|---|---:|---:|
| 2005–06 | 3.469 | 654 |
| 2007–08 | 4.400 | 744 |
| 2009–10 | 4.781 | 802 |
| 2011–12 | 3.970 | 523 |
| 2013–14 | 4.335 | 554 |
| 2015–16 | 4.191 | 428 |
| 2017–18 | 3.909 | 340 |

Keşif amaçlı katsayılar: ürik asit için −0,0773; log-GGT için −0,0554. Bunlar yeni vekil ve dar yeniden kurulumun sonuçlarıdır, tarihsel analizin yeniden üretildiğini göstermez. PSU-kümeli WLS tabakalı anket tasarımının tam varyans hesabı değildir; sonuçlardan neden, ürün etkisi veya doğrulanmış anlamlılık çıkarılamaz. eGFR modeli çalıştırılmadı.

Her dönem CDC `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yıl}/DataFiles/{ad}_{harf}.XPT` adreslerinden DEMO, BMX, BIOPRO, DR1IFF indirildi. BIOPRO ve DR1IFF özetleri önceki [biyokimya](k13-va34-biopro-d-j.md), [beslenme D–I](k13-va34-kayitlar-d-i.md) ve [J](k13-va34-kayitlar-j.md) kayıtlarındakilerle eşleşti. Yeni DEMO ve BMX SHA-256 değerleri:

| Dönem | DEMO SHA-256 | BMX SHA-256 |
|---|---|---|
| D | `bf9cc79cce501b2fbe5aa8d5b403b618548d02d4aefeb528335cdd9f4c40a3af` | `a52909be94cf825ba8a65477a9528603576fd5fbf3abadd72549a3f15c88566e` |
| E | `02b8e97703d04bc99769c751881bece51ac9ba68cf18a2992a45d3bdfb856147` | `b67b50dbd12c9510b49b6348b595b9fd073c422c0c6eac182f90ac57b491a97d` |
| F | `78c4d4a6e5eafa9da3bbb24a90d140fef5d8c0cda932a7ff8ee609288d4fae07` | `1fa42e07764037674c3f56e1e76f990e10c32245897597de3d731c57b91d869a` |
| G | `eaf0525d1952626885af3e935415a1f66ad62c18698080e7354789c125af252d` | `4814bfc3047ed400b9d43d285f8c3ea7c940ac6489404a9b699579715d158ec3` |
| H | `f8f0cbb3085a323d4cde22349b164878fea1e64dbc404e65b5815c7816b547d7` | `fd5e9fc6e6aab0a4aee6e699f51497bbc9b62101f7f43aee924c473e38fd9442` |
| I | `c9297c6c37ae8f78f29be9568fa2a03cf3b112616a39afee04030fc775a66a0d` | `d31da84e14212b4e58e8340598a5b8e2144fac83333563e966eb1b332e4141d6` |
| J | `c0b46e0345ea19404928656277c8b0d10b0cca348a9b2fe4fc3c67e8b7ee73ec` | `8d675e42d8826ac98714b2c3dd4c5138a5e353fb4424f7eff5e6db4a01ce838a` |

DEMO ve BMX soldan bire bir eşleştirilip alanlar `birlesik_vt_kur.py` eşlemesine göre yeniden adlandırıldı; yedi `DONGU` değeri eklendi ve geçici tablo `main()` için kullanıldı. Bu, yapım betiğinin başka kaynakları ve filtreleriyle aynı tabloyu üretmez. İlk indirme DNS hatasında kesildi; başarılı denemede 28 dosya yeniden indirildi, ham dosyalar tutulmadı.

## Tekrar üretim

CDC'den yukarıdaki 28 dosyayı indirip aynı dizinde `DEMO_D.xpt`, `BMX_D.xpt`, `BIOPRO_D.xpt`, `DR1IFF_D.xpt` biçiminde D–J için adlandırın. `python 07_ANALIZ/betik/va34_seven_cycle_audit.py <dosya-dizini>` toplu sayıları, keşif katsayılarını ve girdi SHA-256 özetlerini JSON olarak yazar; dosyaları indirmez veya kişi verisi yazmaz. Komut yedi dönemlik gerçek dosyalarla tekrar çalıştırıldığında yukarıdaki tüm dönem sayıları ve yuvarlanmış iki katsayı eşleşti. Daha sonra aynı örneklemli [eGFR duyarlılık analizi](k13-va34-egfr-yedi-donem.md) eklendi. Katsayılar için yalnız nokta tahmini hesaplanır; varyans ve güven aralığı sunulmaz.
