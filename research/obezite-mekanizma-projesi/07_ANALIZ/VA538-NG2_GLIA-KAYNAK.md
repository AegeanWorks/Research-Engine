# VA538 — NG2_glia kaynakça çeşitlendi (227. tur); matris v474

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-27 alt-ajan raporu yeniden doğrulandı; OPC/miyelin karşı-yönü ve cinsiyet null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA537-kanonik-v462.csv'den sıfırdan hesaplandı. NG2_glia 71-kaynak katmanındaydı. K13: scratch/k13-va538.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41446777 (2025, Environ Health)** | DEHP + yaşlanma | OPC arttı, miyelin azaldı. |
| **41018676 (2025, BBI Health)** | Depresyon, NG2 | Yaş yanıtı **yok**. |
| **42623448 (2026, PNAS)** | Tmem117 | Erkekte glukagon yanıtı bozuldu. |

Sonuç: farklı kaynak **71 → 74**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6ef52f8ffer88tVhl2tDgb1P) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**mikroglia/iltihap** ve **hipotalamus** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
DEHP ve genetik KO deneyseldir, öneri değil; postmortem bulgu merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA537 | VA538 |
|---|---|---|
| Kenar | 4889 | **4901** (+12) |
| Düğüm | 1593 | **1596** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
371 uygulamanın ardından rule 7, NG2_glia'yı 'miyelin onarım hücresi' anlatısından çıkarıyor: OPC birikimi hasarla birlikte artabiliyor, insan depresyonunda normal yaş artışı kayboluyor ve oligodendrosit geni erkeğe özgü glukoz dengesini yönetiyor.

## 9. VA44 → VA538 zinciri
VA44–VA537 → **VA538: NG2_glia kaynağa çıkarıldı; 71-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va538.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
