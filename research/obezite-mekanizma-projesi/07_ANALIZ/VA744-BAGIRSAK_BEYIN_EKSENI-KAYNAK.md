# TRIAD_EVIDENCE; rule 7 application 570: bagirsak_beyin_ekseni 108 -> 111 sources; 40158792 brain to gut direction and GLP-1 antagonist null; 41818176 vagus route with blood null - VA744 (subagent research re-verified in main session)

**Tarih:** 2026-11-30
VA744 - bagirsak_beyin_ekseni kaynakca cesitlendi (416. tur); matris v680

## 1. Denetim ve hedef seçimi
Denetim VA743-kanonik-v668.csv'den sifirdan hesaplandi. bagirsak_beyin_ekseni 108-kaynak katmanindaydi (en dusuk). K13: scratch/k13-va744.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40317720 (2025, Cell Rep)** | Kinurenik asit | Vagotomi etkiyi **sildi**. |
| **41818176 (2026, PLoS Biol)** | Bakteri translokasyonu | Kanda **yok**, vagusta var. |
| **40158792 (2025, Neurosci Lett)** | AICAR | GLP-1 antagonisti **etkisiz**. |

Sonuç: farklı kaynak **108 → 111**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd32b6ef1ffepVtJXwr51UvyqN) EPMC core taramasi; uc PMID yeniden dogrulandi; yakin kacamaklar grafige karsi elendi.

## 4. Kopru ve sınırlar
Iki hipotalamus, bir iştah, bir BBB, bir iltihap koprusu; GLP-1 dugumu eklenmedi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (ilgili kompartman).

## 6. Dürüst kısıt
Hayvan deneyseldir, oneri degildir; GLP-1 antagonisti sadece null kontrol. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA743 | VA744 |
|---|---|---|
| Kenar | 7291 | **7301** (+10) |
| Düğüm | 2211 | **2214** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
Alt-ajan raporu ana oturumda EPMC core EXT_ID ile yeniden dogrulandi; 40317720 -> hypothalamus/appetite; 41818176 -> BBB partial; 40158792 -> hypothalamus/inflammation

## 9. VA44 → VA744 zinciri
VA44-VA743 -> VA744: bagirsak_beyin_ekseni kaynaga cikarildi; 108-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va744.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
