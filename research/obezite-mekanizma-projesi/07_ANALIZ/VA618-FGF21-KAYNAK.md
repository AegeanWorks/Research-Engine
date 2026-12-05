# VA618 — FGF21 kaynakça çeşitlendi (308. tur); matris v554

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-41 alt-ajan raporu yeniden doğrulandı; cerrahi sonrası amplifikasyon null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA617-kanonik-v542.csv'den sıfırdan hesaplandı. FGF21 86-kaynak katmanındaydı. K13: scratch/k13-va618.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40474966 (2025, Front Pharmacol)** | Alkol + cerrahi | FGF21 arttı, amplifikasyon **null**. |
| **35534765 (2022, J Nat Med)** | Fruktoz hipertansiyon | FGF21/FGFR1 aktif, KO'da da etkili. |
| **35513524 (2022, Sci Rep)** | Açlık + keton | FGF21 KO'da keton **yükseldi**. |

Sonuç: farklı kaynak **86 → 89**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd65a5cceffe4bqhZ5JiDWnQHk) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz** ve **AMPK** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan/fare).

## 6. Dürüst kısıt
Bitki formülü ve cerrahi deneyseldir, öneri değil; insan kohortu küçüktür. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA617 | VA618 |
|---|---|---|
| Kenar | 5845 | **5856** (+11) |
| Düğüm | 1833 | **1836** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
452 uygulamanın ardından rule 7, FGF21'i 'metabolik iyileşmeyle ölçeklenen hormon' anlatısından çıkarıyor: kilo kaybı sonrası alkol yanıtı büyümüyor, fruktozlu hipertansiyonda FGF21'den bağımsız çalışan bir formül var ve FGF21 yokluğu ketonu artırıyor.

## 9. VA44 → VA618 zinciri
VA44–VA617 → **VA618: FGF21 kaynağa çıkarıldı; 86-kaynak katmanında 6 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va618.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
