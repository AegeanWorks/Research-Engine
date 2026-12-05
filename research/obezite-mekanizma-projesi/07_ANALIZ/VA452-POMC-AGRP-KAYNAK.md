# VA452 — POMC-AgRP kaynakça çeşitlendi (141. tur); matris v388

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-13 alt-ajan raporu yeniden doğrulandı; AgRP null'u ve VMH kontrolü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA451-kanonik-v376.csv'den sıfırdan hesaplandı. 54-kaynak katmanında **POMC-AgRP** vardı (son köprü VA444, 53→54). K13: scratch/k13-va452.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42829179 (2026, Metabolism)** | Astrosit EV → POMC | EV POMC mitokondrisini değiştirdi. |
| **40664708 (2025, Sci Rep)** | POMC/AgRP leptin KO | AgRP null; POMC silme yanıtı **sildi**. |
| **41951597 (2026, Nat Commun)** | AgRP birincil kirpik | Butirat anoreksiyası kirpiklere bağlı. |

Sonuç: farklı kaynak **54 → 57**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7d0723cffey6LbIdlvZhOUXs) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/derleme/klinik adaylar elendi.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, iki **iştah**, bir **leptin**, bir **bagirsak_beyin_ekseni** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (AgRP/VMH null'ları), Ö3 TUTTU, Ö4 TUTTU (fare ARC).

## 6. Dürüst kısıt
Genetik KO ve EV infüzyonu deneyseldir, öneri değil; butirat mikrobiyal kaynaklıdır ama fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA451 | VA452 |
|---|---|---|
| Kenar | 3701 | **3718** (+17) |
| Düğüm | 1335 | **1338** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
285 uygulamanın ardından rule 7, POMC-AgRP'yi 'iki karşıt iştah nöronu' anlatısından çıkarıyor: astrosit vezikülleri POMC'yu yeniden programlıyor, açlık HPA yanıtı POMC leptinine bağlı ve bağırsak butiratı AgRP kirpikleri üzerinden etki ediyor.

## 9. VA44 → VA452 zinciri
VA44–VA451 → **VA452: POMC-AgRP 54→57 kaynağa çıkarıldı; 54-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va452_pomc_agrp_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
