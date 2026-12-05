# VA135 — Leptin sekresyon paternleri + glia inflammaging; matris v71

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; 5 kaydın tamamı derleme, birincil deney değil.

## 1. Leptin zamanı yeniden doğrulandı

**PMID 42509824** ("Secretion Patterns of Leptin", 1994–2026 literatür taraması): leptin otokrin/parakrin/nörohumoral yollarla, özellikle **hipotalamik-leptin-melanokortin ekseni** üzerinden enerji dengesini düzenliyor; diyet kontrolü, ilaç ve egzersiz leptin düzeylerini değiştiriyor.

VA109'da 8 çalışma üzerinden "leptin sonucu örnekleme penceresiyle ayrışıyor" demiştik. Bu derleme aynı fikri **leptin sekresyon paternleri** literatüründen destekliyor; bu yüzden `TEMPORAL_CONTEXT` kenarı eklendi.

## 2. Glia inflammaging tüm hücre tiplerini birleştirdi

**PMID 42722379** (2026): yaşlanmayla hipotalamusta **mikroglia, astrosit, tanycit ve nöral kök hücreler** senescens fenotipi kazanıyor; bu, glukoz algısı, enerji dengesi ve insulin yanıtını bozuyor. Yani VA126–VA134'te ayrı ayrı eklenen dört glia düğümü tek bir kaynakta bir araya geldi.

Diğer derlemeler:
- 42453293 — hipotalamik astrositler glukozu algılıyor ve sistemik glukoz dengesini ayarlıyor.
- 42985128 — astrositler glutamat, iyon dengesi, iltihap, enerji metabolizması ve **BBB bütünlüğünü** kontrol ediyor (obezite hipertansiyonu bağlamında).
- 42401161 — tanycitler BOS→kan Tau taşıyor; AD'de parçalanıyor; metabolik/neuroendokrin rolleri korunuyor.

## 3. Graf ve matris v71

| Ölçü | VA134 | VA135 |
|---|---|---|
| Kenar | 648 | **662** (+14) |
| Düğüm | 342 | **347** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 29552.0 > hipotalamus 12508.5 > leptin 12212.5 > POMC-AgRP 9255.1 > iştah 7218.0 > iddia2263 6110.2.

## 4. Dürüst kısıt

- **5 kaydın tamamı derleme**; hiçbiri birincil deney değil. `REVIEW_LINK` ve tek `TEMPORAL_CONTEXT` dışında yeni kanıt sınıfı yok.
- 42509824 2026 tarihli kapsamlı bir review; kendi iddiaları birincil kaynaklara dayanıyor ama biz o birincil kaynakları bu turda doğrulamadık.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

VA109'da leptin zaman penceresini 8 birincil çalışmadan çıkarmıştık; VA135'te aynı kuralı bir derlemeden gelen `TEMPORAL_CONTEXT` kenarıyla pekiştirdik. İki farklı kanıt sınıfı (birincil ölçüm ve literatür sentezi) aynı kenar tipini paylaşıyor — grafikte bunlar `origin` alanıyla ayrılıyor ama kenar tipi tek. Bu, "kanıt gücü"nün kenar tipine sığmayıp `origin`/kaynak alanına taştığı bir başka örnek.

## 6. VA44 → VA135 zinciri

VA44–VA134 → **VA135: leptin sekresyon paternleri TEMPORAL_CONTEXT olarak eklendi; glia inflammaging dört hücre tipini tek kaynakta birleştirdi; 662 kenar/347 düğüm; matris v71**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va135_glia_leptin.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
