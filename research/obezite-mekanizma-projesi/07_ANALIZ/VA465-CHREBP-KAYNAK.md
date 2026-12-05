# VA465 — ChREBP kaynakça çeşitlendi (154. tur); matris v401

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-15 alt-ajan raporu yeniden doğrulandı; kilo/seramid null'u ve koruyucu karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA464-kanonik-v389.csv'den sıfırdan hesaplandı. ChREBP katmanındaydı (son doğrudan VA449). K13: scratch/k13-va465.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35124887 (2022, Mol Nutr Food Res)**** |Fruktozlu HFD sıçan |Yağ karaciğer, kilo **aynı**. |
| **36447485 (2022, J Clin Biochem Nutr)** |ChREBP KO |Şeker obezitesi önlendi. |
| **35785250 (2022, Anim Nutr)** |Keçi meme bezi |AMPK-ChREBP DNL, C16 **azaldı**. |

Sonuç: farklı kaynak **57 → 60**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7a5ff19ffeOk4JDd7cqe8xhq) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/in-siliko/derleme adaylar elendi.

## 4. Kopru ve sınırlar
Üç **DNL**, iki **fruktoz**, bir **AMPK** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare/keçi).

## 6. Dürüst kısıt
Diyet/genetik müdahaleler deneyseldir, öneri değil; hayvan DNL ölçümü merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA464 | VA465 |
|---|---|---|
| Kenar | 3896 | **3912** (+16) |
| Düğüm | 1374 | **1377** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
298 uygulamanın ardından rule 7, ChREBP'i 'şekeri karaciğer yağına çeviren anahtar' anlatısından çıkarıyor: fruktoz yağ yapıp kiloyu değiştirmiyor, ChREBP kaybı bağırsak şeker emilimini köreltip obeziteyi önlüyor ve meme bezinde AMPK ile yağ asidi üretiyor.

## 9. VA44 → VA465 zinciri
VA44–VA464 → **VA465: ChREBP kaynağa çıkarıldı; 57-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va465_chrebp_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
