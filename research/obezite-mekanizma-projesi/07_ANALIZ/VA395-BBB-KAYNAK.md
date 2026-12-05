# VA395 — BBB kaynakça çeşitlendi (84. tur); matris v331

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporu yeniden doğrulandı; hiperglisemi null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA394-kanonik-v319.csv'den sıfırdan hesaplandı. 44-kaynak katmanında **BBB** vardı; hedef BBB (son doğrudan VA372, 40→43). K13: scratch/k13-va395.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **30616618** (2019, Fluids Barriers CNS) | DIO T2DM fare | Hipotalamus/hipokampus geçirgenliği arttı; topiramat ZO-1/claudin-12 ile düzeltti. |
| **30498224** (2018, Sci Rep) | Ins2AKITA fare | Uzun süreli hiperglisemi BBB geçirgenliği/perisit **değiştirmedi**. |
| **36907120** (2023, Mult Scler) | Obez EAE fare | BBB bozulması EAE'yi ağırlaştırdı; iltihap/mikroglia. |

Sonuç: farklı kaynak **44 → 47**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd85fdd6dffeS2MkPYU0WbyuCf) EPMC core taraması; üç PMID EXT_ID ile yeniden doğrulandı. Derlemeler ve grafikteki kayıtlar elendi.

## 4. Kopru ve sınırlar
Hipotalamus/hipokampus/iltihap/mikroglia köprüleri kuruldu; beşli açık korundu (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (hiperglisemi null'u), Ö3 TUTTU, Ö4 TUTTU (fare damar).

## 6. Dürüst kısıt
Hayvan modelleri; topiramat deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v331
| Ölçü | VA394 | VA395 |
|---|---|---|
| Kenar | 2945 | **2959** (+14) |
| Düğüm | 1164 | **1167** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
228 uygulamanın ardından rule 7, BBB'yi 'hiperglisemi her zaman sızdırır' varsayımından çıkarıyor: diyet diyabeti bölgesel sızıntı yapıyor, genetik hiperglisemi tek başına yapmıyor ve obezite bağışıklık aracılı bozulmayla EAE'yi ağırlaştırıyor.

## 9. VA44 → VA395 zinciri
VA44–VA394 → **VA395: BBB 44→47 kaynağa çıkarıldı; 2959 kenar/1167 düğüm; matris v331**; 44-kaynak katmanında 6 düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va395_bbb_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
