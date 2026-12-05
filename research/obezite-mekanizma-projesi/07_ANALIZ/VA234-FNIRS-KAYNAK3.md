# VA234 — fNIRS kaynakça çeşitlendi (3. tur); matris v170

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; son 17-kaynaklı düğüm de temizlendi.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:fNIRS` kalan **son 17-kaynaklı düğüm** idi. EPMC tek kayıt HTTPS GET (timeout sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **36995567** | İnsan N=32 | Obezite ± bing yeme; **yemek görüntülerine "direnme"** sırasında fNIRS PFC aktivitesi |
| **34215149** | İnsan BED | Yemek go/no-go görevi, CBT öncesi/sonrası ve **3 ay** sonra ölçüm |
| **37512521** | Derleme | fNIRS diyabet/obezite; **karşılıklı sonuçlar** — bazıları güçlü, bazıları zayıf hemodinamik yanıt bildiriyor |

Sonuç: farklı kaynak sayısı **17 → 20**; 6 kenar eklendi.

## 2. İnsan kanıtı ve köprü

36995567, obeziteli yetişkinlerde yemek uyarıcılarına karşı **reappraisal** (olumsuz sonuçları düşünerek direnme) sırasında PFC aktivitesini ölçüyor. Bu, ölçüm yöntemi düğümünden **istah_davranis** düğümüne köprü yazdı — fNIRS sadece "beyin görüntüsü" değil, yemek inhibisyonunun doğrudan ölçüsü.

34215149 ise aynı ölçümü **zaman içinde** (tedavi öncesi, sonrası, 3 ay) tekrarlıyor → `TEMPORAL_CONTEXT`.

## 3. Karşılıklı sonuç

37512521, literatürde fNIRS'in diyabet ve obezitede **tutarlı olmayan** sonuçlar verdiğini bildiriyor: bazı çalışmalar daha güçlü, bazıları daha zayıf hemodinamik yanıt. `PARTIAL_MEASUREMENT` + `REVIEW_LINK` olarak kaydedildi — "fNIRS şunu gösteriyor" cümlesi tek başına güvenilmez.

## 4. Dürüst kısıt

- 36995567 ve 34215149 insan; 37512521 derleme. Bu turda hayvan verisi yok.
- fNIRS **kortikal** aktivite ölçer; hipotalamus gibi derin yapıları doğrudan görmez — kapsam notu.
- §A.4 korundu; ledger'a yazılmadı.

## 5. Graf ve matris v170

| Ölçü | VA233 | VA234 |
|---|---|---|
| Kenar | 1235 | **1241** (+6) |
| Düğüm | 681 | **684** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 107381.9 > iştah 49660.2 > hipotalamus 40256.8 > leptin 29702.3 > POMC-AgRP 19507.8 > inflamasyon 17341.9.

## 6. AIKit iç-işleyiş bulgusu

68 uygulamanın ardından tüm 17-kaynaklı düğümler temizlendi — ama yine **"tükendi" ilanı yok**; VA181/VA185 dersiyle denetim her tur sıfırdan çalıştırılıyor. fNIRS turu, ölçüm yöntemi düğümlerinin de iddia taşıdığını gösterdi: aynı yöntem hem yemek inhibisyonunu ölçüyor hem de kendi literatüründe ihtilaf barındırıyor. Graf ikisini ayrı tip etiketleriyle tutuyor.

## 7. VA44 → VA234 zinciri

VA44–VA233 → **VA234: fNIRS 17→20 kaynağa çıkarıldı (insan yemek-reappraisal köprüsü, 3 aylık takip, ihtilaflı literatür derlemesi); 1241 kenar/684 düğüm; matris v170**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va234_fnirs_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
