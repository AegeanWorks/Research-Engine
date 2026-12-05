# VA617 — KHK kaynakça çeşitlendi (307. tur); matris v553

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-41 alt-ajan raporu yeniden doğrulandı; KHK'nin doğrudan ölçülmediği tümör kaydı null olarak tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA616-kanonik-v541.csv'den sıfırdan hesaplandı. KHK 85-kaynak katmanındaki son düğümdi. K13: scratch/k13-va617.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **19158351 (2009, JASN)** | İnsan böbrek hücresi | KHK KD iltihabı **sildi**. |
| **23813872 (2013, Hepatology)** | Fructokinase KO | Steatohepatitten koruma. |
| **30898933 (2019, Science)** | HFCS + tümör | Obezite olmadan etki, KHK **ölçülmedi**. |

Sonuç: farklı kaynak **85 → 88**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd65a7f17ffeo40TW6FZ83hyPt) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz**, bir **DNL** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan hücresi/fare).

## 6. Dürüst kısıt
KO ve hücre kültürü deneyseldir, öneri değil; F1P ürünü KHK aktivitesinin doğrudan kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA616 | VA617 |
|---|---|---|
| Kenar | 5836 | **5845** (+9) |
| Düğüm | 1830 | **1833** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
451 uygulamanın ardından rule 7, KHK'i 'obezite zincirinin zorunlu enzimi' anlatısından çıkarıyor: böbrekte iltihabı kuruyor, karaciğerde KO koruyor ve bağırsak tümörleri obezite olmadan büyüyor.

## 9. VA44 → VA617 zinciri
VA44–VA616 → **VA617: KHK kaynağa çıkarıldı; 85-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va617.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
