# VA218 — CBF kaynakça çeşitlendi (4. tur); matris v154

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; yüksek CBF rezilyans mı disfonksiyon mu? Belirsiz.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:CBF` 15 kaynaklı en düşük gruptaydı (dördüncü tur). EPMC tek kayıt HTTPS GET (timeout sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42642885** | İnsan, n=22 MetS | 4 hafta nitrat (pancar suyu) RCT; dinamik serebral otonoregülasyon, fNIRS-türevli serebral oksijenasyon |
| **42483938** | Derleme | Akdeniz diyeti + fiziksel aktivite; aktivite CBF'i artırarak bilişi destekliyor |
| **42908099** | İnsan, n=148 | APOE4 taşıyıcılarında yüksek MTL CBF; **rezilyans mı disfonksiyon mu** pTau217'e bağlı |

Sonuç: farklı kaynak sayısı **15 → 18**; 4 kenar eklendi.

## 2. Yön belirsizliği

42908099, yüksek CBF'in tek anlamlı olmadığını gösteriyor: APOE4 taşıyıcılarında MTL CBF yüksek ama bunun iyi (rezilyans) mi kötü (disfonksiyon) mü olduğu pTau217 durumuna bağlı. `PARTIAL_MEASUREMENT` olarak kaydedildi — "CBF arttı" ifadesinin yönü belirsiz.

Bu, VA197'deki yüksek-kalorili diyetin CBF'yi "kurtardığı" karşı kanıtla birlikte okunmalı: CBF düğümü artık artışın **anlamını** da sorguluyor, sadece varlığını değil.

42642885'teki 4 haftalık müdahale `TEMPORAL_CONTEXT` kenarı kazandırdı.

## 3. Dürüst kısıt

- 42642885 diyet müdahalesi; §A.4 tedavi önerisi değil, mekanizma kanıtı.
- 42483938 derleme; 42908099 korelasyonel.
- Hiçbiri fruktoz yüklemesi içermiyor.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v154

| Ölçü | VA217 | VA218 |
|---|---|---|
| Kenar | 1157 | **1161** (+4) |
| Düğüm | 633 | **636** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 94168.7 > iştah 42457.6 > hipotalamus 36625.7 > leptin 26320.0 > POMC-AgRP 18086.0 > inflamasyon 15369.2.

## 5. AIKit iç-işleyiş bulgusu

51 uygulamanın ardından, kaynak eklemenin bir başka inceliği: bir ölçümün **yönü** de belirsiz olabilir. Düğüm "CBF arttı/azaldı" kayıtlarıyla dolu ama 42908099 artışın anlamını bağlama (pTau217, genotip) bağlıyor. Graf bunu `PARTIAL_MEASUREMENT` ile tutuyor. Yani rule 7 üç ayrı belirsizlik tipi biriktirdi: ölçüm sınırı (fNIRS/MRS/AMPK), karşı kanıt, ve şimdi **yön belirsizliği**.

## 6. VA44 → VA218 zinciri

VA44–VA217 → **VA218: CBF 15→18 kaynağa çıkarıldı (4 hafta nitrat RCT, diyet/aktivite derlemesi, APOE4 yön belirsizliği PARTIAL); 1161 kenar/636 düğüm; matris v154**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va218_cbf_kaynak4.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
