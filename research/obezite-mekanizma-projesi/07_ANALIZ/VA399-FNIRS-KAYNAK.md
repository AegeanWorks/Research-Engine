# VA399 — fNIRS kaynakça çeşitlendi (88. tur); matris v335

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporu yeniden doğrulandı; iki null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA398-kanonik-v323.csv'den sıfırdan hesaplandı. 44-kaynak katmanında **fNIRS** vardı (son doğrudan VA381, 41→44). K13: scratch/k13-va399.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **31601073** (2019, J Integr Neurosci) | Obez genç, Stroop-fNIRS | PFC aktivasyonu yaşla **artmadı** (karşı-yön). |
| **36150475** (2022, Physiol Behav) | 34 kişi, egzersiz+fNIRS | İnhibisyon PFC oksijenasyonu ile performans arasında aracı. |
| **42253460** (2026, Transl Sports Med) | 48 kadın, CPET+NIRS | HOMA-IR ile cerebral oksijenasyon **ilişkisiz**. |

Sonuç: farklı kaynak **44 → 47**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd85396a5ffexYUiJCD45xWPmp) EPMC core taraması; üç PMID yeniden doğrulandı. Protokol/derleme/ultrason adaylar elendi.

## 4. Kopru ve sınırlar
İki **iştah**, bir **CBF** ve bir beyin-metabolizma kontrast köprüsü; fNIRS yüzeyel PFC ölçer, hipotalamik iddia yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (yaş-artışı ve HOMA-IR null'ları), Ö3 TUTTU, Ö4 TUTTU (insan PFC).

## 6. Dürüst kısıt
İnsan kortikal spektroskopi; korelasyonel tasarımlar nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v335
| Ölçü | VA398 | VA399 |
|---|---|---|
| Kenar | 2994 | **3006** (+12) |
| Düğüm | 1176 | **1179** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
232 uygulamanın ardından rule 7, fNIRS'i 'obezitede PFC aktivasyonu azalır' anlatısından çıkarıyor: obez gençlerde beklenen olgunlaşma artışı yok, inhibisyon oksijenasyon-performans ilişkisine aracılık ediyor ve insulin direnci cerebral oksijenasyonla ilişkilenmiyor.

## 9. VA44 → VA399 zinciri
VA44–VA398 → **VA399: fNIRS 44→47 kaynağa çıkarıldı; 3006 kenar/1179 düğüm; matris v335**; 44-kaynak katmanında yalnızca poliyol_yolu kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va399_fnirs_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
