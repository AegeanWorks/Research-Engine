# VA334 — tanycit kaynakça çeşitlendi (23. tur); matris v270

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; laktat-junction ağı, açlık yeniden yapılanması ve KD geri getirme null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA333-kanonik-v258.csv dosyasından sıfırdan hesaplandı. 33-kaynak katmanında yalnızca **tanycit** (55 kenar) kaldı; hedef tanycit seçildi. K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va334.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **34324439** (2021, J Clin Invest) | Fare ARC tanycit/POMC | Tanycit glukozu laktata çevirip MCT/Cx43 ağıyla POMC'a verdi; yol baskılanınca yeme/enerji değişti. |
| **39098920** (2024, Nat Commun) | Fare, 5481 ependimosit, besli/12s/24s aç | Açlık tanycit altpopülasyonlarında mekansal/zamansal metabolik kayma; α1/β1'de **az özgül markör**. |
| **40507093** (2025, Nutrients) | Kcna1-null epilepsi, KD | GLUT1 düştü, GFAP arttı; KD GFAP'i geri getirdi **ama GLUT1'i getirmedi**, DCX değişmedi. |

Sonuç: farklı kaynak **33 → 36**; 17 kenar eklendi.

## 3. K5 — aleyhte arama

Dokuz ayrı sorgu: `tanycyte+obesity+mice+glucose+KO`, `tanycyte+not+food intake+metabolic`, `tanycyte+fructose+hypothalamus+mice`, tanycyte-specific KO / G6PT / leptin transport aramaları.
- **40507093** KD'nin GFAP'i düzeltip GLUT1'i düzeltmediğini kaydetti → `MEASUREMENT_ABSENT`.
- **39098920** α1/β1 tanycitlerde az sayıda özgül markör olduğunu verdi → `MEASUREMENT_ABSENT`.
- **34324439** laktat yolu baskılanınca yeme davranışının değiştiğini gösterdi; **41078373** MCT1 etkisinin dokuya göre zıt olduğunu ekledi.
- 42040903, 40316705, 41807678, 41945430, 39087621, 36949050, 35198055, 42180652 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Laktat ağı:** 34324439 tanycit–POMC metabolik bağlantısını Cx43 gap junction'lara bağladı → `mek:hipotalamus`, `mek:istah_davranis`, `mek:POMC-AgRP` köprüleri.
- **Açlık:** 39098920 beslenme durumunun tanycit altpopülasyonlarını yeniden programladığını gösterdi → `TEMPORAL_CONTEXT` + hipotalamus köprüsü.
- **KD null'u:** 40507093 GFAP/GLUT1'in farklı geri döndüğünü gösterdi → `MEASUREMENT_ABSENT` + hipotalamus/BBB köprüleri; epilepsi modeli, obezite iddiası değil.
- **Beşli açık:** fare tanycit ağları/açlık/epilepsi; fruktoz + leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (GLUT1 geri gelmedi; az özgül markör; dokuya bağlı zıt MCT1 etkisi) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — III. ventrikül/ARC | **Tuttu** (ARC tanycit, 3V ependim, 3V çevresi) |
| En çok yanlış çıkmasını beklediğim Ö1 | **Kısmen yanlış** — dar literatüre karşın üç birincil bulundu |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 8'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare modelleri; §A.4 korundu. Laktat/transporter baskılanması ve ketojenik diyet deneysel uygulamalardır, öneri değil; 40507093 epilepsi modelidir. Ledger'a yazılmadı.

## 7. Graf ve matris v270

| Ölçü | VA333 | VA334 |
|---|---|---|
| Kenar | 2187 | **2204** (+17) |
| Düğüm | 981 | **984** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 179768.5 > iştah 113797.5 > hipotalamus 86879.6 > leptin 47978.4 > inflamasyon 39621.7 > POMC-AgRP 30273.8.

## 8. AIKit iç-işleyiş bulgusu

167 uygulamanın ardından rule 7, tanycit'i tek bir 'glukoz sensörü' anlatısından çıkarıyor: laktat ağları POMC aktivitesini sürüyor, açlık altpopülasyonları yeniden düzenliyor ve ketojenik diyet bir markörü düzeltip diğerini düzeltmiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA334 zinciri

VA44–VA333 → **VA334: tanycit 33→36 kaynağa çıkarıldı (laktat/Cx43 ağı, açlık yeniden yapılanması, KD GLUT1 null'u; hipotalamus/iştah/POMC/BBB köprüleri); 2204 kenar/984 düğüm; matris v270**. 33-kaynak katmanı artık boş.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va334_tanycit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
