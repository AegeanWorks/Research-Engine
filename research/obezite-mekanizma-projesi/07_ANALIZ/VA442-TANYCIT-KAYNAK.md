# VA442 — tanycit kaynakça çeşitlendi (131. tur); matris v378

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-11 alt-ajan raporu yeniden doğrulandı; transsitoz karşı-yönü ve metabolik null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA441-kanonik-v366.csv'den sıfırdan hesaplandı. 52-kaynak katmanında **tanycit** kaldı (son doğrudan VA424, 49→52). K13: scratch/k13-va442.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39401613 (2024, Mol Metab)** | Grelin transsitozu | Alım oreksijenik sinyali **bitirdi**. |
| **39019342 (2024, Metabolism)** | Tanycit ERα KO/DREADD | NPY/LH baskılandı, KO obezleşti. |
| **35464310 (2022, Front Neurosci)** | NrCAM KO | Yapı değişti AMA metabolik sonuç **zayıf**. |

Sonuç: farklı kaynak **52 → 55**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7e99165ffeEacZvkhWfYVgXu) EPMC core taraması; üç PMID yeniden doğrulandı. Derleme/kompartman uyuşmazlığı/yedek adaylar elendi.

## 4. Kopru ve sınırlar
**BBB**, **hipotalamus**, **POMC-AgRP** ve **iştah** köprüleri; fruktoz ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (transsitoz karşı-yönü, metabolik null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare).

## 6. Dürüst kısıt
DREADD/genetik KO deneyseldir, öneri değil; grelin/estrogen taşınması fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA441 | VA442 |
|---|---|---|
| Kenar | 3579 | **3594** (+15) |
| Düğüm | 1305 | **1308** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
275 uygulamanın ardından rule 7, tanycit'i 'leptin taşıyıcısı' anlatısından çıkarıyor: aynı hücre grelini temizleyip oreksijenik etkiyi bitiriyor, östrojeni NPY'ye bağlıyor ve yapısının bozulması bile belirgin bir metabolik sonuç vermeyebiliyor.

## 9. VA44 → VA442 zinciri
VA44–VA441 → **VA442: tanycit 52→55 kaynağa çıkarıldı; 52-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va442_tanycit_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
