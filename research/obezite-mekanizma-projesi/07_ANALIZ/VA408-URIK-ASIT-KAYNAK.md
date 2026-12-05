# VA408 — ürik_asit kaynakça çeşitlendi (97. tur); matris v344

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-5 alt-ajan raporu yeniden doğrulandı; idrar atılımı karşı-yön, sUA null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA407-kanonik-v332.csv'den sıfırdan hesaplandı. 46-kaynak katmanında **ürik_asit** vardı (son doğrudan VA394, 43→46). K13: scratch/k13-va410.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42934487** (2026, J Diabetes Res) | 7051 T2DM | Yüksek SUA **ve** idrar UA atılımı birlikte obezite/MetS (karşı-yön). |
| **41298520** (2025, Sci Rep) | Obez çocuklar NAFLD | sUA/Cr ilişkili **AMA** sUA'nın kendisiyle ilişki YOK. |
| **42798760** (2026, Cureus) | 212 gebelik kohortu | 1. trimester SUA sonraki GDM'yi öngördü. |

Sonuç: farklı kaynak **46 → 49**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd8385dc7fferXbfRE4DVsBHqO) EPMC core taraması; üç PMID yeniden doğrulandı. Grafikteki ve abstractsız/derleme adaylar elendi.

## 4. Kopru ve sınırlar
41298520 **iltihap** köprüsü (pro-inflamatuar/pro-oksidatif UA çerçevesi); merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (idrar atılımı karşı-yönü, sUA null'u), Ö3 TUTTU, Ö4 TUTTU (insan kohortları).

## 6. Dürüst kısıt
Kesitsel/prospektif kohortlar nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris v344
| Ölçü | VA407 | VA408 |
|---|---|---|
| Kenar | 3120 | **3129** (+9) |
| Düğüm | 1203 | **1206** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
241 uygulamanın ardından rule 7, ürik_asit'i 'serum yüksekliği = risk' anlatısından çıkarıyor: idrar atılımı da riskle ilişkili, serum urat tek başına çocuk NAFLD'sini öngörmüyor ve erken gebelik uratı sonraki diyabeti işaretliyor.

## 9. VA44 → VA408 zinciri
VA44–VA407 → **VA408: ürik_asit 46→49 kaynağa çıkarıldı; 3129 kenar/1206 düğüm; matris v344**; 46-kaynak katmanında 2 düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va408_urik_asit_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
