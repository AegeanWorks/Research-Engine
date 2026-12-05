# VA416 — poliyol_yolu kaynakça çeşitlendi (104. tur); matris v351

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-7 alt-ajan raporu yeniden doğrulandı; mikropsuz sorbitol ve inhibitör null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA414-kanonik-v339.csv'den sıfırdan hesaplandı. 47-kaynak katmanında **poliyol_yolu** vardı (son doğrudan VA400, 46→47). K13: scratch/k13-va416.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41150823** (2025, Sci Signal) | Mikrobiyomsuz zebra balığı | Bağırsak sorbitolü karaciğerde F1P'ye dönüp steatoz yaptı; inhibisyon korudu. |
| **40003995** (2025, IJMS) | Schwann hücresi | Epalrestat galaktitolü **baskılamadı** ama ROS/ER stresini azalttı. |
| **40487600** (2025, World J Diabetes) | STZfare, aukubin | AR aracılı mikroglia glikolizi/iltihabı düzeldi. |

Sonuç: farklı kaynak **47 → 50**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd8260a6dffe3xGoY5776tUe3i) EPMC core taraması; üç PMID yeniden doğrulandı. Tümör/SORD yineleme/düşük katkı/böcek adaylar elendi.

## 4. Kopru ve sınırlar
41150823 **endojen_fruktoz_yolu/fruktoz/KHK/DNL** köprüleri; 40487600 **iltihap** köprüsü; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (mikrop koruması ve epalrestat null'u), Ö3 TUTTU, Ö4 TUTTU (balık/hücre/fare).

## 6. Dürüst kısıt
İnhibitörler ve mikrobiyom manipülasyonu deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v351
| Ölçü | VA414 | VA416 |
|---|---|---|
| Kenar | 3212 | **3226** (+14) |
| Düğüm | 1224 | **1227** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
248 uygulamanın ardından rule 7, poliyol_yolu'yu 'diyabetik komplikasyon enzimi' anlatısından çıkarıyor: bağırsak sorbitolü mikroplar olmadan karaciğeri yağlandırıyor, epalrestat galaktitolü düşürmeden koruyor ve aukubin mikroglia enerji/iltihabını AR üzerinden düzenliyor.

## 9. VA44 → VA416 zinciri
VA44–VA414 → **VA416: poliyol_yolu 47→50 kaynağa çıkarıldı; 3226 kenar/1227 düğüm; matris v351**; 47-kaynak katmanında yalnızca hipokampus kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va416_poliyol_yolu_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
