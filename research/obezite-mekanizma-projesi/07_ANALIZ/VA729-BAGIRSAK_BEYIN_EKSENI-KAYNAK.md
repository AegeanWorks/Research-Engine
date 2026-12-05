# TRIAD_EVIDENCE; rule 7 application 563: bagirsak_beyin_ekseni 105 -> 108 sources; 42189938 obesity reverses cephalic insulin response; 38777856 transfer sufficiency; 37817436 vagotomy abolishes - VA729 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA729 - bagirsak_beyin_ekseni kaynakca cesitlendi (409. tur); matris v665

## 1. Denetim ve hedef seçimi
Denetim VA728-kanonik-v653.csv'den sifirdan hesaplandi. bagirsak_beyin_ekseni 105-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va729.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38777856 (2024, Nat Metab)** | Kolon EEC | Disbilyoz **yeterli**. |
| **37817436 (2024, BMB Rep)** | Clusterin | Vagotomi etkiyi **sildi**. |
| **42189938 (2026, Sci Signal)** | Vagus nNOS | Obezite yaniti **tersine çevirdi**. |

Sonuç: farklı kaynak **105 → 108**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd36b9da9ffea051s8R9hX6C9Q) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Iki iştah, bir hipotalamus, bir CVO koprusu; GLP-1 dugumu eklenmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan deneyseldir, oneri degildir; insan ve fruktoz olcumu yok. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA728 | VA729 |
|---|---|---|
| Kenar | 7133 | **7147** (+14) |
| Düğüm | 2166 | **2169** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 38777856/37817436 -> appetite; 37817436 -> hypothalamus/CVO

## 9. VA44 → VA729 zinciri
VA44-VA728 -> VA729: bagirsak_beyin_ekseni kaynaga cikarildi; 105-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va729.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
