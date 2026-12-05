# VA687 - KHK kaynakca cesitlendi (377. tur); matris v623

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-53 alt-ajan raporu yeniden dogrulandi; izoform karsi-yonu ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA686-kanonik-v611.csv'den sifirdan hesaplandi. KHK 98-kaynak katmanindaydi. K13: scratch/k13-va687.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **28194018 (2017, Nat Commun)** | AKI | Blokaj **korudu**. |
| **27088854 (2016, Nat Cell Biol)** | KHK-A | Nükleik asit, DNL **ölçülmedi**. |
| **22371574 (2012, PNAS)** | Izoformlar | A kaybi sendromu **arttirdi**. |

Sonuç: farklı kaynak **98 → 101**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd44733aaffepWFPdw1AE7k5kk) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc fruktoz, bir endojen fruktoz koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/hucre).

## 6. Dürüst kısıt
Hayvan ve hucre modelleri deneyseldir, oneri degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA686 | VA687 |
|---|---|---|
| Kenar | 6666 | **6678** (+12) |
| Düğüm | 2040 | **2043** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
521 uygulamanin ardindan rule 7, KHK'i 'tek koruyucu hedef' anlatisindan cikariyor: AKI'da blokaj iyi, kanserde izoform degisimi kotu ve A izoformunun kaybi sendromu agrilastiriyor.

## 9. VA44 → VA687 zinciri
VA44-VA686 -> VA687: KHK kaynaga cikarildi; 98-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va687.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
