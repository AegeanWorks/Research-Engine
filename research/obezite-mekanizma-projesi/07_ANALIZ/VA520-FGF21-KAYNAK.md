# VA520 — FGF21 kaynakça çeşitlendi (209. tur); matris v456

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-24 alt-ajan raporu yeniden doğrulandı; kas null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA519-kanonik-v444.csv'den sıfırdan hesaplandı. FGF21 68-kaynak katmanındaydı. K13: scratch/k13-va520.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41926710 (2026, Endocrinology)** | Kas β-klotho | Kas yanıtı **yok**. |
| **42425435 (2026, Mol Cell Endocrinol)** | Egzersiz laktatı | Hipotalamik FGF21 arttı. |
| **34337280 (2021, J Endocr Soc)** | İnsan fruktoz | FGF21 3.7 kat arttı. |

Sonuç: farklı kaynak **68 → 71**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7277c0dffeJoRdSoE73iiGt6) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus** ve **fruktoz** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (kas null'u), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan/insan).

## 6. Dürüst kısıt
Egzersiz ve fruktoz yükü deneyseldir, öneri değil; dolaşımdaki FGF21 merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA519 | VA520 |
|---|---|---|
| Kenar | 4673 | **4682** (+9) |
| Düğüm | 1539 | **1542** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
353 uygulamanın ardından rule 7, FGF21'i 'sistemik koruyucu hormon' anlatısından çıkarıyor: etki yağ dokusunda, kaseta klotho eklenmesine rağmen görülmüyor, egzersiz hipotalamik üretimi laktatla yönetiyor ve insan fruktozu insülin baskısı altında artırıyor.

## 9. VA44 → VA520 zinciri
VA44–VA519 → **VA520: FGF21 kaynağa çıkarıldı; 68-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va520.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
