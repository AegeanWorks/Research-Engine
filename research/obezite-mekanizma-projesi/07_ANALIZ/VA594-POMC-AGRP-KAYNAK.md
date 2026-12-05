# VA594 — POMC-AgRP kaynakça çeşitlendi (282. tur); matris v530

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-37 alt-ajan raporu yeniden doğrulandı; AgRP bağımsızlık ve cinsiyet null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA593-kanonik-v518.csv'den sıfırdan hesaplandı. POMC-AgRP 81-kaynak katmanındaydı. K13: scratch/k13-va594.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **43008734 (2026, Curr Biol)** | NTS NPY | AgRP silinince de yeme sürdü. |
| **42828209 (2026, Front Nutr)** | ST36/ST25 | ST36 işe yaradı, ST25 **null**. |
| **42759293 (2026, Neuropeptides)** | Baba aşırı beslenme | Erkekte değişim, dişi **null**. |

Sonuç: farklı kaynak **81 → 84**; 19 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd687f5e5ffetzv3Pobf91DoTp) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/iştah**, iki **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Ablasyon, akupunktur ve diyet deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA593 | VA594 |
|---|---|---|
| Kenar | 5561 | **5580** (+19) |
| Düğüm | 1761 | **1764** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
428 uygulamanın ardından rule 7, POMC-AgRP'yi 'iştahın merkezi devresi' anlatısından çıkarıyor: beyin sapı NPY hücreleri AgRP olmadan da yemeği sürüyor, akupunktur noktası seçimi leptini değiştiriyor ve babanın beslenmesi yalnızca erkek yavruların devresini programlıyor.

## 9. VA44 → VA594 zinciri
VA44–VA593 → **VA594: POMC-AgRP kaynağa çıkarıldı; 81-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va594.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
