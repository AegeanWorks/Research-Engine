# VA511 — hipotalamik_gliosis kaynakça çeşitlendi (200. tur); matris v447

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-23 alt-ajan raporu yeniden doğrulandı; kompartman karşı-yönü ve nedensellik ihtiyatı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA510-kanonik-v435.csv'den sıfırdan hesaplandı. hipotalamik_gliosis 66-kaynak katmanındaydı. K13: scratch/k13-va511.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **32228320 (2020, AJP Endo)** | Nöronal PRR KO | Gliosis azaldı, glukoz düzeldi. |
| **40287809 (2025, Discov Med)** | Ubb KO | Erken gliosis, leptin **muhtemelen** bağlı. |
| **32152264 (2020, Transl Psychiatry)** | DVC vs hipotalamus | Zıt gliosis yanıtları. |

Sonuç: farklı kaynak **66 → 69**; 20 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7352040ffe5PQIDwZeYk1QJU) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/astrosit**, iki **leptin**, bir **mikroglia/iltihap** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Genetik KO deneyseldir, öneri değil; yazarların nedensellik ihtiyatı korundu. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA510 | VA511 |
|---|---|---|
| Kenar | 4548 | **4568** (+20) |
| Düğüm | 1512 | **1515** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
344 uygulamanın ardından rule 7, hipotalamik gliosis'i 'tek yönlü hasar' anlatısından çıkarıyor: PRR silinmesi gliosisi azaltıp glukozu düzeltiyor, Ubb'de erken reaktivite leptini etkiliyor ama kesin değil ve DVC ile hipotalamus zıt yanıt veriyor.

## 9. VA44 → VA511 zinciri
VA44–VA510 → **VA511: hipotalamik_gliosis kaynağa çıkarıldı; 66-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va511.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
