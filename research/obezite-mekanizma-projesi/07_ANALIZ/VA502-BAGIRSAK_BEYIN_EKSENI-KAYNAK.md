# VA502 — bagirsak_beyin_ekseni kaynakça çeşitlendi (191. tur); matris v438

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-21 alt-ajan raporu yeniden doğrulandı; GLP-1 bağımsızlığı ve reseptör/ateşleme ters-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA501-kanonik-v426.csv'den sıfırdan hesaplandı. bagirsak_beyin_ekseni 64-kaynak katmanındaydı. K13: scratch/k13-va502.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41015152 (2025, Mol Metab)** | Bağırsak gerilmesi | GLP-1/vagus **bağımsız**. |
| **41369590 (2026, AJP Endo Metab)** | Distal Gcg KO | Kilo/glukoz değişmedi. |
| **41385561 (2026, AJP Endo Metab)** | RYGB vagus | Reseptör az, ateşleme arttı. |

Sonuç: farklı kaynak **64 → 67**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd74f1aa5ffezfP8Yt2ljXTVNS) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Yalnızca 41015152 için **iştah** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Gerilme, KO ve bariyatrik müdahaleler deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA501 | VA502 |
|---|---|---|
| Kenar | 4434 | **4446** (+12) |
| Düğüm | 1485 | **1488** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
335 uygulamanın ardından rule 7, bağırsak-beyin eksenini 'GLP-1'in kontrol ettiği tokuluk yolu' anlatısından çıkarıyor: gerilme GLP-1 olmadan çalışıyor, distal GLP-1 metabolik olarak gereksiz ve cerrahi sonrası reseptör azalırken sinyal güçleniyor.

## 9. VA44 → VA502 zinciri
VA44–VA501 → **VA502: bagirsak_beyin_ekseni kaynağa çıkarıldı; 64-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va502.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
