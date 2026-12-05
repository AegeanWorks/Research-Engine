# VA517 — bagirsak_beyin_ekseni kaynakça çeşitlendi (206. tur); matris v453

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-24 alt-ajan raporu yeniden doğrulandı; metabolik null'lar ve fayda dışı mikrobiyom karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA516-kanonik-v441.csv'den sıfırdan hesaplandı. bagirsak_beyin_ekseni 67-kaynak katmanındaydı. K13: scratch/k13-va517.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40451577 (2025, J Dairy Sci)** | Probiyotik PYY | İştah ve yağ azaldı. |
| **42389262 (2026, Front Pharmacol)** | Oksazolin | Davranış düzeldi, kilo **aynı**. |
| **42923050 (2026, Compr Physiol)** | Semaglutid | Mikrobiyom yeme dışı değişti. |

Sonuç: farklı kaynak **68 → 71**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd72859b6ffejRz8BampR29d0O) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **iştah**, bir **BBB/iltihap** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Probiyotik ve ilaç deneyseldir, öneri değil; mikrobiyom değişimi fayda kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA516 | VA517 |
|---|---|---|
| Kenar | 4635 | **4650** (+15) |
| Düğüm | 1530 | **1533** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
350 uygulamanın ardından rule 7, bağırsak-beyin eksenini 'mikrobiyom faydası' anlatısından çıkarıyor: SCFA-PYY iştahı baskılıyor, davranışsal fayda metabolik iyileşmeden ayrışıyor ve semaglutidin mikrobiyom etkisi yeme dışı ve fayda yönünde değil.

## 9. VA44 → VA517 zinciri
VA44–VA516 → **VA517: bagirsak_beyin_ekseni kaynağa çıkarıldı; 67-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va517.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
