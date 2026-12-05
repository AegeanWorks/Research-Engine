# VA414 — fNIRS kaynakça çeşitlendi (103. tur); matris v350

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-6 alt-ajan raporu yeniden doğrulandı; biliş null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA413-kanonik-v338.csv'den sıfırdan hesaplandı. 47-kaynak katmanında **fNIRS** vardı (son doğrudan VA399, 45→47). K13: scratch/k13-va414.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **28043899** (2017, Behav Brain Res) | 31 obez genç, Stroop | PFC hemodinamiği kilo kaybını öngördü. |
| **43075280** (2026, RCT) | Postprandiyal bisiklet | Glukoz düştü, ΔHbO2 arttı **AMA** biliş değişmedi. |
| **33590302** (2021, Brain Struct Funct) | VR gıda nesnesi | Sağ dlPFC kontrol aktivitesi arttı. |

Sonuç: farklı kaynak **47 → 50**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd82d29c6ffei57O8xOA9gVS95) EPMC core taraması; üç PMID yeniden doğrulandı. Derleme/protokol/bağımlılık/ilgisiz adaylar elendi.

## 4. Kopru ve sınırlar
İki **iştah**, bir **fMRI_food_cue**, bir **CBF** köprüsü; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (biliş null'u), Ö3 TUTTU, Ö4 TUTTU (insan PFC).

## 6. Dürüst kısıt
Egzersiz/VR deneyseldir, öneri değil; korelasyonel sonuçlar nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v350
| Ölçü | VA413 | VA414 |
|---|---|---|
| Kenar | 3201 | **3212** (+11) |
| Düğüm | 1221 | **1224** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
247 uygulamanın ardından rule 7, fNIRS'i 'obezitede düşük PFC aktivasyonu' anlatısından çıkarıyor: yüksek PFC yanıtı kilo kaybını öngörüyor, kortikal oksijenasyon glukoz düşüşüyle artıyor ama biliş aynı kalıyor ve gıda nesnesi kontrol gerektiriyor.

## 9. VA44 → VA414 zinciri
VA44–VA413 → **VA414: fNIRS 47→50 kaynağa çıkarıldı; 3212 kenar/1224 düğüm; matris v350**; 47-kaynak katmanında 3 düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va414_fnirs_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
