# VA132 — İnsan hipotalamik kanıtları; gliosis düğümü; matris v68

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; insan gözlemsel kanıtı nedensellik değil.

## 1. İki boş insan yolu

`human NG2-glia + leptin resistance` tamamen boş döndü; `human tanycyte + fructose challenge` yalnızca kongre özetleri verdi. Yani VA131'de kurulan **NG2-glia/leptin** ve **tanycit/fruktoz** mekanizmalarının doğrudan insan karşılığı hâlâ yok. Bu, bu turun negatif bulgusu; `VA132-bos-sorgular.csv` içinde kaydedildi.

## 2. Beş insan kaydı

Buna karşılık hipotalamik gliosis araması güçlü insan kanıtı verdi:

| PMID | Tür | Bulgular |
|---|---|---|
| **40240914** | İNSAN, N=**867** (Framingham) | MBH T2-sinyali ile ölçülen radyolojik **hipotalamik gliosis**, BMI/lipid/KVD risk faktörleriyle ilişkili |
| **42258747** | İNSAN, 21 T2D + 20 kontrol | İntranasal insulin fMRI: kontrollerde arka hipotalamus sinyali 5 dk içinde baskılanıyor, T2D'de **baskılanmıyor** |
| **42626467** | İNSAN | Kraniyofaringioma sonrası hipotalamik T2 sinyali artışı (iltihap/ödem) BMI değişimiyle ilişkili |
| 42723978 | Derleme, 41 MRI çalışması | Çocuk/ergen obezitede "reward-control" dengesizliği |
| 41596611 | Derleme | Obezitede nöroinflamasyon, insulin sinyali bozulması, **BBB bozulması** |

Yeni düğüm `mek:hipotalamik_gliosis` kuruldu; `mek:inflamasyon` ve `mek:hipotalamus`'a bağlandı. Böylece VA128–VA131'de kemirgenlerde kurulan "bariyer → glia → hipotalamus → iştah" zincirinin **insan gözlemsel karşılığı** grafiğe girdi.

⚠ Framingham ve T2D çalışmaları kesitsel/gözlemsel; "gliosis obesitye yol açar" demiyor, ilişki gösteriyor. Nedensellik iddiası yok.

## 3. Graf ve matris v68

| Ölçü | VA131 | VA132 |
|---|---|---|
| Kenar | 615 | **625** (+10) |
| Düğüm | 331 | **337** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 29414.5 > hipotalamus 12188.2 > leptin 10998.1 > POMC-AgRP 8825.7 > iştah 6666.2 > iddia2263 5976.7. Hipotalamus ile leptin farkı 1190 puata çıktı.

## 4. Dürüst kısıt

- İki insan yolu boş; bu, mekanizmanın insanlarda yokluğu değil **kanıt erişiminin sınırı**.
- Derleme kaynaklar birincil deney değil.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

VA131'de "fruktoz→tanycit" köprüsünü kapattık ve insan tanycit kanıtı için iPSC/postmortem'a dayandık. VA132'de aynı devrenin insan karşılığını **farklı bir ölçüm modalityesiyle** (MRI T2 sinyali, gliosis) bulduk. Yani insan kanıtı vardı ama **başka bir yöntemle ve başka bir terimle** aranması gerekiyordu. Bu, yedi turdur tekrar eden "sorgu sözlüğü = kapsam" kuralının bir örneği daha.

## 6. VA44 → VA132 zinciri

VA44–VA131 → **VA132: insan hipotalamik gliosis ve insulin direnci kanıtları eklendi; NG2/fruktoz-insan yolları boş kaydedildi; 625 kenar/337 düğüm; matris v68**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va132_insan_hipotalamus.py
```

Ledger'a yazmaz; 5 çıktıyı deterministik olarak yeniden üretir.
