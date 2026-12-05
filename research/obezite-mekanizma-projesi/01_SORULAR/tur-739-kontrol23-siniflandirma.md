# T739 — Kontrol §6 23 bulgusu: sınıflandırma tamam; sahte düzeltme yapılmadı

#kontrol #VA #veri-boslugu

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 2959, 2960 (D9) | Kontrol §6 bulguları (23) | Sınıflandırma **tamam**; bulgu sayısı **23'te kaldı** (dürüst borç) | 0 |

## Bulguların kesin dökümü (kontrol.ps1 §6, vaSorun sayacı)
- **Çıktı yok (13):** VA06, VA06B, VA07, VA07B, VA27, VA28, VA29, VA34, VA35, VA35B, VA36, VA37, VA38 → cikti/VA*.csv yok.
- **Betik yok (4):** VA30, VA31, VA32, VA33 → RAPOR.md var, eşleşen .py yok.
- **Önceden-belirlenmiş birincil sonuç işareti yok (6):** VA36, VA37, VA38, VA41, VA42, VA43 betiklerinde BİRİNCİL SONLANIM/ÖNCEDEN BELİRLENMİŞ kaydı yok.
- **Sayaç dışı uyarılar:** STALE satırları Yaz ile basılır, Sorun değildir; 11/17/2026 18:45:41 damgaları git checkout artefaktıdır (VA17 serisi hariç: betik 12/01/2026 — onlar da uyarı).

## Neden düzeltme yapılmadı
1. Betikler veri/ham altındaki XPT dosyalarını okur (va06/va27 başlıklarında nh.HAM doğrulandı); repoda XPT **0** dosyadır → çıktılar bu oturumda yeniden üretilemez.
2. Geriye dönük BİRİNCİL SONLANIM işareti = sahte preregistrasyon (dürüstlük yasağı).
3. Rapor mtime'larına dokunmak = kapıyı kandırmak; STALE zaten sayaç dışıdır, dokunulmadı.
4. VA30-33 betikleri uydurulamaz; raporlar iz-kaydı olarak kalır.

## Kalan borç (sıralı)
| K1 | HAM (NHANES XPT) edinimi + 13 betiğin toplu yeniden-çalıştırılması → 13 CSV | 2959 |
| K2 | VA30-33 betiklerinin arşivde aranması; bulunamazsa raporlara betiksiz iz-kaydı şerhi | 2959 |
| K3 | VA36/37/38/41/42/43: işaret geriye dönük eklenemez; kayıt preregistrasyonsuz olarak kalır | 2960 |

## Kendi hatalarım
İlk bakışta 23 bulguyu zaman damgası sandım; sayaç mantığını okuyunca STALE'lerin uyarı, 23'ün artifakt boşluğu olduğu çıktı. Sayı aynı kalsa da borç artık item-item belgeli.
