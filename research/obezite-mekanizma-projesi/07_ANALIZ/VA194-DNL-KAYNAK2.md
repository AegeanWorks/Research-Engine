# VA194 — DNL kaynakça çeşitlendi; matris v130

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; aynı ölçüm gece gündüz farklı sonuç veriyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:DNL` 11 kaynaklı en düşük gruptaydı. EPMC HTTPS GET ile core abstract doğrulaması, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **41529695** | **İnsan, MASLD** | Stabil izotop ile **gündüz/gece** metabolik fenotipleme; gece DNL ve insülin direnci yükseliyor |
| **42012683** | **İnsan, erken MASLD** | 75 g OGTT stabil izotop; oral glukoz görünümü 1. saatte **%34**, toplam emilim **%52** yüksek |
| **42875375** | Derleme | ATP-sitrat liyaz (ACLY), DNL ve histon asetilasyonunda ortak asetil-CoA kaynağı |

Sonuç: farklı kaynak sayısı **11 → 14**; 4 kenar eklendi.

## 2. Zaman boyutu geri döndü

41529695, DNL'in insanlarda **gece** daha yüksek olduğunu gösteriyor ve bunu stabilize izotop yöntemiyle ölçüyor. Bu, VA162–163'te kurulan `TEMPORAL_CONTEXT` geleneğinin doğrudan bir devamı: aynı değişken (DNL) farklı zamanlarda farklı değer alıyor. VA190'da AMPK akut/kronik, burada DNL gündüz/gece ayrışıyor.

Yani kaynak eklemek yalnızca "daha fazla kanıt" değil, **ölçümün zaman boyutunu** da getirdi. Kenar hem `EVIDENCE_LINK` hem `TEMPORAL_CONTEXT` olarak eklendi.

## 3. Dürüst kısıt

- 41529695 ve 42012683 fruktoz yüklemesi içermiyor; glukoz/DNL ölçümü.
- 42875375 derleme ve ilaç odaklı; §A.4 uyarınca mekanizma kanıtı.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v130

| Ölçü | VA193 | VA194 |
|---|---|---|
| Kenar | 1060 | **1064** (+4) |
| Düğüm | 561 | **564** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 75020.5 > iştah 34988.8 > hipotalamus 28179.5 > leptin 22412.1 > POMC-AgRP 15988.0 > inflamasyon 12838.3.

## 5. AIKit iç-işleyiş bulgusu

27 uygulamanın ardından rule 7 hâlâ yeni bilgi üretiyor — ama ürettiği bilginin türü değişti. Başlangıçta "bu iddia kaç kaynağa dayanıyor?" sorusunu soran kural, artık **"bu ölçüm hangi koşullarda geçerli?"** sorusunu da cevaplıyor. Kaynak sayısı aynı metrik olmaya devam ederken, eklenen kenarların tipi (zaman, olumsuz sonuç, yöntem) iddianın kapsamını sürekli yeniden tanımlıyor. Bu yüzden tek sayı hiçbir zaman yeterli özet değil.

## 6. VA44 → VA194 zinciri

VA44–VA193 → **VA194: DNL 11→14 kaynağa çıkarıldı (insan izotop DNL gece/gündüz, glukoz emilim kinetiği, ACLY); 1064 kenar/564 düğüm; matris v130**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va194_dnl_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
