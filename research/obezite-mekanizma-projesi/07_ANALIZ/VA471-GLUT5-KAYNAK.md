# VA471 — GLUT5 kaynakça çeşitlendi (160. tur); matris v407

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-16 alt-ajan raporu yeniden doğrulandı; GLUT5 blokaj null'u ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA470-kanonik-v395.csv'den sıfırdan hesaplandı. GLUT5 katmanındaydı (son doğrudan VA450). K13: scratch/k13-va471.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38257088 (2024, Nutrients)** | Yüksek sükroz + miglitol | Bağırsak GLUT5 mRNA arttı. |
| **36049163 (2022, Neuroreport)** | Mikroglia GLUT5 blokajı | Blokaj etkisiz (null). |
| **36454516 (2023, Clin Transl Oncol)** | Akciğer kanseri GLUT5 | KO metastazı durdurdu. |

Sonuç: farklı kaynak **58 → 61**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd79811d9ffekASN0w7MEukYOY) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (blokaj null'u), Ö3 TUTTU, Ö4 TUTTU (fare/hücre).

## 6. Dürüst kısıt
Diyet ve genetik müdahaleler deneyseldir, öneri değil; mRNA merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA470 | VA471 |
|---|---|---|
| Kenar | 3987 | **3998** (+11) |
| Düğüm | 1392 | **1395** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
304 uygulamanın ardından rule 7, GLUT5'i 'fruktoz emiliminin zorunlu taşıyıcısı' anlatısından çıkarıyor: diyet ifadesini artırıyor ama blokaj bir merkezi yanıtı değiştirmiyor ve tümörde kazanım/kayıp metastazı yönetiyor.

## 9. VA44 → VA471 zinciri
VA44–VA470 → **VA471: GLUT5 kaynağa çıkarıldı; 58-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va471.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
