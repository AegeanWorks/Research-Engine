# VA477 — NG2_glia kaynakça çeşitlendi (166. tur); matris v413

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-17 alt-ajan raporu yeniden doğrulandı; net miyelin null'u ve mikroglia bağımlılığı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA476-kanonik-v401.csv'den sıfırdan hesaplandı. NG2_glia katmanındaydı (son doğrudan VA463). K13: scratch/k13-va477.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **36739968 (2023, Mol Metab)** | ME miyelin döngüsü | Yeni OL çok AMA net miyelin **sabit**. |
| **41810990 (2026, Brain)** | Anne propionatı | H4K12 laktasyonla OPC farklılaştı. |
| **38235150 (2023, Front Mol Neurosci)** | Anne HFD | Önfrontal OL havuzu azaldı. |

Sonuç: farklı kaynak **59 → 62**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd788ae39ffe5yXZqEEi6TOvWk) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus/mikroglia/leptin** ve **bagirsak_beyin_ekseni** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (net miyelin null'u), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Beslenme ve mikrobiyota müdahaleleri deneyseldir, öneri değil; laktasyon sinyali fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA476 | VA477 |
|---|---|---|
| Kenar | 4066 | **4078** (+12) |
| Düğüm | 1410 | **1413** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
310 uygulamanın ardından rule 7, NG2_glia'yı 'kararlı miyelin hücresi' anlatısından çıkarıyor: hızlı üretim net değişim yaratmıyor, mikroglia şart ve anne mikrobiyotası epigenetik olarak OPC'yi yönlendiriyor.

## 9. VA44 → VA477 zinciri
VA44–VA476 → **VA477: NG2_glia kaynağa çıkarıldı; 59-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va477.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
