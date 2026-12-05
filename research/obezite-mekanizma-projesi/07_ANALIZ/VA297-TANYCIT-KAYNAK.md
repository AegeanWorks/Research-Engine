# VA297 — Tanycit kaynakça çeşitlendi (4. tur); matris v233

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; EV ritmi, laktat transferi ve AMPK null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA296-kanonik-v221.csv dosyasından sıfırdan hesaplandı. 27-kaynak katmanının **son düğümü tanycit** (42 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA279'da 24→27 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va297.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41787128** (2026, Nat Metab) | Fare Sox2+ tanycit EV'leri | EV salınımı günlük ritmik; baskılanınca yeme ritmi/kilo/glukoz bozuldu, takviye korudu; ppIns ve mTORC/Rictor aracı. |
| **40032881** (2025, Sci Rep) | Sıçan ARC MCT2 knockdown | Nöronal MCT2 baskısı gıda alımı ve kiloyu **arttırdı**; laktat transferi koruyucu. |
| **40906269** (2025, Neurochem Res) | Sıçan, arka beyin laktat | α2-tanycit Glut2/glukokinaz/Kir6.2 transkriptlerini cinsiyete özgü düzenledi; **AMPK α1/α2 etkilenmedi**. |

Sonuç: farklı kaynak **27 → 30**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `tanycyte+obesity 2024-2026`, `tanycyte+GLP-1/food`, `tanycyte+not+differentiation/proliferation`, `median eminence+tanycyte+barrier/transport`.
- **40032881** MCT2 knockdown sonrası yeme/kilo artışını bildirdi → koruyucu/karşı-yön.
- **40906269** arka beyin laktatının tanycit AMPK profillerini değiştirmediğini kaydetti → `MEASUREMENT_ABSENT`.
- 42350670, 41807678, 39087621, 39047908, 42441404, 42323316, 41945430, 41613416, 40316705, 32173924, 36949050 zaten grafikte; baskı öncesi kayıtlar elendi.

## 4. Kopru ve sınırlar

- **EV ritmi:** 41787128 tanycit EV'lerinin yeme günlük ritmini ppIns/mTORC ile sürdürdüğünü gösterdi → `mek:hipotalamus`, `mek:istah_davranis` köprüleri; EV takviyesi deneyseldir.
- **Laktat transferi:** 40032881 nöronal MCT2 kaybının yeme/kilo artırdığını gösterdi → laktat transferi koruyucu; `mek:hipotalamus`, `mek:istah_davranis`, `mek:POMC-AgRP` köprüleri.
- **AMPK null'u:** 40906269 laktatın birçok tanycit duyarga genini düzenlemesine karşın AMPK altbirimlerini etkilemediğini kaydetti → `mek:hipotalamus`, `mek:AMPK` köprüleri ve `MEASUREMENT_ABSENT`.
- **Beşli açık:** fare/sıçan, fruktoz verilmedi; insan + hipotalamus + tanycit + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (MCT2 KD yemeyi artırdı; AMPK etkilenmedi) |
| Ö3 — beşli açık | **Tuttu** (fruktoz verilmedi) |
| Ö4 — fare/median eminens | **Tuttu** (hipotalamik tanycit ölçümleri) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 11 adayın 11'i EPMC'de doğrulandı; 11'i zaten grafikte, baskı öncesi kayıtlar elendi |

## 6. Dürüst kısıt

Fare/sıçan modelleri; §A.4 korundu. EV takviyesi ve MCT2 knockdown kaynaklarda deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v233

| Ölçü | VA296 | VA297 |
|---|---|---|
| Kenar | 1773 | **1787** (+14) |
| Düğüm | 870 | **873** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 149740.5 > iştah 85255.4 > hipotalamus 69452.8 > leptin 42568.4 > inflamasyon 29574.0 > POMC-AgRP 26862.2.

## 8. AIKit iç-işleyiş bulgusu

130 uygulamanın ardından rule 7, tanyciti dört katmanda ayırıyor: EV'lerle yeme ritmi, laktat transferiyle iştah kontrolü, duyarga genlerinin cinsiyete bağlı ayarı ve AMPK'nın laktata duyarsızlığı. Bu turdan sonra 27-kaynak katmanı da bitti.

## 9. VA44 → VA297 zinciri

VA44–VA296 → **VA297: tanycit 27→30 kaynağa çıkarıldı (EV→yeme ritmi, MCT2/laktat koruması, AMPK null'u; hipotalamus/iştah/POMC-AgRP/AMPK köprüleri); 1787 kenar/873 düğüm; matris v233; 27-kaynak katmanı temizlendi**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va297_tanycit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
