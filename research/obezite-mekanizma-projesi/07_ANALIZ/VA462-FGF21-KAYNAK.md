# VA462 — FGF21 kaynakça çeşitlendi (151. tur); matris v398

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-15 alt-ajan raporu yeniden doğrulandı; geri dönüşlülük ve sigara null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA461-kanonik-v386.csv'den sıfırdan hesaplandı. FGF21 katmanındaydı (son doğrudan VA445). K13: scratch/k13-va462.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41384608 (2026, Endocr Connect)** | Alkol bırakma | İçkiye bırakınca FGF21 düştü; sigara etkisiz. |
| **41466216 (2025, Mol Med)** | Tagatoz/fruktoz yavrular | FGF21 plazma ve karaciğerde arttı. |
| **41975319 (2026, BMC Gastroenterol)** | GCKR + FGF21, MASLD | FGF21 ağırlıkla birlikte arttı. |

Sonuç: farklı kaynak **56 → 59**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7a6be46ffeVX4kgP1SSjweyD) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/derleme adaylar elendi.

## 4. Kopru ve sınırlar
Üç **DNL**, iki **fruktoz**, bir **endojen_fruktoz_yolu** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan).

## 6. Dürüst kısıt
Alkol/tatlandırıcı müdahaleleri deneyseldir, öneri değil; plazma FGF21 merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA461 | VA462 |
|---|---|---|
| Kenar | 3853 | **3867** (+14) |
| Düğüm | 1365 | **1368** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
295 uygulamanın ardından rule 7, FGF21'i 'sabit koruyucu hepatokin' anlatısından çıkarıyor: alkol bırakınca düşüyor, fruktoz kökenli yavrularda koruyucu etkisi kayboluyor ve hastalık ağırlığıyla birlikte yükseliyor.

## 9. VA44 → VA462 zinciri
VA44–VA461 → **VA462: FGF21 kaynağa çıkarıldı; 56-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va462_fgf21_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
