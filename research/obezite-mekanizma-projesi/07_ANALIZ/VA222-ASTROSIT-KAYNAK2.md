# VA222 — Astrosit kaynakça çeşitlendi (2. tur); matris v158

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; HFD ile bozulan astrosit adaptasyonu diyetle geri dönüyor.

## 1. Denetim

Denetim sıfırdan çalıştırıldı; `mek:astrosit` 16 kaynaklı en düşük gruptaydı. EPMC tek kayıt HTTPS GET (503 sonrası) ile doğrulama, üç yeni kaynak:

| PMID | Tür | Bulgular |
|---|---|---|
| **40710585** | Fare | 12 hafta HFD + 4 hafta standart diyet; ventral hipokampal astrosit glutamaterjik maladaptasyonu ve depresif davranış **geri dönüyor** |
| **41044791** | Sıçan T2DM | Elektroakupunktur astrosit polarizasyonunu Wnt/β-katenin yoluyla modüle ediyor, hipokampal enerji |
| **43037139** | Fare | Merkezi amigdala astrosit kemogenetiği; **diyet ve cinsiyet** bing-yeme davranışını etkiliyor |

Sonuç: farklı kaynak sayısı **16 → 19**; 5 kenar eklendi.

## 2. Geri dönüşüm ve bağlam

40710585, astrosit maladaptasyonunun **geri dönüşümlü** olduğunu gösteriyor — 12 hafta HFD sonrası 4 hafta normal diyet davranışı ve astrosit fonksiyonunu düzeltiyor. `TEMPORAL_CONTEXT` kenarı eklendi. Bu, serinin geri dönüşümlülük bulgularını (VA207 gliosis, VA215 hipokampus) astrosit kolunda tamamlıyor.

43037139 ise etkinin **diyet ve cinsiyete** bağlı olduğunu gösteriyor → `PARTIAL_MEASUREMENT`. Yani aynı astrosit manipülasyonu farklı bağlamda farklı sonuç veriyor.

## 3. Dürüst kısıt

- 40710585 ve 43037139 fare; 41044791 sıçan.
- Elektroakupunktur ve kemogenetik müdahaleler; §A.4 tedavi önerisi değil, mekanizma kanıtı.
- §A.4 korundu; ledger'a yazılmadı.

## 4. Graf ve matris v158

| Ölçü | VA221 | VA222 |
|---|---|---|
| Kenar | 1175 | **1180** (+5) |
| Düğüm | 645 | **648** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 98425.4 > iştah 43169.5 > hipotalamus 37238.2 > leptin 27038.7 > POMC-AgRP 18473.3 > inflamasyon 16140.2.

## 5. AIKit iç-işleyiş bulgusu

55 uygulamanın ardından, astrosit düğümü üç turda üç farklı katman kazandı: ilk turda hipotalamik glukoz/insülin mekanizmaları (VA173), ikinci turda NAD⁺–CD38 iltihap ve periferik sempatik kontrol (VA201), bu turda **geri dönüşümlülük ve bağlam bağımlılığı**. Bir düğümün anlamı, eklenen kayıtların tipiyle katman katman oluşuyor; "N kaynak" ifadesi bu yapıyı gizliyor.

## 6. VA44 → VA222 zinciri

VA44–VA221 → **VA222: astrosit 16→19 kaynağa çıkarıldı (HFD geri dönüşümü, Wnt polarizasyon, diyet/cinsiyet CeA); 1180 kenar/648 düğüm; matris v158**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va222_astrosit_kaynak2.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
