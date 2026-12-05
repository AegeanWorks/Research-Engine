# VA235 — Tanycit kaynakça çeşitlendi (3. tur); matris v171

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; tanycit gelişimsel pencere, sirkadiyen saat ve nöron köprüsü.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:tanycit` 18 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET (timeout sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **41807678** | Fare | Tanycit **G6PT** susturulması, **ergen postnatal** aşırı beslenmeyle oluşan obeziteyi önlüyor |
| **40316705** | Fare | Tanycit'ten **AGRP/NPY nöronlarına adenozin** sinyali (TSPO, Cx43, A1 reseptör) |
| **42441404** | Fare, **dişi** | Tanycit **BMAL1** saati HFD kilo artışını düzenliyor; dişilere özgü arkuat nörogenez |

Sonuç: farklı kaynak sayısı **18 → 21**; 7 kenar eklendi.

## 2. Üç zaman katmanı

- **Gelişimsel pencere:** 41807678, tanycit G6PT'sinin ergenlik dönemindeki aşırı beslenmenin etkisini belirlediğini gösteriyor → `TEMPORAL_CONTEXT`.
- **Sirkadiyen:** 42441404, tanycitlerde saat genlerinin yüksek genlikle döndüğünü ve BMAL1 silinmesinin HFD kilo artışını azalttığını gösteriyor → ikinci `TEMPORAL_CONTEXT`.
- **Nöron köprüsü:** 40316705, tanycitin ATP'sini Cx43 hemikanallarla salıp adenozine çevirdiğini ve bunun AGRP/NPY nöronlarındaki A1 reseptörlerine bağlandığını gösteriyor. Aynı kayıt **POMC-AgRP** düğümüne de yazıldı.

Bu, VA229'da CB1→leptın ve VA234'te fNIRS→istah köprülerinden sonra üçüncü merkezi köprü.

## 3. Cinsiyet

42441404, etkinin **dişi farelerde** görüldüğünü, erkeklerde görülmediğini bildiriyor → `PARTIAL_MEASUREMENT`. Cinsiyet boyutu BB, mikroglia, astrosit, gliosis, CB1 ve fNIRS'ten sonra tanycit kolunda da görülüyor.

## 4. Dürüst kısıt

- Üçü de fare; insansal tanycit verisi yok.
- 41807678 koruyucu yön (susturma obeziteyi önlüyor) — tek bir "tanycit zararlı" cümlesi yetmiyor.
- §A.4 korundu; ledger'a yazılmadı.

## 5. Graf ve matris v171

| Ölçü | VA234 | VA235 |
|---|---|---|
| Kenar | 1241 | **1248** (+7) |
| Düğüm | 684 | **687** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 108346.6 > iştah 49862.4 > hipotalamus 40372.5 > leptin 29996.8 > POMC-AgRP 19788.5 > inflamasyon 17394.2.

## 6. AIKit iç-işleyiş bulgusu

69 uygulamanın ardından rule 7, **zamanın farklı ölçeklerini** aynı düğümde biriktiriyor: gelişimsel pencere, sirkadiyen döngü ve akut sinyal. Tanycit düğümü artık üç farklı zaman tipini ayrı etiketlerle taşıyor. "Zaman boyutu" tek bir kavram değil; graf onu ölçeğine göre ayırıyor.

## 7. VA44 → VA235 zinciri

VA44–VA234 → **VA235: tanycit 18→21 kaynağa çıkarıldı (gelişimsel G6PT, AGRP/NPY adenozin köprüsü, dişiye özgü BMAL1 saati); 1248 kenar/687 düğüm; matris v171**.

## 8. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va235_tanycit_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
