# VA155 — PET merkezi: fruktoz serebral glukozu düşürüyor; matris v91

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; PET sinyali sistemik değişkene bağlı.

## 1. Hedef

Zayıf-merkez kuralı beşinci kez uygulandı: `mek:PET_beyin_metabolizma` (derece 8, sıfır `FULLTEXT_VERIFIED`). Dört kayıt doğrulandı; üçü bağlandı (7 kenar).

| PMID | Tür | Bulgular |
|---|---|---|
| **42123692** | Fare | %15 fruktoz 8 hafta → **serebral glukoz kullanımında azalma**, Aβ42 artışı, bilişsel bozulma |
| **42951206** | Fare | PET ile intragastrik besin yanıtı; düzenli egzersiz bağırsak–beyin ve tokluk kontrolünü güçlendiriyor |
| **43041367** | Derleme | FDG-PET sinyali sistemik glukoz/insulin, tracer kinetiği ve modellemeye bağımlı |
| 42369351 | İnsan derlemesi | PCOS nörogörüntüleme — karşılık düğüm yok, bağlanmadı |

## 2. Yeni geçerlilik koşulu

43041367, FDG-PET'in "beyin metabolizmasını doğrudan ölçtüğü" varsayımını zayıflatıyor: sinyal **sistemik glukoz ve insulin düzeylerine**, tracer kinetiğine ve doku özgü modele bağlı. Yani VA126'daki döteryum MRS uyarısıyla aynı sınıf bir sorun — görüntüleme sinyali, ölçülmek istenen sürecin kendisi değil, bir karışım. Bu, serinin **sekizinci gizli geçerlilik koşulu**.

## 3. Graf ve matris v91

| Ölçü | VA154 | VA155 |
|---|---|---|
| Kenar | 837 | **844** (+7) |
| Düğüm | 428 | **431** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 42383.3 > iştah 18830.5 > hipotalamus 16871.9 > leptin 16848.1 > POMC-AgRP 11791.2 > iddia2263 7472.8.

## 4. Dürüst kısıt

- İki birincil çalışma fare; insan PET kanıtı bu turda eklenmedi.
- 42123692'de fruktoz dozu %15 içme suyu; insan diyet dozlarıyla karşılaştırılamaz.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Zayıf-merkez kuralı beş turdur aynı sonucu üretiyor: düğümün zayıflığı literatür yokluğu değil, **doğru terimin henüz denenmemiş olması**. Bu tur ayrıca yeni bir desen ekledi: merkezi destekleyen bir deney (42123692) ile merkezin ölçümünü sorgulayan bir yöntem kritiği (43041367) aynı turda geldi — tıpkı VA152'deki null sonuç gibi, kanıtın yönü tek bir kenar tipine sığmıyor.

## 6. VA44 → VA155 zinciri

VA44–VA154 → **VA155: PET merkezi 7 kenarla desteklendi, FDG sinyal geçerliliği eklendi; 844 kenar/431 düğüm; matris v91**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va155_pet_merkez.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
