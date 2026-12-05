# VA450 — GLUT5 kaynakça çeşitlendi (139. tur); matris v386

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-13 alt-ajan raporu yeniden doğrulandı; karaciğer fruktoz null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA449-kanonik-v374.csv'den sıfırdan hesaplandı. 54-kaynak katmanında **GLUT5** vardı (son doğrudan VA436, 51→54). K13: scratch/k13-va450.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37238651 (2023, Biomolecules)** | HFCS obez fare + KHK KO | GLUT5 arttı, böbrek hasarı KHK'ye bağlı. |
| **35257833 (2022, Cancer Lett)** | Kolorektal kanser | GLUT5-KHK kompleksi fruktozu tümöre çekti. |
| **37304614 (2023, Open Vet J)** | Moringa, sıçan | GLUT5 azaldı AMA karaciğer fruktoz ayrışmadı. |

Sonuç: farklı kaynak **54 → 57**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7d0b0b3ffe5aBdKZal0egUYr) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/SGLT5/biyofizik/derleme adaylar elendi.

## 4. Kopru ve sınırlar
Üç **fruktoz**, iki **KHK** köprüsü; tümör kapsamı merkezi iştah iddiası değildir.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karaciğer null'u), Ö3 TUTTU, Ö4 TUTTU (fare/insan/sıçan).

## 6. Dürüst kısıt
HFCS yüklemesi ve diyet müdahalesi deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA449 | VA450 |
|---|---|---|
| Kenar | 3675 | **3689** (+14) |
| Düğüm | 1329 | **1332** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
283 uygulamanın ardından rule 7, GLUT5'i 'fruktoz emilimini belirleyen taşıyıcı' anlatısından çıkarıyor: obezitede artış hasarın habercisi, tümörde KHK ile kompleks kuruyor ama taşıyıcıyı azaltmak karaciğer fruktozunu net düşürmüyor.

## 9. VA44 → VA450 zinciri
VA44–VA449 → **VA450: GLUT5 54→57 kaynağa çıkarıldı; 54-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va450_glut5_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
