# VA420 — bagirsak_beyin_ekseni kaynakça çeşitlendi (109. tur); matris v356

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-8 alt-ajan raporu yeniden doğrulandı; vagus/GLP-1 null'u ve çift-yönlü PPG etkisi ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA419-kanonik-v344.csv'den sıfırdan hesaplandı. 48-kaynak katmanında **bagirsak_beyin_ekseni** kaldı (son doğrudan VA404, 46→48). K13: scratch/k13-va420.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41508004 (2026, Chinese Medicine)** | Sıçan vagal-GLP-1-ARC | NTS GLP-1 azaldı, aktivasyon iştahı bastırdı; blokaj kısmi. |
| **32776827 (2020, Am J Physiol Endocrinol Metab)** | Bağırsak NAPE-PLD KO | Hiperfaji **AMA** vagus/portal GLP-1 değişmedi. |
| **41786245 (2026, Mol Metab)** | Beyin sapı PPG nöronları | Ablasyon kilo artırdı, aktivasyon kalıcı zayıflattı. |

Sonuç: farklı kaynak **48 → 51**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd815faf6ffeLZ4CZN6q3IyiPH) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/protokol/derleme adaylar elendi.

## 4. Kopru ve sınırlar
Üç **iştah** köprüsü, bir **POMC-AgRP** kısmi köprüsü; leptin/BBB/CVO ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (vagus/GLP-1 null'u, karşı-yön), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare).

## 6. Dürüst kısıt
Elektroakupunktur ve kemogenetik müdahaleler deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA419 | VA420 |
|---|---|---|
| Kenar | 3279 | **3290** (+11) |
| Düğüm | 1239 | **1242** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
253 uygulamanın ardından rule 7, bağırsak-beyin eksenini 'tek yönlü tokluk sinyali' anlatısından çıkarıyor: blokaj yalnızca kısmen geri döndürüyor, bağırsak enzimi vagus olmadan merkezi etki yapıyor ve aynı nöron popülasyonu iki yönde kiloyu değiştiriyor.

## 9. VA44 → VA420 zinciri
VA44–VA419 → **VA420: bagirsak_beyin_ekseni 48→51 kaynağa çıkarıldı; 48-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va420_bagirsak_beyin_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
