# VA466 — KHK kaynakça çeşitlendi (155. tur); matris v402

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-15 alt-ajan raporu yeniden doğrulandı; KO koruması ve tümör karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA465-kanonik-v390.csv'den sıfırdan hesaplandı. KHK katmanındaydı (son köprü VA450). K13: scratch/k13-va466.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **29870677 (2018, Am J Physiol)** |KHK KO + izotop |KO steatozdan korundu. |
| **16372272 (2006, Proteomics)** |Böbrek tümörü |KHK tümörde **azaldı**. |
| **32386219 (2020, J Nutr)** |Bağırsak organoid |DNL hem GLUT5 hem KHK'e bağlı. |

Sonuç: farklı kaynak **57 → 60**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7a5d279ffeD8DKhi0xnanUXD) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/korelasyonel adaylar elendi.

## 4. Kopru ve sınırlar
Üç **fruktoz**, iki **DNL**, bir **GLUT5** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Genetik KO ve diyet deneyseldir, öneri değil; izotop izlemesi merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA465 | VA466 |
|---|---|---|
| Kenar | 3912 | **3928** (+16) |
| Düğüm | 1377 | **1380** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
299 uygulamanın ardından rule 7, KHK'i 'fruktozun zorunlu ilk adımı' anlatısından çıkarıyor: KO alternatif heksokinaz yoluyla korunuyor, böbrek tümöründe enzim azalıyor ve bağırsak lipogenezi taşıyıcı ile enzimi birlikte gerektiriyor.

## 9. VA44 → VA466 zinciri
VA44–VA465 → **VA466: KHK kaynağa çıkarıldı; 57-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va466_khk_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
