# VA287 — AMPK kaynakça çeşitlendi (7. tur); matris v223

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; vagal leptIN yolu, doku-zıt AMPK yönü ve ARC kalsiyum mekanizması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA286-kanonik-v211.csv dosyasından sıfırdan hesaplandı. 23/24/25 katmanları temizlendi; 26-kaynak katmanında **AMPK** (37 kenar) vardı; hedef AMPK seçildi (son doğrudan hedef VA257). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va287.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **39186956** (2024, J Nutr Biochem) | Sıçan HFD, leptIN ± lidokain, eşit gida | LeptIN karaciğer lipit/iltihabını **gida alımı değişmeden** azalttı; vagal JAK2-STAT3/AMPK → p-AMPK/ACC1 → **DNL düştü**; lidokain etkiyi ortadan kaldırdı. |
| **33572687** (2021, IJMS) | Fare, p-kumarik asit | Periferik AMPK'yi **aktif etti**, hipotalamik AMPK'yi **baskıladı**; hipotalamik leptIN duyarlılığı arttı, POMC↑/AgRP↓, gida alımı azaldı. |
| **33103452** (2020, Am J Physiol) | Sıçan ARC NPY nöronları, patch-clamp | LeptIN'in L-tip kalsiyum kanal inhibisyonu Compound C ile önlendi, AICAR ile değişti → AMPK aracılı. |

Sonuç: farklı kaynak **26 → 29**; 16 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `AMPK+fructose+lipogenesis 2024-2026`, `AMPK activation+HFD+hypothalamus`, `AMPK+not+obesity+knockout`, `AMPK+leptin+food intake`.
- **33572687** periferik ve merkezi AMPK'nın **zıt yönlerde** değiştiğini gösterdi → karşı-yön kaydı.
- **33103452** AMPK bloke edildiğinde leptIN etkisinin değiştiğini kaydetti → mekanistik bağımlılık.
- **39186956** eşit gida alımına karşın etki gördü → iştah dışı yol.
- 36096244 ve 42066046 zaten grafikte; doğal ürün/derleme kayıtları elendi.

## 4. Kopru ve sınırlar

- **Vagal yol:** 39186956 leptIN'in JAK2-STAT3/AMPK üzerinden karaciğer DNL ve iltihabını azalttığını gösterdi → `mek:leptin`, `mek:inflamasyon`, `mek:DNL` köprüleri; gida alımı eşit tutulduğu için iştah dışı mekanizma.
- **Doku zıtlığı:** 33572687 aynı bileşiğin karaciğerde AMPK'yi aktif, hipotalamusta baskıladığını kaydetti → tek yönlü 'AMPK her yerde faydalı' anlatısı kırıldı; `mek:hipotalamus`, `mek:leptin`, `mek:POMC-AgRP`, `mek:istah_davranis` köprüleri.
- **Hücresel mekanizma:** 33103452 AMPK'nın ARC NPY nöronlarında leptIN'in kalsiyum kanalı etkisini düzenlediğini gösterdi → `mek:hipotalamus`, `mek:leptin`, `mek:POMC-AgRP` köprüleri.
- **Beşli açık:** üçü de sıçan/fare, fruktoz verilmedi; insan + hipotalamus + AMPK + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (33572687 doku-zıt yön; 33103452 AMPK bağımlılığı) |
| Ö3 — beşli açık | **Tuttu** (fruktoz verilmedi) |
| Ö4 — karaciğer/kas/adipoz/hayvan | **Kısmen tuttu** (karaciğer ve hipotalamus ölçüldü; kas/adipoz bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 9 adayın 9'u EPMC'de doğrulandı; 2'si zaten grafikte, geri kalanları derleme/doğal ürün nedeniyle elendi |

## 6. Dürüst kısıt

Sıçan/fare modelleri ve ex-vivo nöronlar; §A.4 korundu. Lidokain, p-kumarik asit, Compound C ve AICAR kaynaklarda deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v223

| Ölçü | VA286 | VA287 |
|---|---|---|
| Kenar | 1667 | **1683** (+16) |
| Düğüm | 840 | **843** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 143623.4 > iştah 76588.2 > hipotalamus 62662.9 > leptin 41487.6 > inflamasyon 27996.0 > POMC-AgRP 26045.0.

## 8. AIKit iç-işleyiş bulgusu

120 uygulamanın ardından rule 7, AMPK'i tek bir 'enerji sensörü' anlatısından çıkarıyor: leptIN vagal yolla karaciğer DNL'yi baskılıyor, aynı bileşik periferde AMPK'yi aktifken hipotalamusta baskılıyor ve ARC NPY nöronlarında AMPK leptIN'in kalsiyum kanalı etkisini taşıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA287 zinciri

VA44–VA286 → **VA287: AMPK 26→29 kaynağa çıkarıldı (vagal leptIN→DNL, periferik/merkezi zıt AMPK yönü, ARC kalsiyum mekanizması; leptin/hipotalamus/POMC-AgRP/iştah/DNL köprüleri); 1683 kenar/843 düğüm; matris v223**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va287_ampk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
