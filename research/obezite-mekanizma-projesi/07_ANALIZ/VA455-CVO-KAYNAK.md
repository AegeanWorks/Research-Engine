# VA455 — CVO kaynakça çeşitlendi (144. tur); matris v391

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-14 alt-ajan raporu yeniden doğrulandı; susamlik/tuz ayrımı ve kilo null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA454-kanonik-v379.csv'den sıfırdan hesaplandı. 55-kaynak katmanında **CVO** vardı (son doğrudan VA439, 52→55). K13: scratch/k13-va455.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38064571 (2024, Diabetes)** | Area postrema GFRAL | Glukoz düzeldi AMA kilo/iştah **aynı**. |
| **32005766 (2020, J Neurosci)** | OVLT optogenetik | Susamlik var, tuz iştahı **yok**. |
| **40059655 (2025, Am J Physiol)** | HFD + dehidrasyon | Bobinek SFO aktivasyonu, AT1'e bağlı. |

Sonuç: farklı kaynak **55 → 58**; 20 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7b65dc7ffe8ORWUbyNKNM4qI) EPMC core taraması; üç PMID yeniden doğrulandı. Derleme/uyumsuz uç noktalı adaylar elendi.

## 4. Kopru ve sınırlar
Üç **BBB**, iki **hipotalamus**, üç **iştah/susamlik** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan CVO).

## 6. Dürüst kısıt
İnfüzyon/optogenetik deneyseldir, öneri değil; susamlik fruktoz/iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA454 | VA455 |
|---|---|---|
| Kenar | 3744 | **3764** (+20) |
| Düğüm | 1344 | **1347** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
288 uygulamanın ardından rule 7, CVO'yu 'tuz ve su dengesi sensörü' anlatısından çıkarıyor: area postrema glukozu kilodan bağımsız yönetiyor, OVLT susamlik ile tuz iştahını ayırıyor ve obezitenin dehidrasyon yanıtı AT1'e kayıyor.

## 9. VA44 → VA455 zinciri
VA44–VA454 → **VA455: CVO 55→58 kaynağa çıkarıldı; 55-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va455_cvo_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
