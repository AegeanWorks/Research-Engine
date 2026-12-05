# VA225 — KHK kaynakça çeşitlendi (3. tur); matris v161

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; aynı fruktoz yolu ALDOB bağlamında HCC'yi baskılıyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:KHK` 16 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42178306** | İnsan HCC hücre/doku | **KARŞI YÖN:** Fruktoz HCC'yi **baskılıyor** — F1P aracılığıyla MPI inhibisyonu (ALDOB eksikliğinde); insan verisi fruktoz–karaciğer kanseri ilişkisini desteklemiyor |
| **41471354** | HCC hücre | **KHK-A** izoformu, oksidatif stres yolu; sanal tarama |
| **39861187** | In silico | **KHK-C** izoformu, α-mangostin analogları inhibitör taraması |

Sonuç: farklı kaynak sayısı **16 → 19**; 4 kenar eklendi.

## 2. Karşı kanıt

42178306 bu serinin en net **karşı yön** bulgularından biri. Hayvan çalışmaları yüksek fruktozun HCC'yi teşvik ettiğini öne sürerken, insan verisi bu ilişkiyi desteklemiyor; üstelik ALDOB eksikliğinde fruktoz **F1P → MPI inhibisyonu** yoluyla tümörü baskılıyor. Yani aynı fruktolitik yol, enzim bağlamına göre **zıt** sonuç veriyor. `PARTIAL_MEASUREMENT` olarak kaydedildi; tek bir "fruktoz kanseri teşvik eder" cümlesi mümkün değil.

Bu, AMPK akut/kronik, CBF rezilyans/disfonksiyon, ChREBP stres/gebelik ve poliyol yön meselesinden sonra **karşı-yön** temasının beşinci örneği.

## 3. İzoform ayrımı

41471354 (KHK-A) ve 39861187 (KHK-C), aynı genin iki izoformunun farklı bağlamlarda (oksidatif stres vs. klasik fruktoz metabolizması) hedef alındığını gösteriyor. Düğüm artık izoform düzeyinde ayrışıyor.

## 4. Dürüst kısıt

- 42178306 insan hücre/doku; diğer iki in silico/hücre.
- İnhibitör taramaları mekanizma kanıtı; §A.4 tedavi önerisi değil.
- Karaciğer/kanser bağlamı; merkezî fruktoz–beyin iddiasına dolaylı, kapsam notu kaydedildi.
- §A.4 korundu; ledger'a yazılmadı.

## 5. Graf ve matris v161

| Ölçü | VA224 | VA225 |
|---|---|---|
| Kenar | 1188 | **1192** (+4) |
| Düğüm | 654 | **657** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 101180.2 > iştah 44343.1 > hipotalamus 37884.6 > leptin 27429.0 > POMC-AgRP 18721.6 > inflamasyon 16345.0.

## 6. AIKit iç-işleyiş bulgusu

58 uygulamanın ardından rule 7'nin karşı-kanıt deposu büyüdü: her tur, iddianın lehine olan kayıtları değil, **onu sınırlayan** kayıtları da ekliyor. Graf, bir iddiayı destekleyen ve çürüten kanıtı aynı düğümde tip etiketleriyle birlikte tutuyor; bu, tek yönlü bir özetin yapamayacağı bir şeffaflık.

## 7. VA44 → VA225 zinciri

VA44–VA224 → **VA225: KHK 16→19 kaynağa çıkarıldı (ALDOB bağlamında fruktozun HCC'yi baskılaması olarak karşı-kanıt, KHK-A/C izoformları); 1192 kenar/657 düğüm; matris v161**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va225_khk_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
