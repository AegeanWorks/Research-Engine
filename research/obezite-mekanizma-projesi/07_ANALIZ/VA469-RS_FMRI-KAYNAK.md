# VA469 — RS_fMRI kaynakça çeşitlendi (158. tur); matris v405

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-16 alt-ajan raporu yeniden doğrulandı; karaciğer yağı null'u ve DC/ReHo ayrışması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA468-kanonik-v393.csv'den sıfırdan hesaplandı. RS_fMRI katmanındaydı (son doğrudan VA453). K13: scratch/k13-va469.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42483871 (2026, Diabetes Obes Metab)** | MASLD + ASL/ReHo | Sertlik bağlantıyı izledi, yağ null. |
| **41539532 (2026, Appetite)** | Çocuk, duygusal az yeme | Az hata ama yavaş tepki. |
| **41792102 (2026, Transl Psychiatry)** | Anoreksi, dinlenme FC | DC arttı, ReHo aynı. |

Sonuç: farklı kaynak **57 → 60**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd79870b1ffepXi09mMDLm4j0D) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Bir **CBF**, iki **iştah** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel FC nedensellik kurmaz; referans PET kişiye özel değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA468 | VA469 |
|---|---|---|
| Kenar | 3959 | **3970** (+11) |
| Düğüm | 1386 | **1389** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
302 uygulamanın ardından rule 7, RS_fMRI'i 'obezitede tek bağlantı değişimi' anlatısından çıkarıyor: karaciğer sertliği yağdan daha güçlü ilişkileniyor, çocukluk iştah davranışı zıt performans veriyor ve anorekside DC ile ReHo ayrışıyor.

## 9. VA44 → VA469 zinciri
VA44–VA468 → **VA469: RS_fMRI kaynağa çıkarıldı; 58-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va469.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
