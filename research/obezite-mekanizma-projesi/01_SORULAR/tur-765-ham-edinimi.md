# T765 — HAM edinimi: 116 XPT indirildi, birlesik+genis kuruldu, zincir koşuldu

#HAM #NHANES #veri

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2988 (D9) | Kontrol K1 (HAM edinimi) | HAM **edinildi**; §6 sayısı 23'te kaldı (uyumsuzluk belgeli) | 0 |

## Yapılanlar
- CDC'den 116 XPT indirildi (veri/ham/, gitignore — kamu verisi politikası). WHQ_I/J ile başlayan tek-dosya testi, sonra birlesik_vt_kur (116 dosya, 12 döngü) ve genis_vt_kur + genis_vt_kur2 koşuldu.
- Birlesik veri: nhanes_birlesik.parquet (7,9 MB) + csv (30,9 MB); genis: 6 parquet + ilac_kalem.parquet.
- Koşumlar (PYTHONIOENCODING=utf-8): va06, va06b, va07, va27, va28, va29, va35, va35b, va36, va38 rc=0; va37 ilac_kalem sonrası rc=0; va03e zinciri rc=0.
- va03e_ilac_kontrolu.csv yeniden koşumda değişti (kur2 kapsama farkı: n 41395→27139, pencereler özdeşleşti) → commit'li sürüm korundu, yeni sayılar benimsenmedi (sessiz değişim yok).

## Neden kontrol hâlâ 23
- va06/va07 çıktıları cikti/VA*.csv değil veri/birlesik/*.parquet üretiyor — checker beklentisi betik tasarımıyla uyumsuz (ayrı görev: checker ya da betik çıktısı uzlaştırılacak).
- VA30-33: betik yok (raporlar iz-kaydı olarak kalacak ya da betikler arşivden bulunacak).
- 6 preregistrasyon işareti: geriye dönük yazılamaz (dürüstlük kuralı).

## Kendi hatalarım
va03e çıktısını ilk koşuda fark etmeden bırakacaktım; diff'i inceleyip commit'li sürümü korudum.
