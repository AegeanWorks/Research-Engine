# VA398 — NG2_glia kaynakça çeşitlendi (87. tur); matris v334

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporu yeniden doğrulandı; iki karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA397-kanonik-v322.csv'den sıfırdan hesaplandı. 44-kaynak katmanında **NG2_glia** vardı (son doğrudan VA379, 41→44). K13: scratch/k13-va398.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42636022** (2026, FASEB J) | TBI fare + irisin | OPC ferroptosis'i baskılandı, AMPK aktif; Compound C korumayı bozdu. |
| **42381008** (2026, J Transl Med) | ICH, CTSS inhibisyonu | OPC farklılaşması/miyelin onarımı **kötüleşti**. |
| **40747870** (2025, Glia) | Yaşlı fare OPC izleme | Olgun OL verimi **azaldı**. |

Sonuç: farklı kaynak **44 → 47**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd85ebfacffeitbxECIdWIDjOy) EPMC core taraması; üç PMID EXT_ID ile yeniden doğrulandı. Derlemeler ve yedek adaylar elendi.

## 4. Kopru ve sınırlar
**AMPK** köprüsü 42636022; **mikroglia** köprüsü 42381008; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (CTSS/yaşlanma karşı-yönleri), Ö3 TUTTU, Ö4 TUTTU (fare TBI/ICH/yaşlanma).

## 6. Dürüst kısıt
İrisin/CTSS inhibitörü deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v334
| Ölçü | VA397 | VA398 |
|---|---|---|
| Kenar | 2981 | **2994** (+13) |
| Düğüm | 1173 | **1176** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
231 uygulamanın ardından rule 7, NG2_glia'yı 'her onarım müdahalesi faydalı' varsayımından çıkarıyor: AMPK aracılı irisin koruma sağlıyor, CTSS bloke etmek onarımı bozuyor ve yaşlanma OPC verimini düşürüyor.

## 9. VA44 → VA398 zinciri
VA44–VA397 → **VA398: NG2_glia 44→47 kaynağa çıkarıldı; 2994 kenar/1176 düğüm; matris v334**; 44-kaynak katmanında 3 düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va398_ng2_glia_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
