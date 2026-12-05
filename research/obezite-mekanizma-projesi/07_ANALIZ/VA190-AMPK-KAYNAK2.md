# VA190 — AMPK yeniden kaynakça çeşitlendi; matris v126

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; kronik aktivasyon, akut aktivasyonla aynı şey değil.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:AMPK` hâlâ 10 kaynaklı en düşük hedefti. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42988947** | **İnsan, PRKAG2 sendromu** | AMPK γ2 varyantlarında **kronik AMPK aktivasyonu** glikojen birikimi ve kardiyomiyopati yapıyor |
| **42810392** | Model organizma | Doğrudan AMPK aktivatörü **991**, maya/solucan/sinekte yaşam süresini uzatıyor |
| **42555357** | İnsan hücre | Metformin, barsak ve karaciğerde AMPK'yi **farklı konsantrasyonlarda** aktive ediyor |

Sonuç: farklı kaynak sayısı **10 → 13**; 4 kenar eklendi.

## 2. Karşı kanıt

42988947, "AMPK aktivasyonu her zaman iyidir" varsayımını doğrudan yanlışlıyor: PRKAG2 varyantlarında **kronik** aktivasyon patolojik glikojen birikimine yol açıyor. `REVIEW_LINK` ile birlikte `PARTIAL_MEASUREMENT` olarak kaydedildi.

Bu, AMPK düğümündeki iç gerilimi artırıyor: VA182'de 21 haftalık fruktoz modelinde p-AMPK **koruyucu** olarak artmıştı; burada kronik aktivasyon **zararlı**. Ayrım, aktivasyonun **süresi ve bağlamı**. Düğüm artık tek bir "AMPK iyi" anlatısına indirgenemez.

## 3. Dürüst kısıt

- 42810392 model organizma; memeli kanıtı yalnızca proteomik profil.
- 42555357 metformin mekanizması; §A.4 uyarınca tedavi önerisi değil.
- 42988947 kalp hastalığı; fruktoz/iştah iddiasına uzak.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v126

| Ölçü | VA189 | VA190 |
|---|---|---|
| Kenar | 1045 | **1049** (+4) |
| Düğüm | 549 | **552** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 72372.6 > iştah 32791.5 > hipotalamus 26866.0 > leptin 21672.6 > POMC-AgRP 15654.5 > inflamasyon 12310.7.

## 5. AIKit iç-işleyiş bulgusu

Bu tur, "zaman" boyutunun bir kez daha kritik olduğunu gösterdi: VA162–163'te `TEMPORAL_CONTEXT` kenarları eklemiştik; burada aynı molekülün **akut vs kronik** aktivasyonu zıt sonuç veriyor. Tip ve kaynak sayısı yeterli değil; bir kenarın **zaman niteliği** de iddianın anlamını belirliyor. Graf, bu karşıtlığı iki ayrı kenar tipi (`EVIDENCE_LINK` ve `PARTIAL_MEASUREMENT`) ile tutuyor.

## 6. VA44 → VA190 zinciri

VA44–VA189 → **VA190: AMPK 10→13 kaynağa çıkarıldı (insan PRKAG2'de kronik aktivasyon patolojik — karşı kanıt; doğrudan aktivatör 991); 1049 kenar/552 düğüm; matris v126**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va190_ampk_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
