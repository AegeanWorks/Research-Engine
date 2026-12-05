# VA439 — CVO kaynakça çeşitlendi (128. tur); matris v375

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-11 alt-ajan raporu yeniden doğrulandı; lizozomal karşı-yön ve metabolik null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA438-kanonik-v363.csv'den sıfırdan hesaplandı. 52-kaynak katmanında **CVO** vardı (son doğrudan VA422, 49→52). K13: scratch/k13-va439.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39612642 (2024, BBRC)** | 48 saat açlık, SFO Nav1.3 | Açlık SFO uyarılabilirliğini azalttı. |
| **39705721 (2025, Am J Physiol)** | 2K1C + OVLT lezyonu | Polidipsi ve pressör yanıt azaldı. |
| **41438692 (2026, Biochem Biophys Rep)** | SFO prosaposin birikimi | Polidipsi; lizozomal colokalizasyon **azaldı**. |

Sonuç: farklı kaynak **52 → 55**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7e9e397ffeLoqTiblTL1jl5o) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/Comment/Calcr adaylar elendi.

## 4. Kopru ve sınırlar
Üç **BBB**, üç **iştah/susamlik** ve bir **hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare CVO).

## 6. Dürüst kısıt
OVLT lezyonu ve genetik model deneyseldir, öneri değil; susamlik fruktoz/iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA438 | VA439 |
|---|---|---|
| Kenar | 3529 | **3545** (+16) |
| Düğüm | 1296 | **1299** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
272 uygulamanın ardından rule 7, CVO'yu 'sabit osmotik sensör' anlatısından çıkarıyor: açlık SFO'nun sodyum kanalını yeniden programlıyor, OVLT lezyonu tuz dışı hipertansiyonda bile işe yarıyor ve hücre içi taşıma hatası polidipsiye yol açıyor.

## 9. VA44 → VA439 zinciri
VA44–VA438 → **VA439: CVO 52→55 kaynağa çıkarıldı; 52-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va439_cvo_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
