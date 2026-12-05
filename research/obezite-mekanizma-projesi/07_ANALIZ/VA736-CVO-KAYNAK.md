# TRIAD_EVIDENCE; rule 7 application 564: CVO 107 -> 110 sources; 38246589 hindbrain drive independent of hypothalamic AgRP; 38987598 anorexia persists without aversion; 42888305 ciliary IR absent - VA736 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA736 - CVO kaynakca cesitlendi (410. tur); matris v672

## 1. Denetim ve hedef seçimi
Denetim VA735-kanonik-v660.csv'den sifirdan hesaplandi. CVO 107-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va736.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38246589 (2024, Mol Metab)** | AP AgRP | Hipotalamik AgRP **olmadan** yeme. |
| **38987598 (2024, Nature)** | AP GLP1R | Averson bloke, etki **kaldı**. |
| **42888305 (2026, CMLS)** | Koroid pleksus | Insulin reseptörü **kirpikte yok**. |

Sonuç: farklı kaynak **107 → 110**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd33e958effeQVpUUWWSL0g43f) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Iki/iştah, bir tanycit koprusu; GLP-1 dugumu eklenmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan deneyseldir, oneri degildir; GLP1R bir hedef olarak rapor edildi, dugum kurulmadi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA735 | VA736 |
|---|---|---|
| Kenar | 7209 | **7221** (+12) |
| Düğüm | 2187 | **2190** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 38246589 -> tanycite/appetite; 38987598 -> appetite

## 9. VA44 → VA736 zinciri
VA44-VA735 -> VA736: CVO kaynaga cikarildi; 107-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va736.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
