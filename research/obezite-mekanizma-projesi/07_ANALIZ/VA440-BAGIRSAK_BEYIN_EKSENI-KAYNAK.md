# VA440 — bagirsak_beyin_ekseni kaynakça çeşitlendi (129. tur); matris v376

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-11 alt-ajan raporu yeniden doğrulandı; vagal null'lar ve karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA439-kanonik-v364.csv'den sıfırdan hesaplandı. 52-kaynak katmanında **bagirsak_beyin_ekseni** vardı (son doğrudan VA420, 48→52). K13: scratch/k13-va440.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34626852 (2021, Mol Metab)** | Vagal FFAR3 KO | Propionat anoreksiyası kayboldu. |
| **34043943 (2021, Cell Metab)** | GLP1R/GPR65 vagal afferentler | Yeme ve glukoz ayrı devreler; GPR65 yemede **etkisiz**. |
| **39509517 (2024, Science)** | Karaciğer vagal afferent | Vagotomi HFD yemesini geri döndürdü. |

Sonuç: farklı kaynak **52 → 55**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7e9c520ffebCbBvrl7zZ06bW) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/tercih/stres adaylar elendi.

## 4. Kopru ve sınırlar
Üç **iştah** köprüsü, bir **leptin** kısmi köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (FFAR3/GPR65 null'ları), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Kemogenetik ve vagotomi deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA439 | VA440 |
|---|---|---|
| Kenar | 3545 | **3559** (+14) |
| Düğüm | 1299 | **1302** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
273 uygulamanın ardından rule 7, bağırsak-beyin eksenini 'tek tokluk hattı' anlatısından çıkarıyor: mikrobiyal metabolit reseptörü şart, farklı vagal lifler yeme ve glukozu ayırıyor ve karaciğer saati yeme davranışını vagus üzerinden yönetiyor.

## 9. VA44 → VA440 zinciri
VA44–VA439 → **VA440: bagirsak_beyin_ekseni 52→55 kaynağa çıkarıldı; 52-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va440_bagirsak_beyin_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
