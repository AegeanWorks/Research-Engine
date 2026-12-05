# VA695 - GLUT5 kaynakca cesitlendi (385. tur); matris v631

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-54 alt-ajan raporu yeniden dogrulandi; iki GLUT2 null/kompansasyon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA694-kanonik-v619.csv'den sifirdan hesaplandi. GLUT5 99-kaynak katmanindaydi. K13: scratch/k13-va695.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37797237 (2024, J Intern Med)** | Duodenum | GLUT5 artti, GLUT2 **null**. |
| **28428423 (2017, Science)** | Çıplak köstebek | Fruktoz anoksiyi **destekledi**. |
| **29913554 (2018, FASEB J)** | Meme kanseri | GLUT2 **telafi etti**. |

Sonuç: farklı kaynak **99 → 102**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd41bac30ffefFiLtsffm4Jyls) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc fruktoz, bir KHK koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (null/karsi-yon), O3 TUTTU, O4 TUTTU (insan/hayvan).

## 6. Dürüst kısıt
Omik ve hayvan modelleri deneyseldir, oneri degildir. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA694 | VA695 |
|---|---|---|
| Kenar | 6760 | **6770** (+10) |
| Düğüm | 2064 | **2067** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
529 uygulamanin ardindan rule 7, GLUT5'i 'tek fruktoz tasimacisi' anlatisindan cikariyor: insan barsaginda Hastalikla artiyor, hayvanda anoksiyi destekliyor ve kanserde GLUT2 devreye giriyor.

## 9. VA44 → VA695 zinciri
VA44-VA694 -> VA695: GLUT5 kaynaga cikarildi; 99-kaynak katmaninda 5 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va695.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
