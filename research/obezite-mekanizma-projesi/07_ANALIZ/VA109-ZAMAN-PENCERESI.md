# VA109 — Leptin sonucunu örnekleme penceresi belirliyor; matris v45

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; korelasyon = mekanizma kanıtı değil.

## 1. Yeni analiz: zaman penceresi

VA69–VA108 boyunca doğrulanan 8 çalışmanın plazma leptin örnekleme süresi ve sonucu tek bir tabloda toplandı:

| Süre | Çalışmalar | Leptin sonucu |
|---|---|---|
| **≤7 saat** (1h ×3, 7h ×1) | 25941364, 23280226, 28287413, 23746558 | **4/4 NULL** |
| **≥24 saat / kronik** (24h, 2 hafta, 8 hafta, 30 hafta-fare) | 15181085, 33352724, 23512943, 29507217 | **4/4 POZİTİF** |

İnsan alt kümesinde de aynı: 4/4 kısa-null, 3/3 uzun-pozitif (4. uzun çalışma fare).

## 2. Yorum

Bu, önceki turlarda dağınık olarak görülen "leptin null / leptin azaldı" çelişkisinin **nicel açıklaması**: sonuç, ölçüm penceresiyle birebir ayrışıyor. Çalışmaların kendi yazarları da bunu söylüyordu — 23280226 "leptin 4–6 saatte değişir", 23746558 "daha uzun izlemde ayrışma olabilirdi". VA109 bunu **8 kayıt üzerinden deterministik olarak saydı**.

⚠ **Dürüst kısıt:** bu bir **korelasyon**, nedensel kanıt değil. Çalışmalar aynı popülasyon, doz veya yöntemle yapılmadı; süre ile sonuç arasındaki ilişkiyi tek başına kanıtlamaz. Ancak boşluk kaydının "leptin ölçüldü mü?" sorusunun yetersizliğini bir kez daha gösteriyor: **ne zaman ölçüldü?** sorusu aynı derecede belirleyici.

## 3. Graf ve matris v45

`iddia:2263 → mek:leptin` `TEMPORAL_CONTEXT` kenarı eklendi (287 kenar/185 düğüm). Betweenness değişmedi (fruktoz 7621 > leptin 4581 > POMC-AgRP 4511 > hipotalamus 4249). Matris **v45** üçlü satırına zaman-penceresi kuralını yazdı.

## 4. Dürüst kısıt

- 8 kayıt, küçük örneklem; kategori eşikleri (≤7h / ≥24h) analitik seçim.
- Fare çalışması karma analizde; K12e aktarımı yok.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA109 zinciri

VA44–VA108 → **VA109: 8 leptin çalışmasının zaman penceresi sonuçu birebir ayırıyor — kısa 4/4 null, uzun 4/4 pozitif; 287 kenar/185 düğüm; matris v45**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va109_zaman_penceresi.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
