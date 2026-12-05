# VA401 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (90. tur); matris v337

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporu yeniden doğrulandı; fruktoz-ağırlıklı beyin MRS bulunmadığı açıkça kaydedildi.

## 1. Denetim ve hedef seçimi
Denetim VA400-kanonik-v325.csv'den sıfırdan hesaplandı. 45-kaynak katmanında **MRS_BRAIN_FRUCTOZ** vardı (son doğrudan VA385, 42→45). K13: scratch/k13-va401.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41633023** (2026, RCT) | Keton ester + FDG-PET/MRS | Beyin glukozu %17 **azaldı**, BHB üç kat arttı; AUD-kontrol farkı yok. |
| **42689174** (2026, Imaging Neurosci) | HP 13C piruvat, 40 kişi | PDH akışı eksitatör nöron dağılımıyla ilişkili. |
| **41731302** (2026, Magn Reson Med) | 7T deuteriyum MRSI | Mutlak laktat/Glx kantitasyonu, glioblastoma. |

Sonuç: farklı kaynak **45 → 48**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd8531c6dffedEogqrqgwooNGJ) EPMC core taraması; üç PMID yeniden doğrulandı. 37465695 yalnızca fare karaciğeri fruktoz DMI; derlemeler elendi.

## 4. Kopru ve sınırlar
Üç kaynak da **beyin-metabolizma görüntüleme** köprüsü; fruktoz-ağırlıklı beyin MRS birincili yok, beşli açık (K12e).

## 5. K13 sonucu
Ö1 TUTTU (insan MRS/PET), Ö2 TUTTU (AUD-kontrol null'u), Ö3 TUTTU (hipotalamik fruktoz yok), Ö4 TUTTU (insan beyin).

## 6. Dürüst kısıt
Keton ester deneyseldir, öneri değil; bu tur fruktoz ölçmedi, düğüm dolaylı kalıyor. Ledger'a yazılmadı.

## 7. Graf ve matris v337
| Ölçü | VA400 | VA401 |
|---|---|---|
| Kenar | 3020 | **3030** (+10) |
| Düğüm | 1182 | **1185** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
234 uygulamanın ardından rule 7, bu düğümün fruktoz-ağırlıklı birincil eksikliğini açıkça kaydediyor: insan keton/glukoz MRS, PDH akışı ve 7T deuteriyum görüntüleme yöntem sınırlarıyla ekleniyor; beşli açık korunuyor.

## 9. VA44 → VA401 zinciri
VA44–VA400 → **VA401: MRS_BRAIN_FRUCTOZ 45→48 kaynağa çıkarıldı; 3030 kenar/1185 düğüm; matris v337**; 45-kaynak katmanında bir düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va401_mrs_beyin_fruktoz_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
