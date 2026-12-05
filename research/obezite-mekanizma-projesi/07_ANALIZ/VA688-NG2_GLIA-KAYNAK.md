# VA688 - NG2_glia kaynakca cesitlendi (382. tur); matris v624

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-53 alt-ajan raporu yeniden dogrulandi; uc karsi-yon/null ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA687-kanonik-v612.csv'den sifirdan hesaplandi. NG2_glia 98-kaynak katmanindaydi. K13: scratch/k13-va688.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **36543124 (2022, Cell Rep)** | IL17/CXCL5 | OPC artti, onarim **bloke**. |
| **37104036 (2023, JCI)** | Mfsd2a | DNL artti, mikrofali **null**. |
| **42934224 (2026, Nat Commun)** | IL33 | Hastalik hucresi genisledi. |

Sonuç: farklı kaynak **98 → 101**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd44704ceffemywB1qEZxV5SdV) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Iki iltihap, bir DNL, bir mikroglia koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Hayvan ve omik modelleri deneyseldir, oneri degildir; NG2 proteini dogrudan olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA687 | VA688 |
|---|---|---|
| Kenar | 6678 | **6691** (+13) |
| Düğüm | 2043 | **2046** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
522 uygulamanin ardindan rule 7, NG2_glia'yı onarim hucresi anlatisindan cikariyor: obezite hucreleri cogaltilip onarimi engelliyor, lipid tasimacisi farklilasmayi suruyor ve hastalik hucreleri mikroglia ile konusuyor.

## 9. VA44 → VA688 zinciri
VA44-VA687 -> VA688: NG2_glia kaynaga cikarildi; 98-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va688.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
