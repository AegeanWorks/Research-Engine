# VA262 — GLUT5 kaynakça çeşitlendi (5. tur); matris v198

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; koruyucu delesyon, gelişimsel transkripsiyon ve üreme ters yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA261-kanonik-v186.csv dosyasından sıfırdan hesaplandı. 22 kaynaklı mek grubunda **GLUT5** (30 kenar) vardı; hedef GLUT5 seçildi (son doğrudan hedef VA242). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va262.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41205649** (2026, Metabolism) | Fare, mikroglia'ya özgü Slc2a5 KO | İskemik beyin hasarı azaldı; PKM2 aracılı nöroprotektif mikroglia altpopulasyonları arttı. Model inme, obezite değil. |
| **38192641** (2024, Anim Cells Syst) | İnsan Caco-2BBE + fare | ChREBP, deksametazon kaynaklı GLUT5 mRNA artışı için gerekli; glukokortikoid ChREBP'i çekirdeğe taşıdı; 14 günlük yavrularda WT yanıt verdi, KO vermedi. |
| **39953803** (2025, Endocrinology) | Fare, Glut5 KO | Testis fruktozu düştü, yavru sayısı %30 azaldı, sperm motilitesi bozuldu; **androgen üretimi 3 kat arttı** (LH değişmedi). |

Sonuç: farklı kaynak **22 → 25**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Dört ayrı sorgu: `Slc2a5+microglia+deletion`, `Glut5 knockout+androgen`, `GLUT5+ChREBP+glucocorticoid`, `GLUT5+not+fructose+hypothalamus`.
- `Slc2a5+microglia+deletion` havuzunda **41205649** çıktı: delesyon koruyucu → `PARTIAL_MEASUREMENT`.
- `Glut5 knockout+androgen` havuzunda **39953803** çıktı: GLUT5 yokluğu üremeyi bozdu, 'GLUT5 her zaman kötüdür' varsayımı kırıldı.
- 41408829, 41224716, 42509861 ve 40500435 zaten grafikteydi; tekrar sayılmadı.

## 4. Kopru ve sınırlar

- **Mikroglia köprüsü:** 41205649 GLUT5'ı mikroglialarda doğrudan manipüle etti → `mek:mikroglia` düğümüne `EVIDENCE_LINK`.
- **ChREBP köprüsü:** 38192641 GLUT5 promoterini ChREBP aracılığıyla düzenledi → `mek:ChREBP` düğümüne `EVIDENCE_LINK`; gelişimsel dönem `TEMPORAL_CONTEXT`.
- **Üreme ters yönü:** 39953803 GLUT5 kaybının testis fruktozunu düşürüp doğurganlığı azalttığını ve androjeni artırdığını gösterdi; periferik üreme kompartmanı, merkeze aktarım yok (K12e).
- **Beşli açık:** insan + hipotalamus + GLUT5 + fruktoz + iştah/leptin hiçbir kayıtta bir arada değil.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC'de doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (41205649 koruyucu delesyon; 39953803 KO üremeyi bozdu) |
| Ö3 — beşli açık | **Tuttu** |
| Ö4 — bağırsak/tümör/perifer | **Tuttu** (mikroglia, bağırsak, testis; merkezi iştah devresi ölçülmedi) |
| En çok yanlış çıkması beklediğim Ö1 | Tuttu |
| Taban-oran (%30) | 7 adayın 7'si EPMC'de doğrulandı; 4'ü zaten grafikte |

## 6. Dürüst kısıt

Hayvan ve hücre modelleri; insan verisi yalnızca Caco-2 hattı. §A.4 korundu; glukokortikoid uygulaması deneysel, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v198

| Ölçü | VA261 | VA262 |
|---|---|---|
| Kenar | 1434 | **1442** (+8) |
| Düğüm | 765 | **768** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 127597.9 > iştah 62790.1 > hipotalamus 53848.4 > leptin 35775.0 > POMC-AgRP 23539.2 > inflamasyon 20695.4.

## 8. AIKit iç-işleyiş bulgusu

95 uygulamanın ardından rule 7, GLUT5 için üç farklı yönü aynı düğümde tutuyor: mikroglialarda koruyucu kayıp, bağırsakta gelişimsel indüksiyon, testislerde kayıp sonrası hasar ve hiperandrojenizm. Taşıyıcıyı 'kötü' ya da 'iyi' diye etiketlemek yerine bağlamı kenar tipiyle kaydediyor.

## 9. VA44 → VA262 zinciri

VA44–VA261 → **VA262: GLUT5 22→25 kaynağa çıkarıldı (mikroglial koruyucu delesyon, ChREBP-gelişimsel indüksiyon, testis KO ters yönü); 1442 kenar/768 düğüm; matris v198**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va262_glut5_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
