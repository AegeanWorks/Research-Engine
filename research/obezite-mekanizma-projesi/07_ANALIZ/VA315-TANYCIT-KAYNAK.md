# VA315 — Tanycit kaynakça çeşitlendi (5. tur); matris v251

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; genetik yöntem null'u, bariyer ifadesi ve taşıma sonlanım null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA314-kanonik-v239.csv dosyasından sıfırdan hesaplandı. 30-kaynak katmanının **son düğümü tanycit** (48 kenar) kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA297'de 27→30 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va315.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42040903** (2026, FASEB BioAdvances) | Rax-CreER×BMPR1Aflox fare | Reporter aktivasyonuna karşın erişkin tanycitlerde etkili knockout **yok**; hedeflenmeyen hücrelerde kompansatör artış. |
| **42339091** (2026, Front Endocrinol) | Dio3-Cre etiketleme | Dio3 tanycitlerde, araknoid bariyerde, koroid pleksus epitelinde ve perisitlerde ifade edildi. |
| **41242296** (2025, BBRC) | Tanycit nanopartikül taşıması | PCL parçacıkları ARC/VMH nöronlarına taşındı **ama** kilo/glukoz/insulin ve nöroiltihap değişmedi. |

Sonuç: farklı kaynak **30 → 33**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `tanycyte+GLP-1+food intake`, `tanycyte+leptin+not`, `median eminence tanycyte+barrier+transport`, `tanycyte+calcium+glucose+mice`, `tanycyte+insulin+transport+blood`.
- **42040903** Cre reporter'ının gen tüketmesini garanti etmediğini gösterdi → `MEASUREMENT_ABSENT`.
- **41242296** tanycit aracılı taşımanın metabolik fenotipi değiştirmediğini kaydetti → `MEASUREMENT_ABSENT`.
- 42441404, 42722379, 41613416, 42259293, 41807678, 42180652, 42323316, 41945430, 40904345 zaten grafikte; derlemeler ve PMID'siz 'Annexin A1' kaydı elendi.

## 4. Kopru ve sınırlar

- **Yöntem null'u:** 42040903 tanycit genetik manipülasyonunun teknik olarak zor olduğunu, reporter'ın yetersiz kaldığını gösterdi → `MEASUREMENT_ABSENT` + hipotalamus köprüsü.
- **Bariyer ifadesi:** 42339091 Dio3'ü tanycit ve kan–BOS/kan–beyin bariyer arayüzlerinde gösterdi → `mek:BBB`, `mek:hipotalamus` köprüleri.
- **Taşıma null'u:** 41242296 tanycitlerin ilaç taşıyıcı olarak işlev görmesine karşın metabolik sonlanım olmadığını kaydetti → `mek:hipotalamus` köprüsü + `MEASUREMENT_ABSENT`.
- **Beşli açık:** fare, fruktoz verilmedi; insan + hipotalamus + tanycit + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (Cre≠knockout; metabolik fenotip değişmedi) |
| Ö3 — beşli açık | **Tuttu** (fare; fruktoz yok) |
| Ö4 — fare/median eminens | **Tuttu** (tanycit/bariyer kompartmanı) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişim sorunları curl ile aşıldı) |
| Taban-oran (%30) | 10 adayın 10'u EPMC'de doğrulandı; 9'u zaten grafikte, 1'i PMID'siz elendi |

## 6. Dürüst kısıt

Fare genetik/bariyer/taşıma modelleri; §A.4 korundu. Tamoksifen, AAV ve nanopartiküller deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v251

| Ölçü | VA314 | VA315 |
|---|---|---|
| Kenar | 1972 | **1983** (+11) |
| Düğüm | 924 | **927** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 163462.4 > iştah 98720.4 > hipotalamus 77148.6 > leptin 44887.0 > inflamasyon 34317.3 > POMC-AgRP 28243.5.

## 8. AIKit iç-işleyiş bulgusu

148 uygulamanın ardından rule 7, tanyciti tek bir 'metabolik sensör' anlatısından çıkarıyor: reporter aktivasyonu gen tüketmesini garanti etmiyor, Dio3 bariyer arayüzlerini işaretliyor ve tanycit aracılı taşıma metabolik sonlanım değiştirmeden gerçekleşiyor. Bu turdan sonra 30-kaynak katmanı da bitti.

## 9. VA44 → VA315 zinciri

VA44–VA314 → **VA315: tanycit 30→33 kaynağa çıkarıldı (Cre yöntem null'u, Dio3 bariyer ifadesi, taşıma/metabolizma null'u; BBB/hipotalamus köprüleri); 1983 kenar/927 düğüm; matris v251; 30-kaynak katmanı temizlendi**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va315_tanycit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
