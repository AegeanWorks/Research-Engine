# VA630 — bagirsak_beyin_ekseni kaynakça çeşitlendi (321. tur); matris v566

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-43 alt-ajan raporu yeniden doğrulandı; yeme değişmeden kilo kaybı karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA629-kanonik-v554.csv'den sıfırdan hesaplandı. bagirsak_beyin_ekseni 87-kaynak katmanındaydı. K13: scratch/k13-va630.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42120179 (2026, J Physiol)** | CCK | Vagus + oksitosin ısı üretti. |
| **40991957 (2025, Appl Physiol Nutr Metab)** | Vagotomi | Kilo azaldı, yeme **aynı**. |
| **42367812 (2026, Front Immunol)** | DCA/IPA | Transfer edilebilir anksiyete. |

Sonuç: farklı kaynak **87 → 90**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6419442ffeErQSVhRkBlbJqg) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus** ve **iltihap** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Vagotomi ve transfer deneyseldir, öneri değil; GLP-1 düğümü grafiğe eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA629 | VA630 |
|---|---|---|
| Kenar | 5984 | **5992** (+8) |
| Düğüm | 1869 | **1872** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
464 uygulamanın ardından rule 7, bağırsak-beyin eksenini 'yeme davranışıyla sınırlı' anlatısından çıkarıyor: CCK ısı üretimini yönetiyor, vagotomi yeme değiştirmeden yağ ve karaciğeri iyileştiriyor ve safra asidi mikrobiyomu davranışı transfer ediyor.

## 9. VA44 → VA630 zinciri
VA44–VA629 → **VA630: bagirsak_beyin_ekseni kaynağa çıkarıldı; 87-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va630.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
