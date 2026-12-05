# VA149 — Leptin çelişkisi: kaynak düzeyinde yanlış pozitif; matris v85

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; absans kenarları korundu, yorum düzeltildi.

## 1. Denetim

`mek:leptin` (4 pozitif + 3 absans/hata tipi, toplam 16 kenar) hedeflendi:

- **11 `MEASUREMENT_ABSENT`**: her biri farklı bir fruktoz/beyin kaydından; o kayıt leptin ölçmemiş.
- **5 `REGISTERED_NO_RESULTS`**: NCT kayıtları — yayın yeri artefaktı (VA145).
- **Karşı kanıt zaten grafikte**: PMID **25941364** ve **23280226**, insan fruktoz protokollerinde leptini *ölçtüler* (kısa pencerede null olsa da).

Dolayısıyla düğüm düzeyindeki "leptin ölçülmedi" bayrağı **yanlış pozitif**; 16 kenarın tamamı **korundu**. Yine ayrım kaynak kaydında: "bu kayıt ölçmedi" ≠ "düğüm hiç ölçülmedi".

## 2. Yeni arama

`fructose + leptin` aynı insan protokolünde arandı; **yeni bir protokol bulunamadı**. Bu, deficitin literatürde yokluğu değil, mevcut protokollerin çoğunda leptin kolunun bulunmaması ve uzun örnekleme penceresinin nadir olmasıyla ilgili (VA109/VA110).

Dört kayıt doğrulandı; üçü bağlandı:

| PMID | Bulgular |
|---|---|
| **40381807** | Aspartam + iştah hormonları sistematik derleme/meta-analiz (tam metin kontrolü zaman aşımı → **leptin'e özgü içerik doğrulanmadı**) |
| 42356152 | Sentetik tatlandırıcılar: metabolik, bağırsak mikrobiyotası, nörolojik/davranışsal etkiler |
| 42514335 | Obezite yönetiminde bitkisel bileşikler, iştah/enerji alımı |
| 42819189 | Ekstrüzyon çikolata crossover — glukoz/insulin/trigliserit; eşleşen düğüm yok, bağlanmadı |

## 3. Graf ve matris v85

| Ölçü | VA148 | VA149 |
|---|---|---|
| Kenar | 798 | **801** (+3) |
| Düğüm | 404 | **407** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 37328.2 > **iştah 16142.6** > leptin 15761.3 > hipotalamus 15658.5 > POMC-AgRP 11128.2 > iddia2263 7003.4. İştah, leptini 381 puan geçti — dokuzuncu merkezîlik tersinmesi.

## 4. Dürüst kısıt

- 40381807 tam metni 60 saniyede yüklenemedi; leptin içeriği **doğrulanmadı**, bu yüzden yalnızca iştah düğümüne bağlandı.
- Yeni fruktoz+leptin protokolü bulunamaması, erişim sınırı ya da gerçek eksiklik olabilir; ayrım yapılamadı.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Altıncı çelişki denetimi de yanlış pozitif çıktı. Örüntü netleşiyor: grafikte bir düğüme bağlı absans kenarlarının çoğu **kaynağa özgü**; düğüm düzeyinde "yokluk" iddiası, kaynak listesinin tamamını yanlış okumaktan doğuyor. Gap-record'un "ölçüldü mü?" sorusu, hangi kaydın ölçtüğünü de sorması gerekiyor.

## 6. VA44 → VA149 zinciri

VA44–VA148 → **VA149: leptin absans bayrağı kaynak düzeyinde yanlış pozitif olarak doğrulandı, 16 kenar korundu; 801 kenar/407 düğüm; matris v85**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va149_leptin_celiski.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
