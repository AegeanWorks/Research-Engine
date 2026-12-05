# VA460 — astrosit kaynakça çeşitlendi (149. tur); matris v396

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-14 alt-ajan raporu yeniden doğrulandı; kurtarıcı karşı-yön ve Lamin B1 null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA459-kanonik-v384.csv'den sıfırdan hesaplandı. 56-kaynak katmanında **astrosit** vardı (son köprü VA454, 55→56). K13: scratch/k13-va460.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40235166 (2025, J Neuroendocrinol)** | GnRH astrosit yakınlığı | HFD pubertayı öne çekti, yakınlık arttı. |
| **40624006 (2025, Nat Commun)** | Striatum astrosit | Yeme bozukluğunu geri döndürdü. |
| **42726406 (2026, Neurochem Res)** | STZ senesans | Belirteçler arttı, Lamin B1 aynı. |

Sonuç: farklı kaynak **60 → 63**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7b5132effe0ieTat8TkSh0Cw) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/mikroglia/derleme adaylar elendi.

## 4. Kopru ve sınırlar
İki **hipotalamus/gliosis**, bir **iştah**, bir **iltihap** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (kurtarıcı karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan hücre).

## 6. Dürüst kısıt
Genetik/kemogenetik deneyseldir, öneri değil; hücre kültürü merkezi iştah iddiası değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA459 | VA460 |
|---|---|---|
| Kenar | 3822 | **3836** (+14) |
| Düğüm | 1359 | **1362** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
293 uygulamanın ardından rule 7, astrosit'i 'hipotalamik hasar hücresi' anlatısından çıkarıyor: aynı hücre GnRH devresini yeniden şekillendiriyor, striatumda hasarı geri döndürüyor ve kültürde senesans gösterip Lamin B1'i sabit tutuyor.

## 9. VA44 → VA460 zinciri
VA44–VA459 → **VA460: astrosit 60→63 kaynağa çıkarıldı; 56-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va460_astrosit_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
