# VA616 — ChREBP kaynakça çeşitlendi (304. tur); matris v552

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-40 alt-ajan raporu yeniden doğrulandı; MLX ortak alt birim insan köprüsü ve IHTG null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA615-kanonik-v540.csv'den sıfırdan hesaplandı. ChREBP 85-kaynak katmanındaydı. K13: scratch/k13-va616.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **31809000 (2020, J Cell Mol Med)** | H19 | MLXIPL susturulunca etki **söndü**. |
| **36828294 (2023, Free Radic Biol Med)** | Böbrek ChREBPβ | Fruktozla ferroptoz arttı. |
| **37088121 (2023, Metabolism)** | İnsan MLX | DNL azaldı, IHTG **null**. |

Sonuç: farklı kaynak **85 → 88**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd66339f0ffeuRfCAHTY0xs8sT) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **DNL**, bir **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Genetik ve hücre modelleri deneyseldir, öneri değil; MLX MLXIPL'in zorunlu ortağıdır, doğrudan ChREBP ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA615 | VA616 |
|---|---|---|
| Kenar | 5822 | **5836** (+14) |
| Düğüm | 1827 | **1830** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
450 uygulamanın ardından rule 7, ChREBP'i 'tek başına çalışan transkripsiyon faktörü' anlatısından çıkarıyor: H19 ona bağımlı, böbrekte fruktozla ferroptozu yönetiyor ve insan MLX varyantları DNL'yi düşürüp karaciğer yağını değiştirmiyor.

## 9. VA44 → VA616 zinciri
VA44–VA615 → **VA616: ChREBP kaynağa çıkarıldı; 85-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va616.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
