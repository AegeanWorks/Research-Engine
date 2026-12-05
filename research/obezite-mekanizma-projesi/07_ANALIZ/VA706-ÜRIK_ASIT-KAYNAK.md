# VA706 - ürik_asit kaynakca cesitlendi (396. tur); matris v642

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-56 alt-ajan raporu yeniden dogrulandi; BP null'u ve esik alti risk ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA705-kanonik-v630.csv'den sifirdan hesaplandi. ürik_asit 101-kaynak katmanindaydi. K13: scratch/k13-va706.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42653758 (2026, Pharmaceuticals)** | Cinnamaldehyde | Urat **azaldi**, mikrobiyom null. |
| **42693259 (2026, Hypertens Res)** | Sacubitril | Urat azaldi, BP **ayni**. |
| **41618223 (2026, BMC Endocr Disord)** | MASLD | Esik altinda risk **artti**. |

Sonuç: farklı kaynak **101 → 104**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd3d68cceffeENsIzcAUqN3o2q) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Tek iltihap koprusu 42653758'te; fruktoz/DNL/KHK koprusu kurulmadi.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Deneysel ilac ve kesitsel kohort, oneri degildir; nedensellik test edilmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA705 | VA706 |
|---|---|---|
| Kenar | 6877 | **6887** (+10) |
| Düğüm | 2097 | **2100** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
540 uygulamanin ardindan rule 7, ürik asit'i 'fruktozun pasif son ucu' anlatisindan cikariyor: ilac etkisi iltihapla birlikte ama mikrobiyomsuz, urat düsüşü kan basincini iyilestirmiyor ve risk geleneksel esigin altinda basliyor.

## 9. VA44 → VA706 zinciri
VA44-VA705 -> VA706: ürik_asit kaynaga cikarildi; 101-kaynak katmani bosaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va706.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
