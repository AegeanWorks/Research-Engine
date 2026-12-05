# T816 - Kontrol §6: 7 print-only VA betiğine izlenen CSV dışa aktarımı; kontrol 18→11

#kontrol #cikti #hijyen #VA27 #VA38

| Yeni iddia | Şerh düşülen | Kapanan borç | Öz-düzeltme |
|---|---|---|---|
| 3039 (D9) | Kontrol §6 kalan-18 kalemi (T767, iddia 2990) | 7 çıktı-beklentisi kapatıldı (VA27/28/29/35/35B/37/38); kontrol 18→11 | 0 |

## Ne yapıldı
- Yöntem T766 (va06/va07) kalıbının aynısı: betiklerin HESABI değişmedi; birincil modelin basılı tablosu (term/estimate/se/t/p/n) cikti/ altına CSV olarak da yazılır oldu (2 satır dışa aktarım/betik).
- Her betik eklemeden önce ve sonra koşuldu: rc=0; basılı sayılar birebir aynı (örn. va27 KADIN -0,0637/t=-22,831; va38 KADIN 553,8981); git status'te amaç dışı izlenen çıktı değişikliği yok (indirme-kaydi.csv ilk turda dokunulup geri alındı).
- Eklenen CSV'ler: VA27-osmolalite-model1.csv, VA28-diyet-soda-model.csv, VA29-swell1-model1.csv, VA35-osmolalite-t3.csv, VA35B-nabiz-model1.csv, VA37-pharma-test1.csv, VA38-tiroid-test1.csv.

## Kalan 11 (açık kayıt)
1. VA30-VA33 betiksiz iz-only raporlar (4) - betik icat edilmedi.
2. VA34 çıktı-yok (1): va34_diet_soda_reductive_stress.py DR1IFF yer-tutucu dosyalarını okur (T815 erişilemedi); gerçek DR1IFF edinilmeden çıktı üretilemez.
3. Ön-kayıt işaretleri (6): geriye dönük uydurulamaz, dokunulmadı.
VA37/38'deki 'önceden belirlenmiş birincil sonuç yok' satırları sayılmayan uyarıdır (18'de de öyleydi); denetçi gevşetilmedi.

## Doğrulama
- kontrol.ps1: 18 SORUN VAR → 11 SORUN VAR (bu turda iki kez koşuldu).
- Tam test takımı + kapılar bu turun kapanışında koşulur (bak. commit gövdesi).

## Kendi hatalarım
Yok - VA34'ü zorlayıp sahte çıktı üretmek yerine DR1IFF engelini açıkça kalan kalem olarak bıraktım.
