# VA668 - ChREBP kaynakca cesitlendi (358. tur); matris v604

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-49 alt-ajan raporu yeniden dogrulandi; AMPK karsi-yonu ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA667-kanonik-v592.csv'den sifirdan hesaplandi. ChREBP 94-kaynak katmanindaydi. K13: scratch/k13-va668.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42741086 (2026, Front Pharmacol)** | GSD + bezafibrat | ChREBP artti, AMPK **azaldi**. |
| **42843668 (2027, J Ethnopharmacol)** | Finger citron | Lipogenez baskilandi. |
| **42735733 (2026, Pharmacol Res)** | HCS | ChREBP cekirdege **giremedi**. |

Sonuç: farklı kaynak **94 → 97**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4c84d38ffemp7OPFntzBSoBr) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
DNL ve AMPK koprupleri; diger kayitta desteklenen kopru yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; dogrudan ChREBP manipulasyonu yok. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA667 | VA668 |
|---|---|---|
| Kenar | 6439 | **6454** (+15) |
| Düğüm | 1983 | **1986** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
502 uygulamanin ardindan rule 7, ChREBP'i 'tek lipogenez factoru' anlatisindan cikariyor: hastalikta yukseliyor, bitki onu baskiliyor ve kanser tedavisi cekirdek girisini kesiyor.

## 9. VA44 → VA668 zinciri
VA44-VA667 -> VA668: ChREBP kaynaga cikarildi; 94-kaynak katmaninda 0 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va668.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
