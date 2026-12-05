# VA409 — hipotalamik_gliosis kaynakça çeşitlendi (98. tur); matris v345

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-5 alt-ajan raporu yeniden doğrulandı; bölge farkı ve zayıf fenotip null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA408-kanonik-v333.csv'den sıfırdan hesaplandı. 46-kaynak katmanında **hipotalamik_gliosis** vardı (son doğrudan VA393, 43→46). K13: scratch/k13-va409.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **23047490** (2013, J Comp Neurol) | Obez fare GFAP haritası | MPO/PVH/DMH yüksek, VMH/LHA düşük; damar ilişkili. |
| **37534400** (2023, J Neuroendocrinol) | Gluten+HFD | ARC'de Iba1+ ve GFAP+ arttı, CRP yükseldi. |
| **27080240** (2016, Mol Brain) | Zayıf Gnasxl KO | Gfap/α-tanycit **azaldı**, gliosis yok (karşı-yön). |

Sonuç: farklı kaynak **46 → 49**; 21 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd838b0a4ffeAVtzwrlgdWC7ct) EPMC core taraması; üç PMID yeniden doğrulandı. Geri çekilen/derleme/önbaskı adaylar elendi.

## 4. Kopru ve sınırlar
Hipotalamus, iltihap, BBB, astrosit, mikroglia, tanycit ve CVO köprüleri; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (bölge farkı ve zayıf null), Ö3 TUTTU, Ö4 TUTTU (fare hipotalamusu).

## 6. Dürüst kısıt
Diyet/genetik modeller deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v345
| Ölçü | VA408 | VA409 |
|---|---|---|
| Kenar | 3129 | **3150** (+21) |
| Düğüm | 1206 | **1209** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
242 uygulamanın ardından rule 7, gliosis'u 'obezitede her bölgede artar' anlatısından çıkarıyor: bölge seçici GFAP, glutenle artan ARC gliyozu ve zayıf hiper-metabolik farelerde azalan Gfap/α-tanycit aynı düğümde farklı katmanlar olarak duruyor.

## 9. VA44 → VA409 zinciri
VA44–VA408 → **VA409: hipotalamik_gliosis 46→49 kaynağa çıkarıldı; 3150 kenar/1209 düğüm; matris v345**; 46-kaynak katmanında yalnızca GLUT5 kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va409_hipotalamik_gliosis_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
