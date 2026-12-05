# VA177 — Eşik indirildi: FGF21 kaynakça çeşitlendi; matris v113

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; merkezî anlatıya karşı gelen veri, en az destekleyen kadar önemli.

## 1. Eşik değişimi

Yedinci kural ≥10 eşiğinde tükendi (VA176). Bu turda eşik **≥8**'e indirildi ve üç yeni hedef belirdi: `mek:FGF21`, `mek:CBF`, `mek:ChREBP` (her biri 4 farklı kaynak). İlk hedef `mek:FGF21` — fruktoz duyarlı metabolik hormon.

Beş kaynak EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **41238906** | **İnsan + fare** | G3P → ChREBP → **FGF21 transkripsiyonu**; FGF21 beyinde tatlı/alkol alımını baskılıyor; karaciğer–beyin iletimi |
| **42669966** | **İnsan, n=75** | GDM'de perinatal serum FGF21; T1→T2 artış, T3'te yüksek kalma; postpartum insülin direnci ilişkisi |
| **41920739** | Fare | Farmakolojik FGF21, **NTS/AP KLB nöronları** ve parabrakiyal projeksiyonla obeziteyi tersine çeviriyor — **hipotalamus gerekli değil** |
| **41920734** | Fare | NTS-KLB nöronları gerekli; **SCN, PVN, VMH (hipotalamik çekirdekler) gerekli değil** |
| **42957849** | Derleme | FGF21/GDF15 stres mediatörleri, obezite/T2D |

Sonuç: farklı kaynak sayısı **4 → 9**; 7 kenar eklendi.

## 2. Merkezî anlatıya karşı kanıt

Bu turun en önemli bulgusu iki fare çalışmasından geldi: FGF21'nin merkezi etkileri **ark beyinde (NTS/AP → parabrakiyal)**, hipotalamusta değil. Projenin hipotalamus-merkezli çerçevesiyle doğrudan çelişiyor. Bu yüzden:

- `EVIDENCE_LINK` / `ANIMAL_MECHANISM` ile düğüme eklendiler (meşru mekanizma kanıtı),
- **aynı zamanda** `PARTIAL_MEASUREMENT` ile hipotalamus varsayımının sınırı kaydedildi.

Yani kaynak hem destek hem sınır taşıyor — tıpkı VA176'daki 41908279 gibi. Graf, bir kaynağı tek boyutlu özetlemek zorunda değil.

## 3. Graf ve matris v113

| Ölçü | VA176 | VA177 |
|---|---|---|
| Kenar | 980 | **987** (+7) |
| Düğüm | 497 | **502** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 59391.2 > iştah 28349.5 > hipotalamus 21182.3 > leptin 19759.9 > POMC-AgRP 14166.6 > inflamasyon 11142.6.

## 4. Dürüst kısıt

- 41238906 sitrin eksikliği modeli; fruktoz değil, tatlı/alkol tercihi.
- 42669966 GDM kadınları; obezite/fruktoz müdahalesi yok.
- 41920739/41920734 **farmakolojik** FGF21 (§A.4: tedavi önerisi değil, mekanizma kanıtı).
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Eşiği düşürmek kuralı yeniden üretken yaptı ama yeni bir risk getirdi: düşük dereceli düğümler genellikle **daha az merkezî** olduğundan, eklenen kaynaklar merkezî iddiayı destekleme olasılığı daha düşük. Bu turda tam tersi oldu — FGF21 kaynakları merkezî hipotalamus anlatısına **karşı** çıktı. Kuralın değeri burada ortaya çıkıyor: iyi tasarlanmış bir keşif kuralı, sadece mevcut inancı pekiştirmekle kalmaz, onu yanlışlayan kanıtı da getirir.

## 6. VA44 → VA177 zinciri

VA44–VA176 → **VA177: eşik ≥8'e indirildi; FGF21 4→9 kaynağa çıkarıldı; iki çalışmanın hipotalamus-reddeden bulgusu PARTIAL_MEASUREMENT ile kaydedildi; 987 kenar/502 düğüm; matris v113**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va177_fgf21_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
