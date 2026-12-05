# VA608 — AMPK kaynakça çeşitlendi (296. tur); matris v544

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-39 alt-ajan raporu yeniden doğrulandı; egzersiz direnci null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA607-kanonik-v532.csv'den sıfırdan hesaplandı. AMPK 84-kaynak katmanındaydı. K13: scratch/k13-va608.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41203689 (2025, Sci Rep)** | GADD45β | SIRT1/AMPK lipogenezi baskıladı. |
| **42935801 (2026, Front Endocrinol)** | Metformin+atorvastatin | Koruma AMPK'ye **bağlı**. |
| **42410330 (2026, Diabetes Obes Metab)** | NZO fare | AMPK arttı, glukoz **null**. |

Sonuç: farklı kaynak **84 → 87**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd66f0227ffez3nVJuK4ogUsVF) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **DNL** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/hücre).

## 6. Dürüst kısıt
İlaç ve egzersiz deneyseldir, öneri değil; AMPK engagementi fayda anlamına gelmez. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA607 | VA608 |
|---|---|---|
| Kenar | 5734 | **5744** (+10) |
| Düğüm | 1803 | **1806** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
442 uygulamanın ardından rule 7, AMPK'i 'egzersiz ve ilacın ortak fayda yolu' anlatısından çıkarıyor: GADD45β SIRT1 üzerinden yükseltiyor, ilaç kombinasyonu AMPK olmadan çalışmıyor ve obez farelerde sinyal yükselirken glukoz düzelmiyor.

## 9. VA44 → VA608 zinciri
VA44–VA607 → **VA608: AMPK kaynağa çıkarıldı; 84-kaynak katmanında 6 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va608.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
