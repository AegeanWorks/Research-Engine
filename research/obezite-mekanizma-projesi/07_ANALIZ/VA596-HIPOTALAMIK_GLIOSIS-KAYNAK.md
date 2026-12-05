# VA596 — hipotalamik_gliosis kaynakça çeşitlendi (284. tur); matris v532

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-37 alt-ajan raporu yeniden doğrulandı; anti-enflamatuvar gliosis ve BOLD null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA595-kanonik-v520.csv'den sıfırdan hesaplandı. hipotalamik_gliosis 81-kaynak katmanındaydı. K13: scratch/k13-va596.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **27393312 (2016, Acta Neuropathol)** | HFD gliosis | İltihap **artmadı**, priming yok. |
| **29453986 (2018, BBRC)** | SOAT1 KO | GFAP ve NFkB geri döndü. |
| **30537237 (2019, Pediatr Obes)** | Çocuk T2 | MBH uzun, BOLD **null**. |

Sonuç: farklı kaynak **81 → 84**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd687be5affe1QQyGrf15k9ZkD) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/astrosit**, iki **mikroglia/iltihap** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
T2 vekil ölçümdür; fruktoz kolu yalnızca in-vitro astrositlerde, merkezi kanıt değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA595 | VA596 |
|---|---|---|
| Kenar | 5588 | **5605** (+17) |
| Düğüm | 1767 | **1770** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
430 uygulamanın ardından rule 7, hipotalamik gliosis'i 'pro-enflamatuvar hasar' anlatısından çıkarıyor: HFD gliosisi anti-enflamatuvar imza taşıyor, SOAT1 kaybı geri çeviriyor ve çocuklarda yapısal T2 değişirken işlevsel BOLD aynı kalıyor.

## 9. VA44 → VA596 zinciri
VA44–VA595 → **VA596: hipotalamik_gliosis kaynağa çıkarıldı; 81-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va596.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
