# VA661 - GLUT5 kaynakca cesitlendi (351. tur); matris v597

**Tarih:** 2026-11-30
Kural: Ledger'a yazmaz; dalga-48 alt-ajan raporu yeniden dogrulandi; iki karsi-yon ayri tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA660-kanonik-v585.csv'den sifirdan hesaplandi. GLUT5 93-kaynak katmanindaydi. K13: scratch/k13-va661.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34188196 (2021, Br J Cancer)** | S100P | SLC2A5 promotori **metillendi**. |
| **36245009 (2022, Nat Commun)** | GLUT5 glioma | Glukoz eksikligi GLUT5'i **artirdi**. |
| **36906698 (2023, Commun Biol)** | L-sorbose | GLUT5/KHK tumeri **baskiladi**. |

Sonuç: farklı kaynak **93 → 96**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd4f6b69effeFJrnivT1OALiS6) EPMC core taramasi; uc PMID yeniden dogrulandi.

## 4. Kopru ve sınırlar
Uc fruktoz, bir KHK koprusu.

## 5. K13 sonucu
O1 TUTTU, O2 TUTTU (karsi-yon/null), O3 TUTTU, O4 TUTTU (insan/fare/hucre).

## 6. Dürüst kısıt
Tumor modelleri deneyseldir, oneri degildir; fruktoz akisi dogrudan olculmedi. Ledger'a yazilmadi.

## 7. Graf ve matris
| Ölçü | VA660 | VA661 |
|---|---|---|
| Kenar | 6355 | **6368** (+13) |
| Düğüm | 1962 | **1965** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
495 uygulamanin ardindan rule 7, GLUT5'i 'fruktozu iceri alan sabit kap' anlatisindan cikariyor: epigenetik olarak aciliyor, glukoz yoklugunda uyariliyor ve bir fruktoz analogu tumeri vurmak icin kullaniliyor.

## 9. VA44 → VA661 zinciri
VA44-VA660 -> VA661: GLUT5 kaynaga cikarildi; 93-kaynak katmaninda 2 dugum kaldi.

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va661.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
