# K13 ön kayıt: VA34 BIOPRO dosyalarının şema denetimi

İndirme öncesi plan: CDC 2005–2018 dönemlerine ait BIOPRO_D–J XPT dosyalarını geçici dizine indir, SHA-256 hesapla, `SEQN`, `LBXSUA`, `LBXSGTSI` veya önceki betikte desteklenen `LBXSGT` alanlarını ve kişi kimliklerinin eksiksiz/tekil oluşunu denetle. Sonra güncel `biyokimya_yukle()` işlevini aynı yedi dosyada çalıştır. Satır sayıları yalnız dosya bütünlüğü bağlamında verilir; bunlar VA34 örneklemi, nüfus prevalansı veya analiz sonucunun doğrulaması değildir.

Öngörüler: (1) Yedi dosyada ürik asit ve en az bir GGT alanı vardır (orta güven). (2) Dosya içinde ve dönemler arasında tüm `SEQN` değerleri tekildir ve eksik değildir (orta güven). (3) Yeni yükleyici bu yedi resmi dosyayı başarıyla yükler (orta güven). En çok yanılmasını beklediğim öngörü üçüncüsüdür; eski dönemlerde alan adı farklı olabilir. J dosyası daha önce kullanıldığı için J hakkında bağımsız keşif iddiası yoktur.

## Sonuç — 2026-12-01

Ö1 ve Ö2 gözlendi: tüm dosyalarda `SEQN`, `LBXSUA`, `LBXSGTSI` vardı; eksik veya yinelenen kimlik ve dönemler arası kimlik örtüşmesi bulunmadı. Ö3 ilk sürüm için **yanlış çıktı**: BIOPRO_E etiketindeki UTF-8 dışı bayt okuma hatası verdi. Bu bulgudan sonra yalnız `UnicodeDecodeError` durumunda Latin-1 ile yeniden okuma eklendi. Düzeltilmiş yükleyici aynı SHA-256 değerleriyle doğrulanan yedi dosyayı 47.939 tekil satır olarak okudu. Düzeltme sonrası başarı önceden doğrulanmış öngörü değildir.

| Dönem | Satır | SHA-256 |
|---|---:|---|
| D, 2005–06 | 6.980 | `6de916025812b78db1b81e62f77d94d83ed8b046d9d5c8a9d584f7caec120310` |
| E, 2007–08 | 6.917 | `6c2cec1e790c09e0319bf5a576a2ab64861d4270679c8113663f83a6b7087ced` |
| F, 2009–10 | 7.369 | `d138350f6a9318bb6a411b67f511e8eded677baa6ca8f4cad70dd86a0f0f428a` |
| G, 2011–12 | 6.549 | `8c3a0b1bea79ff79c5600ad6a76c4206a7d689479f94ae81da6360058eda5d05` |
| H, 2013–14 | 6.979 | `b114fde7fc46933e6b4e3f620b8e7b61ea5b46f82121c0dc05a7b8c1fbdd0548` |
| I, 2015–16 | 6.744 | `1c6dd63f97db81f50891a0327c2b0f90d889c991518fea5ac2113cbf8e1a94ac` |
| J, 2017–18 | 6.401 | `5bcd5722c1892883b96a9d7fed0befadabacae313f800fadc0133cd5dd00c4c6` |

Kaynak URL şablonu: `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{başlangıç yılı}/DataFiles/BIOPRO_{dönem}.XPT`. Ham dosyalar tutulmadı. Okunabilirlik, yöntem veya ölçümlerin dönemler arasında karşılaştırılabilirliğini ve VA34 katsayılarını doğrulamaz.
