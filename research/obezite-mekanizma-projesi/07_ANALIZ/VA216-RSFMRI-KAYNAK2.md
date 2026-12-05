# VA216 — Resting-state fMRI kaynakça çeşitlendi (2. tur); matris v152

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; karaciğer yağı odul devresini aracılıyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:RS_fMRI` 15 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **40392946** | **İnsan T2DM** | 24 hafta intranasal insulin; mPFC–hipokampus rsFC artışı |
| **40973949** | **İnsan, n=136** | MASLD; karaciğer yağı hipokampus–orbitofrontal odul devresini **aracılıyor**, bilişsel-duygusal bozulma |
| **42393033** | İnsan AUD | Serebellar FDG-PET hiper metabolizması ile fronto-serebellar rs-FC ilişkisi |

Sonuç: farklı kaynak sayısı **15 → 18**; 5 kenar eklendi.

## 2. Aracılık ve köprüler

40973949, karaciğer yağının beyin odul devresini **aracı** olarak etkilediğini gösteriyor — yani periferik metabolik değişken, doğrudan beyin fonksiyonuna değil bir ara devre üzerinden etki ediyor. Bu, grafiğin `mek:hipokampus` düğümüne de kenar yazdı (yerel hedef, küresel etki).

42393033 ise PET ve fMRI'i bir araya getiriyor: aynı hastada hem metabolik (FDG-PET) hem fonksiyonel (rs-fMRI) ölçüm. Bu bir **yöntem köprüsü** — grafiğin `PET_beyin_metabolizma` ve `RS_fMRI` kollarını yaklaştırıyor.

40392946'daki 24 haftalık müdahale `TEMPORAL_CONTEXT` kenarı kazandırdı.

## 3. Dürüst kısıt

- 40392946 ve 42393033 müdahale/hastalık; §A.4 tedavi önerisi değil, mekanizma kanıtı.
- 42393033 alkol kullanım bozukluğu; fruktoz değil — yöntem köprüsü.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v152

| Ölçü | VA215 | VA216 |
|---|---|---|
| Kenar | 1147 | **1152** (+5) |
| Düğüm | 627 | **630** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 92548.6 > iştah 42096.7 > hipotalamus 35723.4 > leptin 26135.2 > POMC-AgRP 17924.6 > inflamasyon 15202.4.

## 5. AIKit iç-işleyiş bulgusu

49 uygulamanın ardından, kaynak eklemenin üç ayrı etkisi bir arada görüldü: (1) merkezî iddiayı destekleyen mekanizma (insulin-rsFC), (2) komşu düğüme köprü (hipokampus), (3) yöntem köprüsü (PET-fMRI). Bir kuralın tek bir düğümü hedeflemesi, bu çoklu etkiyi gizliyor. Graf, her etkiyi ayrı kenar olarak tutuyor; rapor bunları ayrı ayrı saymalı.

## 6. VA44 → VA216 zinciri

VA44–VA215 → **VA216: RS-fMRI 15→18 kaynağa çıkarıldı (24 hafta insulin, karaciğer yağı aracılığı, PET-fMRI köprüsü); 1152 kenar/630 düğüm; matris v152**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va216_rsfmri_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
