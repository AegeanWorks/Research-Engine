# VA165 — Ürik asit düğümü çeşitlendi; matris v101

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; dinamik ölçüm, tek zaman noktasından farklıdır.

## 1. Hedef

Altıncı kural ikinci kez uygulandı: `mek:ürik_asit` (13 kenar, **3 tip**: `EVIDENCE_LINK`, `PREPRINT_MECHANISM`, `REVIEW_LINK`). İki kayıt EPMC core abstract ile doğrulandı, **4 kenar** eklendi:

| PMID | Tür | Bulgular |
|---|---|---|
| **42339352** | **İnsan, n=4.164** | Hastaneye giriş ve taburculuk öncesi serum ürik asit **trajektorileri**, tek zaman noktası ölçümünden daha güçlü sonuç ilişkisi |
| **41038159** | Fare/sıçan | Mühendislik probiyotik, serum UA'ya göre **dinamik** ürat oksidaz regülasyonu |

Sonuç: düğümün kenar tipi sayısı **3 → 5** (`TEMPORAL_CONTEXT` ve `ANIMAL_MECHANISM` eklendi); kuralın bayrağı temizlendi.

## 2. Anlamı

VA154'te ürik asit düğümü 7 klinik çalışma meta-analizi ve üç insan kohortuyla desteklenmişti — ama hepsi **tek zaman noktası** ölçümleriydi. 42339352, aynı hastanın iki farklı zaman noktasının tek ölçümden daha bilgi taşıdığını gösteriyor. Bu, serinin başından beri tekrar eden "ölçüm ne zaman yapıldı?" sorusunun **ürik asit kolundaki** karşılığı.

Ayrıca 41038159, ürik asidin statik bir risk belirteci değil **dinamik olarak regüle edilen bir homeostatik değişken** olduğunu gösteriyor — mekanizma düğümüne hayvan tarafından yeni bir bakış açısı.

## 3. Graf ve matris v101

| Ölçü | VA164 | VA165 |
|---|---|---|
| Kenar | 908 | **912** (+4) |
| Düğüm | 452 | **454** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 47992.0 > iştah 24099.3 > hipotalamus 18691.1 > leptin 17331.4 > POMC-AgRP 12793.5 > inflamasyon 9477.9.

## 4. Dürüst kısıt

- 42339352 HFpEF hastaları; fruktoz maruziyeti veya diyet müdahalesi içermiyor — yalnızca ölçüm yöntemi için kullanıldı.
- 41038159 probiyotik terapötik çalışması; fruktoz kaynaklı hiperurisemi modeli değil.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Altıncı kuralın ikinci uygulaması da çalıştı: "çok kenar, az tip" tespiti, doğru yeni kayıtlarla kırıldı. Ancak burada da bir sınır beliriyor: tip çeşitliliğini artırmak için eklenen kayıtlar, düğümün **merkezî iddiasını** desteklemeyebilir (42339352 fruktoz ölçmüyor). Yani tip çeşitliliği, tıpkı derece gibi, **kanıtın konusunu** değil **kanıtın şeklini** ölçüyor. Yorum dikkat gerektiriyor.

## 6. VA44 → VA165 zinciri

VA44–VA164 → **VA165: ürik asit düğümü 3→5 kenar tipine çıkarıldı, insan trajektori + hayvan homeostazı eklendi; 912 kenar/454 düğüm; matris v101**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va165_urik_cesitlilik.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
