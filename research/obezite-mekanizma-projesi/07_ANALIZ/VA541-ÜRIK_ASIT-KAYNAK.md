# VA541 — ürik_asit kaynakça çeşitlendi (230. tur); matris v477

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-28 alt-ajan raporu yeniden doğrulandı; karaciğer ters-fenotip ve kas/yağ karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA540-kanonik-v465.csv'den sıfırdan hesaplandı. ürik_asit 71-kaynak katmanındaydı. K13: scratch/k13-va541.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41350584 (2025, Sci Rep)** | FBP1/ABCG2 | Karaciğerde **ters** yön. |
| **42557937 (2026, Chem Biol Drug Des)** | Nar kabuğu | Fruktoz HUA'sında ürat düştü. |
| **42128394 (2026, Korean J Intern Med)** | Kas vs yağ | Zıt yönler. |

Sonuç: farklı kaynak **71 → 74**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6e2321effeH4ZdsaBFlH1NRj) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **fruktoz**, bir **iltihap** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (hücre/fare/insan).

## 6. Dürüst kısıt
Polifenol deneyseldir, öneri değil; FBP1 fruktoz-1,6-BF düzeyinde glukoneojenez enzimidir, diyet fruktozu değil. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA540 | VA541 |
|---|---|---|
| Kenar | 4934 | **4946** (+12) |
| Düğüm | 1602 | **1605** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
374 uygulamanın ardından rule 7, ürik_asit'i 'fruktozun kaçınılmaz sonucu' anlatısından çıkarıyor: aynı FBP1 kaybı böbrek ve karaciğerde zıt ürat yönleri veriyor, polifenol boşaltım ve yeniden emilimi birlikte değiştiriyor ve kas kütlesi üratı yağın tersine çekiyor.

## 9. VA44 → VA541 zinciri
VA44–VA540 → **VA541: ürik_asit kaynağa çıkarıldı; 71-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va541.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
