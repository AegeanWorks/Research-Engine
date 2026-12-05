# VA644 — bagirsak_beyin_ekseni kaynakça çeşitlendi (335. tur); matris v580

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-45 alt-ajan raporu yeniden doğrulandı; iç ayrışma ve metabolik-biliş null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA643-kanonik-v568.csv'den sıfırdan hesaplandı. bagirsak_beyin_ekseni 90-kaynak katmanındaydı. K13: scratch/k13-va644.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **43090773 (2026, Life)** | Antibiyotik | Plazma nesfatin arttı, mide **azaldı**. |
| **43092856 (2026, Nutrients)** | Solanesol | İnsülin düzeldi, biliş **null**. |
| **42997978 (2026, Gut Microbes)** | Beta glukan | IAA transfer koruma sağladı. |

Sonuç: farklı kaynak **90 → 93**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd545df0fffeMqGeRMT2fjz9op) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**iltihap** köprüsü yalnızca 42997978'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare).

## 6. Dürüst kısıt
Antibiyotik ve diyet deneyseldir, öneri değil; GLP-1 düğümü grafiğe eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA643 | VA644 |
|---|---|---|
| Kenar | 6161 | **6171** (+10) |
| Düğüm | 1911 | **1914** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
478 uygulamanın ardından rule 7, bağırsak-beyin eksenini 'tek bir iştah hormonu' anlatısından çıkarıyor: aynı peptit plazmada artıp midede azalıyor, insülin iyileşmesi bilişi getirmiyor ve mikrobiyal metabolit korumayı transfer ediyor.

## 9. VA44 → VA644 zinciri
VA44–VA643 → **VA644: bagirsak_beyin_ekseni kaynağa çıkarıldı; 90-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va644.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
