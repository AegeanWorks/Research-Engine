# VA699 - hipotalamik_gliosis kaynakca cesitlendi (389. tur); matris v635

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-55 alt-ajan raporu yeniden dogrulandi; uc cinsiyet/null karsi-yonu ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA698-kanonik-v623.csv'den sifirdan hesaplandi. hipotalamik_gliosis 99-kaynak katmanindaydi. K13: scratch/k13-va699.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37542717 (2023, Cell Rep)** | BMAL1 | Dişi erkek gibi **obez**. |
| **36919670 (2023, Glia)** | Saat | Normal diyette **null**. |
| **39010139 (2024, Biol Sex Differ)** | HFD + stres | Hücre tipi cinsiyete gore **ayrildi**. |

Sonuç: farklı kaynak **99 → 102**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3f1f008ffethrol6roVWGdV1) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc hipotalamus/astrosit, bir mikroglia/iltihap koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, oneri degildir; UPR iltihap kaniti degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA698 | VA699 |
|---|---|---|
| Kenar | 6798 | **6813** (+15) |
| Düğüm | 2076 | **2079** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
533 uygulamanin ardindan rule 7, hipotalamik gliosis'i 'cinsiyetsiz tek hasar' anlatisindan cikariyor: saat geni cevabi cinsiyete gore degisiyor, normal diyette sessiz kaliyor ve stres ile birlikte hangi hucrenin aktif oldugu degisiyor.

## 9. VA44 → VA699 zinciri
VA44-VA698 -> VA699: hipotalamik_gliosis kaynaga cikarildi; 99-kaynak katmaninda 1 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va699.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
