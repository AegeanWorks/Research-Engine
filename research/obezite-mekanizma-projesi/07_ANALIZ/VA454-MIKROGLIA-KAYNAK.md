# VA454 — mikroglia kaynakça çeşitlendi (143. tur); matris v390

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-13 alt-ajan raporu yeniden doğrulandı; SUCNR1 çift-yönü ve bulk RNA null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA453-kanonik-v378.csv'den sıfırdan hesaplandı. 54-kaynak katmanında **mikroglia** kaldı (son köprü VA441, 52→54). K13: scratch/k13-va454.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **43044588 (2026, Cell Metab)** | Mikroglia SUCNR1 | KO diyet stresine dirençli AMA bazal denge bozuldu. |
| **41519472 (2026, J Lipid Res)** | PPARδ, hipotalamik mikroglia | İnsülin duyarlılığı arttı, kilo **aynı**. |
| **41594751 (2025, Brain Sci)** | HFD bulk RNA-seq | Hipotalamik sinyal geç ve dolaylı. |

Sonuç: farklı kaynak **54 → 57**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7d02fabffeNvyC27knqjIwu1) EPMC core taraması; üç PMID yeniden doğrulandı. Derleme/kaşeksi/hipokampüs ağırlıklı adaylar elendi.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, üç **iltihap**, bir **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan/insan).

## 6. Dürüst kısıt
Genetik KO ve nanopartikül ilaç deneyseldir, öneri değil; bulk RNA sinyali hücre-özgü kanıt değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA453 | VA454 |
|---|---|---|
| Kenar | 3728 | **3744** (+16) |
| Düğüm | 1341 | **1344** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
287 uygulamanın ardından rule 7, mikroglia'yı 'hipotalamik iltihabın zararlı kaynağı' anlatısından çıkarıyor: aynı hücre hem diyet stresini hem bazal enerji dengesini yönetiyor, PPARδ kilo değiştirmeden insülini düzeltiyor ve hipotalamik transkriptom sinyali geç ve dolaylı geliyor.

## 9. VA44 → VA454 zinciri
VA44–VA453 → **VA454: mikroglia 54→57 kaynağa çıkarıldı; 54-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va454_mikroglia_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
