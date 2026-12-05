# VA183 — NG2-glia kaynakça çeşitlendi; matris v119

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; denetim her tur yeniden çalıştırılır, "tükendi" varsayılmaz.

## 1. Denetim

VA182'deki düzeltmenin ardından kural bu turda yeniden çalıştırıldı: hâlâ 7 kaynaklı düğümler vardı. Hedef `mek:NG2_glia` (8 kenar, **7 farklı kaynak** — biri preprint `PPR:PPR911489`). Dört kaynak EPMC core abstract ile doğrulandı:

| PMID | Tür | Bulgular |
|---|---|---|
| **42742406** | Derleme | NG2-glia'nın CNS hasarında **zamansal ikiliği**: erken patolojik, geç onarıcı rol |
| **41801572** | Derleme | NG2-glia = OPC; nörovasküler bütünlük, BBB stabilitesi, astrosit/mikroglia/perisit etkileşimi |
| **42475563** | Fare | OPC'lerde glukokortikoid reseptörü; hipokampus ağ plastisitesi ve stres davranışı |
| **41881962** | Fare 5xFAD | OPC kaynaklı **BMP4**, mikroglial nöroprotektif programı sürüyor, amiloid birikimini azaltıyor |

Sonuç: farklı kaynak sayısı **7 → 11**; 5 kenar eklendi.

## 2. Kapsam sınırı

Dört yeni kaynağın **hiçbiri fruktoz veya metabolik yük test etmiyor** — NG2/OPC biyolojisini taşıyorlar. 42742406'nın zaman boyutu ve 41801572'nin BBB/vasküler bağlantısı değerli olsa da, bunlar projenin fruktoz–beyin iddiasına **dolaylı** destek. Ayrıca düğümün mevcut kaynaklarından biri preprint; 11 kaynağın 10'u hakemli.

## 3. Graf ve matris v119

| Ölçü | VA182 | VA183 |
|---|---|---|
| Kenar | 1014 | **1019** (+5) |
| Düğüm | 523 | **527** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 66140.9 > iştah 30231.8 > hipotalamus 23946.7 > leptin 20751.9 > POMC-AgRP 14926.8 > inflamasyon 11744.3. Hipotalamus eski zirvesine çıktı (VA182'de 22553 → 23947).

## 4. Dürüst kısıt

- 42742406 ve 41801572 derleme; 42475563 ve 41881962 fare.
- 41881962 Alzheimer modeli; metabolik sendrom değil.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

VA182'de öğrenilen ders bu turda uygulandı: kural yeniden çalıştırıldı ve gerçekten yeni hedefler bulundu. Ama bir risk büyüyor: düşük kaynaklı düğümlerin kaynaklarını artırmak, giderek **merkezî iddiadan uzak biyoloji** eklemek anlamına geliyor. NG2-glia kaynakları hücre biyolojisi ve hasar onarımı; fruktozla ilgileri dolaylı. Kural hâlâ doğru soruyu soruyor ama cevapların değeri azalıyor — bu bir **getirinin azalması** (diminishing returns) sinyali, durmak için değil, farklı bir kural ailesi açmak için bir neden.

## 6. VA44 → VA183 zinciri

VA44–VA182 → **VA183: NG2-glia 7→11 kaynağa çıkarıldı (zamansal hasar ikiliği + OPC nörovasküler/BMP4 biyolojisi); 1019 kenar/527 düğüm; matris v119**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va183_ng2_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
