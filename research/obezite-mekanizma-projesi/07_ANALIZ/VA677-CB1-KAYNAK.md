# VA677 - CB1 kaynakca cesitlendi (367. tur); matris v613

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-51 alt-ajan raporu yeniden dogrulandi; CB1 null'u ayri tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA676-kanonik-v601.csv'den sifirdan hesaplandi. CB1 96-kaynak katmanindaydi. K13: scratch/k13-va677.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39968488 (2025, Cannabis)** | THCV/CBD | Kilo ve LDL **azaldi**. |
| **41258240 (2025, J Cannabis Res)** | Kenevir yaği | CB2 etkili, CB1 **ayni**. |
| **41624158 (2025, EXCLI)** | Bakteri EV | Periferik CB1 **azaldi**. |

Sonuç: farklı kaynak **96 → 99**; 7 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd47df78bffe6A95JHSxMG9M5a) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Desteklenen kopru yok.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/hucre/sican).

## 6. Dürüst kısıt
Kannabinoid ve bakteri urunleri deneyseldir, oneri degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA676 | VA677 |
|---|---|---|
| Kenar | 6554 | **6561** (+7) |
| Düğüm | 2010 | **2013** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
511 uygulamanin ardindan rule 7, CB1'i 'obezitenin merkezi surucusu' anlatisindan cikariyor: ilac kilo azaltti ama reseptor olcumu yok, yag CB2 ile calisti ve bakteri periferik reseptoru dusurdu.

## 9. VA44 → VA677 zinciri
VA44-VA676 -> VA677: CB1 kaynaga cikarildi; 96-kaynak katmaninda 4 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va677.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
