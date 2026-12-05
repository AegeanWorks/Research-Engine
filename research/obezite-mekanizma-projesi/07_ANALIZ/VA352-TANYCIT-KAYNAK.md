# VA352 — tanycit kaynakça çeşitlendi (41. tur); matris v288

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; egzersiz süresi, bromelain null'u ve 3V mikrodiyaliz ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA351-kanonik-v276.csv dosyasından sıfırdan hesaplandı. 36-kaynak katmanında yalnızca **tanycit** (66 kenar) kaldı; hedef bu düğüm seçildi. K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va352.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42276060** (2026, Stem Cell Rep) | Fare, gönüllü koşu + HFD | Kısa koşu ME nörogenezini **kurtardı**, uzun koşu **kurtarmadı**; selenyum kısa etkiyi taklit etti. |
| **40864762** (2025, Curr Issues Mol Biol) | Sıçan HFD + bromelain | POMC normale döndü, GLUT2 geri geldi; **NPY/FGF2 değişmedi**, SDBro'da IGF1R beklenmedik arttı. |
| **42544443** (2026, J Exp Biol) | Hamster 3V mikrodiyaliz | Torpor/uyanma metabolitleri 2 saatte örneklandi; hibernasyon **etkilenmedi**. |

Sonuç: farklı kaynak **36 → 39**; 18 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `tanycyte+obesity+mice+glucose+knockout`, `tanycyte+not+food intake+metabolic`, `tanycyte+fructose+hypothalamus+mice`; koşu/3V aramaları.
- **42276060** kısa ve uzun süreli egzersizin zıt etkilerini verdi → karşı-yön.
- **40864762** NPY/FGF2'de değişim olmadığını ve IGF1R'in beklenmedik arttığını kaydetti → `MEASUREMENT_ABSENT`.
- **42544443** mikrodiyalizin hibernasyonu bozmadığını gösterdi → `MEASUREMENT_ABSENT`.
- 42040903, 39087621, 40316705, 41807678, 41945430, 42441404, 40507093 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Egzersiz:** 42276060 ME nörogenezini süreye bağlı olarak etkiledi → `TEMPORAL_CONTEXT` + hipotalamus köprüsü.
- **Bromelain:** 40864762 hipotalamik peptitleri kısmen düzeltti → `MEASUREMENT_ABSENT` + iştah köprüsü.
- **3V:** 42544443 tanycit sınırındaki CSF metabolitlerini izleme yöntemini verdi → `TEMPORAL_CONTEXT` + hipotalamus/BBB köprüleri.
- **Beşli açık:** fare/sıçan/hamster ME/3V; fruktoz aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (kısa/uzun koşu zıtlığı; NPY null'u; hibernasyon null'u) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — III. ventrikül/ME/ARC | **Tuttu** (ME nörogenezi, hipotalamik peptitler, 3V CSF) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

Fare/sıçan/hamster modelleri; §A.4 korundu. Koşu, selenyum ve bromelain deneysel uygulamalardır, öneri değil; 42544443 yöntem geliştirme çalışmasıdır, obezite iddiası taşımaz. Ledger'a yazılmadı.

## 7. Graf ve matris v288

| Ölçü | VA351 | VA352 |
|---|---|---|
| Kenar | 2405 | **2423** (+18) |
| Düğüm | 1035 | **1038** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 197909.4 > iştah 126772.0 > hipotalamus 97735.0 > leptin 50352.0 > inflamasyon 46826.6 > CBF 34096.5.

## 8. AIKit iç-işleyiş bulgusu

185 uygulamanın ardından rule 7, tanycit'i tek bir 'hipotalamik glukoz sensörü' anlatısından çıkarıyor: kısa egzersiz ME'de nörogenezi kurtarıp uzun egzersiz kurtarmıyor, bromelain POMC/GLUT2'yi düzeltirken NPY'yi değiştirmiyor ve 3V mikrodiyaliz metabolitleri canlı izliyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA352 zinciri

VA44–VA351 → **VA352: tanycit 36→39 kaynağa çıkarıldı (egzersiz süresi, bromelain null'u, 3V mikrodiyaliz; hipotalamus/iştah/BBB köprüleri); 2423 kenar/1038 düğüm; matris v288**. 36-kaynak katmanı artık boş.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va352_tanycit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
