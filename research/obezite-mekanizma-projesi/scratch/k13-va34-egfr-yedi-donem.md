# K13 ön kayıt: VA34 yedi dönemli eGFR duyarlılığı

Yeni veri okunmadan önce: [önceki yedi dönemli dar yeniden kurulumdaki](k13-va34-yedi-donem-uc-uca.md) 28 CDC dosyasını kullan. BIOPRO'dan serum kreatinin `LBXSCR` değerini tekil `SEQN` ile ekle; sonlu ve pozitif olmayan veya eksik kreatinini eGFR alt örnekleminden çıkar. Mevcut VA34'ün 2021 CKD-EPI formülüyle eGFR hesapla. Aynı alt örneklemde, eGFR'siz ve eGFR'li BMI/yaş/cinsiyet ayarlı iki ürik asit ve log-GGT nokta tahminini karşılaştır; alt örneklem toplamını ve dönemlik sayılarını raporla.

Ö1: Önceki 29.055 kişiden en az %90'ında kullanılabilir kreatinin bulunacak (orta güven). Ö2: Aynı alt örneklemde eGFR ayarı ürik asit vekil katsayısının mutlak büyüklüğünü azaltacak (düşük güven). Ö3: Aynı alt örneklemde GGT vekil katsayısının mutlak değişimi 0,02'den küçük olacak (düşük güven). En olası hata Ö2: eski VA34 raporunda aksi yön bildirilmiş, ancak bu veri ve sınıflama farklıdır. Değişimin eGFR etkisi olduğu, nedensellik, istatistiksel anlamlılık veya tam anket varyansı iddia edilmeyecek; farklı eksiklik biçimleri ve kalıntı karıştırma mümkündür.

## Sonuç — 2026-12-01

Ö1 tuttu: 29.055 kişiden **29.054**'ü (%99,997) sonlu pozitif kreatinin koşulunu geçti; yalnız 2007–08 döneminden bir kişi dışlandı. Ö2 **yanlış çıktı**: aynı 29.054 kişide ürik asit için vekil katsayısı eGFR olmadan −0,07718, eGFR ile −0,08950 idi; mutlak büyüklük azalmadı. Ö3 tuttu: log-GGT katsayısı aynı kişilerde −0,05538'den −0,05444'e değişti; mutlak fark yaklaşık 0,00095 idi.

Bu karşılaştırma örneklem değişimini sabit tutar; eGFR eklenmesinin nedenini, nedensel mekanizmayı veya diğer karıştırıcıların yokluğunu göstermez. Standart hata ve p-değeri hesaplanmadı. Tek günlük `924`/düşük şeker vekili ürün etiketi değildir; dar yeniden kurulum tarihsel dosyayla aynı kabul edilmez.

Tekrar üretim için [28 dosyalı komut](k13-va34-yedi-donem-uc-uca.md) `egfr_counts` ve `egfr_same_sample_coefficients` alanlarını da verir; SHA-256 özetleri girdilerin önceki kayıtlarla karşılaştırılmasını sağlar. Ham dosyalar saklanmadı.
