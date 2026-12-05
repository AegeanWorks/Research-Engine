# VA211 — CB1 kaynakça çeşitlendi (3. tur); matris v147

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; ürik asit ile CB1 aynı makalede buluşuyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:CB1` 14 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **42559446** | Derleme | Monoasilgliserol (MAG), **CB1/CB2/GPR119** ile etkileşiyor; dokuzel metabolik roller: besin emilimi, iştah, obezite, glukoz/lipid |
| **42243316** | **İnsan UK Biobank + fare + omik** | **Hiperürisemi**, CNR1 aracılı iltihapla akut pankreatiti ağırlaştırıyor |
| **42589284** | Derleme | Endokannabinoid immünomodülasyonda **terapötik paradoks**: anti-enflamatuar etkiler geçici immünosupresyona bağlı |

Sonuç: farklı kaynak sayısı **14 → 17**; 4 kenar eklendi.

## 2. Köprü ve paradoks

42243316 tek bir kaynakla hem CB1 hem **ürik_asit** düğümüne kenar yazdı — VA196 (AMPK) ve VA206 (iştah) gibi, yerel seçilen hedefin küresel etkisi. Ürik asit–CB1 bağlantısı, grafiğin iki ayrı kolunu birbirine bağlıyor.

42589284 ise CB1'nin "iyi" mi "kötü" mü olduğunu tek boyutlu kılmıyor: anti-enflamatuar etki ile immünosupresyon aynı mekanizmanın iki yüzü. `PARTIAL_MEASUREMENT` olarak kaydedildi.

## 3. Dürüst kısıt

- 42243316 ilaç/iltihap mekanizması; §A.4 tedavi önerisi değil.
- 42559446 ve 42589284 derleme.
- Fruktoz yüklemesi yok; şeker–CB1 bağlantısı MAG üzerinden dolaylı.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v147

| Ölçü | VA210 | VA211 |
|---|---|---|
| Kenar | 1126 | **1130** (+4) |
| Düğüm | 612 | **615** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 87740.1 > iştah 39506.0 > hipotalamus 34496.8 > leptin 25567.7 > POMC-AgRP 17467.9 > inflamasyon 14847.4.

## 5. AIKit iç-işleyiş bulgusu

44 uygulamanın ardından, kaynak eklemenin iki düğüm arasında **yeni bir köprü** yaratabileceği bir kez daha görüldü. Kural tek bir düğümü hedefliyor (en düşük kaynaklı) ama eklenen kayıt komşu düğümlere de yazıyor; graf bütünü, yerel işlemlerin küresel birikimi. Bu, "düğüm başına rapor"un neden yetersiz olduğunu gösteriyor.

## 6. VA44 → VA211 zinciri

VA44–VA210 → **VA211: CB1 14→17 kaynağa çıkarıldı (MAG dokuzel rolleri, ürik asit–CNR1 köprüsü, terapötik paradoks PARTIAL); 1130 kenar/615 düğüm; matris v147**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va211_cb1_kaynak3.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
