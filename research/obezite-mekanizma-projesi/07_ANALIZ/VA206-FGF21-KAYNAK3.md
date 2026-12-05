# VA206 — FGF21 kaynakça çeşitlendi (3. tur); matris v142

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; karaciğer hormonu beyindeki oksitosin devresine dokunuyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:FGF21` 13 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **41638650** | Fare | **FGF21 → PVH oksitosin nöronları** geri beslemesi şeker iştahını baskılıyor; nadir şekerler FGF21'i indükleyip obeziteyi azaltıyor (1 ay) |
| **42200816** | **İnsan, n=31** | Postmenopozal kadınlarda plazma FGF21 ve metabolik sendrom; 12 haftalık çok modlu program |
| **42230515** | Derleme + meta-analiz, n=2963 | Koroner arter hastalığında dolaşımdaki FGF21 yüksek — biyomarker rolü |

Sonuç: farklı kaynak sayısı **13 → 16**; 4 kenar eklendi. Graf **600 düğüme** ulaştı.

## 2. Beyin devresi

41638650, FGF21'in karaciğerden hipotalamusa (PVH oksitosin nöronları) sinyal göndererek **şeker iştahını baskıladığını** gösteriyor. Bu, VA177'deki "FGF21 hipotalamus dışı (ark beyin) etki" bulgusuyla birlikte okunmalı: FGF21 farklı beyin bölgelerinde farklı devreler kullanıyor. Yaklaşık 35 turdur tekrar eden "aynı molekül, farklı devre" örüntüsü bir kez daha.

41638650 ayrıca `mek:istah_davranis` düğümüne de bağlandı — tek kaynak iki düğüme hizmet ediyor (VA196'daki gibi).

## 3. Dürüst kısıt

- 41638650 fare ve nadir şeker müdahalesi; §A.4 tedavi önerisi değil.
- 42200816 küçük kohort (n=31), meme kanseri survivors; metabolik sendrom bağlamı.
- 42230515 derleme; kardiyovasküler biyomarker, fruktoz değil.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v142

| Ölçü | VA205 | VA206 |
|---|---|---|
| Kenar | 1108 | **1112** (+4) |
| Düğüm | 597 | **600** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 85043.6 > iştah 38159.4 > hipotalamus 31655.5 > leptin 24377.0 > POMC-AgRP 17042.9 > inflamasyon 14132.0.

## 5. AIKit iç-işleyiş bulgusu

39 uygulamanın ardından, kaynak eklemenin tek bir düğümle sınırlı olmadığı iyice netleşti: 41638650 hem FGF21 hem iştah düğümüne kenar yazdı. Kural yerel bir hedef seçiyor (en düşük kaynaklı düğüm) ama kayıtlar komşu düğümleri de güncelliyor. Grafın bütünü, yerel işlemlerin küresel birikimi — tek düğüm başına raporlamak bu etkileşimi gizliyor.

## 6. VA44 → VA206 zinciri

VA44–VA205 → **VA206: FGF21 13→16 kaynağa çıkarıldı (karaciğer→hipotalamus oksitosin devresi, insan MetS kohortu, CAD biyomarkeri); 1112 kenar/600 düğüm; matris v142**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va206_fgf21_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
