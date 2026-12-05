# VA527 — PET_beyin_metabolizma kaynakça çeşitlendi (216. tur); matris v463

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-26 alt-ajan raporu yeniden doğrulandı; diyabet null'u ve egzersiz karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA526-kanonik-v451.csv'den sıfırdan hesaplandı. PET_beyin_metabolizma en düşük katmandaydı (ilk doğrudan tur). K13: scratch/k13-va527.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41978186 (2026, Nutrients)** | Batı diyeti + FDG | Kadınlarda gerileme hızlandı. |
| **40787193 (2025, Cureus)** | Diyabet + PET | AD benzeri örüntü **ilişkisiz**. |
| **39258961 (2026, J Physiol)** | Akut egzersiz | Beyin glukozu **azaldı**. |

Sonuç: farklı kaynak **68 → 71**; 6 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd70d334affe2L5YLaaKqYfWsi) EPMC core taraması; üç PMID yeniden doğrulandı (429 retry).

## 4. Kopru ve sınırlar
Desteklenen CBF/fruktoz/hipotalamus köprüsü **yok**.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Diyet ve egzersiz deneyseldir, öneri değil; FDG glukoz sinyali fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA526 | VA527 |
|---|---|---|
| Kenar | 4759 | **4765** (+6) |
| Düğüm | 1560 | **1563** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
360 uygulamanın ardından rule 7, PET_beyin_metabolizma'yu 'yüksek glukoz = yüksek sinyal' anlatısından çıkarıyor: batı diyeti cadence hızlandırıyor, diyabet anlamlı örüntü vermiyor ve egzersiz sinyali laktatla birlikte düşürüyor.

## 9. VA44 → VA527 zinciri
VA44–VA526 → **VA527: PET_beyin_metabolizma kaynağa çıkarıldı; 69-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va527.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
