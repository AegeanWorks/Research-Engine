# VA410 — GLUT5 kaynakça çeşitlendi (99. tur); matris v346

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-5 alt-ajan raporu yeniden doğrulandı; doku lokalizasyonu, tümör bağımlılığı ve null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA409-kanonik-v334.csv'den sıfırdan hesaplandı. 46-kaynak katmanında **GLUT5** kaldı (son doğrudan VA392, 43→46). K13: scratch/k13-va408.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38474316** (2024, IJMS) | Sıçan nefron scRNA-seq | S3'te Slc2a5 arttı, fruktoz reabsorpsiyonu. |
| **40410626** (2025, Discov Oncol) | RCC + 2,5-AM | GLUT5 bağımlılığı; inhibitör büyümeyi baskıladı. |
| **39409861** (2024, Animals) | Tavuk böbreği | Şekerler değişti **AMA** GLUT5 değişmedi. |

Sonuç: farklı kaynak **46 → 49**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd838e3ebffecc3iyGW956LyEA) EPMC core taraması; üç PMID yeniden doğrulandı. GLUT5 ölçmeyen/SGLT5-only/derleme adaylar elendi.

## 4. Kopru ve sınırlar
Üç **fruktoz** köprüsü, bir **KHK** köprüsü (tümör kapsamı notlu); merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (GLUT5 null'u, inhibitör karşı-yönü), Ö3 TUTTU, Ö4 TUTTU (böbrek/tümör).

## 6. Dürüst kısıt
Tümör bulgusu merkezi iştah iddiası değil; inhibitör deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v346
| Ölçü | VA409 | VA410 |
|---|---|---|
| Kenar | 3150 | **3162** (+12) |
| Düğüm | 1209 | **1212** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
243 uygulamanın ardından rule 7, GLUT5'i 'fruktoz emilimini belirleyen tek taşıyıcı' anlatısından çıkarıyor: böbrek S3'te artıyor, RCC'de bağımlılık yaratıyor ama tavuk böbreğinde şeker yükü değişirken taşıyıcı sabit kalıyor.

## 9. VA44 → VA410 zinciri
VA44–VA409 → **VA410: GLUT5 46→49 kaynağa çıkarıldı; 3162 kenar/1212 düğüm; matris v346**; 46-kaynak katmanı artık boş.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va410_glut5_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
