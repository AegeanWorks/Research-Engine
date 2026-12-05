# VA446 — NG2_glia kaynakça çeşitlendi (135. tur); matris v382

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-12 alt-ajan raporu yeniden doğrulandı; metformin karşı-yönü ve OL çıktı null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA445-kanonik-v370.csv'den sıfırdan hesaplandı. 53-kaynak katmanında **NG2_glia** vardı (son doğrudan VA433, 50→53). K13: scratch/k13-va446.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42983557 (2026, J Transl Med)** | Metformin + gelişen miyelin | Miyelin azaldı AMA OL sayısı aynı. |
| **42930359 (2026, eLife)** | BCL11A, yaşlı OPC | Diferansiyasyon geri döndürüldü. |
| **42270005 (2026, Exp Neurol)** | MOG-Th17 lezyon | OPC toplandı AMA olgun OL az. |

Sonuç: farklı kaynak **53 → 56**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7de40e1ffeJCkob8ej81mb0G) EPMC core taraması; üç PMID yeniden doğrulandı. HFD/yorum/derleme/zaten grafikteki adaylar elendi.

## 4. Kopru ve sınırlar
**AMPK** (farmakolojik, ölçülmedi) ve **iltihap** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare OPC).

## 6. Dürüst kısıt
Metformin ve genetik manipülasyon deneyseldir, öneri değil; AMPK doğrudan ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA445 | VA446 |
|---|---|---|
| Kenar | 3632 | **3644** (+12) |
| Düğüm | 1317 | **1320** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
279 uygulamanın ardından rule 7, NG2_glia'yı 'metforminle korunan miyelin hücresi' anlatısından çıkarıyor: aynı ilaç gelişimde miyelinlendirmeyi baskılıyor, BCL11A yaşlı hücreleri gençleştiriyor ve iltihap OPC'leri çekip olgunlaşmalarını engelliyor.

## 9. VA44 → VA446 zinciri
VA44–VA445 → **VA446: NG2_glia 53→56 kaynağa çıkarıldı; 53-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va446_ng2_glia_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
