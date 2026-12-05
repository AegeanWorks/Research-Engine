# T767 — Kontrol §6 kalan 19: item-item döküm (uydurma yok, checker gevşetilmedi)

#kontrol #VA

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2990 (D9) | Kontrol §6 kalan 19 bulgu | Döküm **tamam** (sayı 19'da kalır, dürüst borç) | 0 |

## Kalan 19'un kesin dökümü
- **Print-only çıktı beklentisi (9):** VA27, VA28, VA29, VA34, VA35, VA35B, VA36, VA37, VA38. Betiklerde to_csv/to_parquet/CIKTI yok (va27 doğrulandı: 13 print, 0 open/write). Çıktı kanıtı RAPOR.md metnidir. Bu betiklere CSV uydurmak = analiz çıktısı icat etmek olurdu; yapılmadı.
- **Betiksiz raporlar (4):** VA30, VA31, VA32, VA33 — RAPOR.md var, betik yok. Trace-only kayıt olarak işaretlendi (bu kayıt); betikler uydurulamaz.
- **Preregistrasyon işareti yok (6):** VA36, VA37, VA38, VA41, VA42, VA43 betiklerinde BİRİNCİL SONLANIM kaydı yok. Geriye dönük işaret = sahte preregistrasyon; eklenemez.

## Neden checker değiştirilmedi
§6'nın çıktı beklentisi (cikti/VA*.csv) bu betiklerin tasarımıyla (print-only) uyumsuz. İstisna eklemek checker'ı gevşetir ve ayrı, gerekçeli bir görevdir (print-only sınıfı + RAPOR kanıtı koşulu). Bu turda yapılmadı; sayaç 19'da kaldı ve her kalem yukarıda sınıflandırıldı.

## Kendi hatalarım
Yok — va06/va07'deki gibi CSV ihracı eklemek burada uygulanamazdi çünkü tek dataframe çıktısı yok (çoklu model tablosu print ediliyor); uydurma yapı kurmak yerine dökümü yazdım.
