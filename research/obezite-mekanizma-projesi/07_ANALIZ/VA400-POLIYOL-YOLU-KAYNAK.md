# VA400 — poliyol_yolu kaynakça çeşitlendi (89. tur); matris v336

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporu yeniden doğrulandı; üç karşı-yön/null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA399-kanonik-v324.csv'den sıfırdan hesaplandı. 44-kaynak katmanında **poliyol_yolu** kaldı (son doğrudan VA382, 41→44). K13: scratch/k13-va400.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39710324** (2025, J Biol Chem) | Isı stresi, Nrf2/Akr1b3 | Endojen fruktoz arttı, Nrf2 inhibisyonu hasarı **azalttı**. |
| **42346335** (2026, Metabolites) | Diyabetik sıçan böbrek, 4/8 hafta | Poliyol yolu erken aktif, sonra **azaldı**. |
| **38373627** (2024, Chem Biol Interact) | AR KO fare | Sorbitol azaldı AMA yağ bezi iltihabı **arttı**. |

Sonuç: farklı kaynak **44 → 47**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd8535817ffe0Skj3K1pAeQCn7) EPMC core taraması; üç PMID yeniden doğrulandı. Karışım/ilaç çıktısı/kalıtsal/tümör/tanı adayları elendi.

## 4. Kopru ve sınırlar
**endojen_fruktoz_yolu** ve **KHK** köprüsü 39710324; **DNL/lipid** 42346335; **iltihap** 38373627; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (üç karşı-yön), Ö3 TUTTU, Ö4 TUTTU (böbrek/lens).

## 6. Dürüst kısıt
Hayvan/hücre modelleri; inhibitörler deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v336
| Ölçü | VA399 | VA400 |
|---|---|---|
| Kenar | 3006 | **3020** (+14) |
| Düğüm | 1179 | **1182** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
233 uygulamanın ardından rule 7, poliyol_yolu'yu 'kalıcı diyabetik hasar yolu' anlatısından çıkarıyor: ısı stresi endojen fruktoz üretiyor, diyabetik sinyal zamanla sönüyor ve AR kaybı sorbitolü azaltırken iltihap getiriyor.

## 9. VA44 → VA400 zinciri
VA44–VA399 → **VA400: poliyol_yolu 44→47 kaynağa çıkarıldı; 3020 kenar/1182 düğüm; matris v336**; 44-kaynak katmanı artık boş.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va400_poliyol_yolu_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
