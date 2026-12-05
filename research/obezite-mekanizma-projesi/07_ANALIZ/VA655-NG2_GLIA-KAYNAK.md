# VA655 - NG2_glia kaynakca cesitlendi (346. tur); matris v591

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-47 alt-ajan raporu yeniden dogrulandi; kompozisyon null'u ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA654-kanonik-v579.csv'den sifirdan hesaplandi. NG2_glia 92-kaynak katmanindaydi. K13: scratch/k13-va655.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42962775 (2026, Neurobiol Dis)** | OPC yaslanma | Kompozisyon sadece yuzde bir. |
| **42415673 (2026, Acta Biochim Biophys Sin)** | O-GlcNAc | Vimentin glikozilasyonu farklilasmayi **artirdi**. |
| **41695634 (2026, Front Neurol)** | Sitosterol | Miyelin korundu, glia **azaldi**. |

Sonuç: farklı kaynak **92 → 95**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd5129d4bffeO0j3SBbacb3G90) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Mikroglia, astrosit ve iltihap koprupleri 41695634'te.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Diyet ve ilac deneyseldir, oneri degildir; severan modeli metabolik hastalik kaniti degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA654 | VA655 |
|---|---|---|
| Kenar | 6298 | **6309** (+11) |
| Düğüm | 1944 | **1947** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
489 uygulamanin ardindan rule 7, NG2_glia'yı 'hucre sayisiyla olculen Oncu' anlatisindan cikariyor: insan yaslanmasi ic durumda geciyor, seker modifikasyonu farklilasmayi yonetiyor ve bitki steroli miyelini glia ile birlikte koruyor.

## 9. VA44 → VA655 zinciri
VA44-VA654 -> VA655: NG2_glia kaynaga cikarildi; 92-kaynak katmaninda 3 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va655.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
