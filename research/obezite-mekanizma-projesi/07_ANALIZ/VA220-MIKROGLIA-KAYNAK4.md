# VA220 — Mikroglia kaynakça çeşitlendi (4. tur); matris v156

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; son 15-kaynaklı düğüm de temizlendi.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:mikroglia` 15 kaynaklı **son** düğümdü. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42224300** | Fare | Uzun-zincir doymuş yağ asitleri mikroglial **NF-κB** iltihabını aktive; PCA ARC'de aktive mikroglia birikimini ve obeziteyi önlüyor |
| **42565656** | Fare | Anne HFD, yavrularda **retina** mikroglia/Müller glia disregülasyonu **cinsiyet ve östrus döngüsüne özgü** |
| **42457861** | Fare | **≥10 hafta** HFD, ω-6/ω-3 PUFA dengesizliği, prefrontal mikroglia aktivasyonu, depresif davranış |

Sonuç: farklı kaynak sayısı **15 → 18**; 4 kenar eklendi.

## 2. Yeni katmanlar

42565656, mikroglia düğümüne iki yeni boyut getiriyor: **cinsiyet** ve **östrus döngüsü**, üstelik retina gibi daha önce temsil edilmeyen bir dokuda. `PARTIAL_MEASUREMENT` olarak kaydedildi — etki sabit değil, döngüye bağlı.

42224300 ve 42457861 ise iki farklı diyet bileşenini (LCSFA ve PUFA dengesizliği) aynı hücre tipi üzerinden gösteriyor. İkisi de ilaç içeriyor; §A.4 uyarınca mekanizma kanıtı, tedavi önerisi değil.

## 3. Dürüst kısıt

- Üç kaynak da fare; bu turda insan mikroglia verisi yok.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v156

| Ölçü | VA219 | VA220 |
|---|---|---|
| Kenar | 1166 | **1170** (+4) |
| Düğüm | 639 | **642** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 96287.9 > iştah 42830.3 > hipotalamus 37029.6 > leptin 26601.4 > POMC-AgRP 18281.0 > inflamasyon 16014.3.

## 5. AIKit iç-işleyiş bulgusu

53 uygulamanın ardından tüm 15-kaynaklı düğümler temizlendi. Ama hiçbir "tükendi" ilanı yapılmıyor — VA181/VA185 dersiyle denetim her tur sıfırdan çalıştırılıyor. Rule 7'nin 53 uygulaması boyunca ürettiği bilgi istikrarlı: her tur iddianın bir boyutunu (zaman, doku, cinsiyet, ölçüm sınırı, karşı kanıt, yön belirsizliği, bağlam ayrışması) açığa çıkarıp tip etiketiyle saklıyor. Graf büyürken **basitleşmiyor, ayrışıyor**.

## 6. VA44 → VA220 zinciri

VA44–VA219 → **VA220: mikroglia 15→18 kaynağa çıkarıldı (LCSFA-NFκB, cinsiyet/östrus retinal glia, 10 hafta HFD PUFA; son 15-kaynaklı düğüm); 1170 kenar/642 düğüm; matris v156**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va220_mikroglia_kaynak4.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
