# VA458 — ürik_asit kaynakça çeşitlendi (147. tur); matris v394

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-14 alt-ajan raporu yeniden doğrulandı; allopurinol grup-null'u ve ürat endpoint null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA457-kanonik-v382.csv'den sıfırdan hesaplandı. 55-kaynak katmanında **ürik_asit** vardı (son doğrudan VA443, 52→55). K13: scratch/k13-va458.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41605703 (2026, Arab J Gastroenterol)** | Allopurinol MASLD RCT | Grup farkı **yok**, alt grup iyileşti. |
| **41449191 (2025, Sci Rep)** | Pandanus, hiperurisemi sıçan | Ürat düştü, insülin/iltihap düzeldi. |
| **42745169 (2026, J Clin Hypertens)** | URAT1 genetiki, 14 yıl | Tuz duyarlı kan basıncı ilişkili. |

Sonuç: farklı kaynak **55 → 58**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7b56e97ffejSAiFpxwDtwDRp) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/derleme/mekanizmasız adaylar elendi.

## 4. Kopru ve sınırlar
**iltihap/DNL-adjacent** köprü ve iki açık null; fruktoz ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (grup null'u), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan).

## 6. Dürüst kısıt
Allopurinol/bitki özü deneyseldir, öneri değil; ürat merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA457 | VA458 |
|---|---|---|
| Kenar | 3799 | **3809** (+10) |
| Düğüm | 1353 | **1356** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
291 uygulamanın ardından rule 7, ürik_asit'i 'fruktozun sabit sonucu' anlatısından çıkarıyor: allopurinol alt grupta iyi görünüp grup farkı vermiyor, bitki özü üratı insülin ve iltihapla birlikte düşürüyor ve taşıyıcı genetiki kan basıncını belirliyor.

## 9. VA44 → VA458 zinciri
VA44–VA457 → **VA458: ürik_asit 55→58 kaynağa çıkarıldı; 55-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va458_urik_asit_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
