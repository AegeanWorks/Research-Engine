# VA552 — GLUT5 kaynakça çeşitlendi (240. tur); matris v488

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-30 alt-ajan raporu yeniden doğrulandı; bağırsak/karaciğer karşı-yönü ve doz null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA551-kanonik-v476.csv'den sıfırdan hesaplandı. GLUT5 74-kaynak katmanındaydı. K13: scratch/k13-va552.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **29263303 (2017, JCI Insight)** | Bağırsak ChREBP KO | GLUT5 düştü, zayıflama. |
| **35813468 (2022, Int J Biol Sci)** | IL-6/STAT3 | GLUT5 KD fruktoz alımını bitirdi. |
| **30670104 (2019, Br J Nutr)** | Hesperidin | İnsan GLUT5 kısmen baskılandı. |

Sonuç: farklı kaynak **74 → 77**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6cd32abffeEddhYLLpZiMuRZ) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz**, bir **DNL** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/hücre/insan).

## 6. Dürüst kısıt
KO ve flavonoid deneyseldir, öneri değil; oosit ifadesi insan bağırsak dokusu değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA551 | VA552 |
|---|---|---|
| Kenar | 5064 | **5074** (+10) |
| Düğüm | 1635 | **1638** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
386 uygulamanın ardından rule 7, GLUT5'i 'fruktoz emilim kapısı' anlatısından çıkarıyor: bağırsak ChREBP kaybı toleransı bozarken karaciğer kaybı koruyor, iltihap tümörde taşıyıcıyı açıyor ve bir flavonoid insan GLUT5'ini kısmen baskılıyor.

## 9. VA44 → VA552 zinciri
VA44–VA551 → **VA552: GLUT5 kaynağa çıkarıldı; 74-kaynak katmanında 6 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va552.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
