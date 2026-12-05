# VA402 — POMC-AgRP kaynakça çeşitlendi (91. tur); matris v338

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporu hem EPMC hem proje geneli 0-hit ile doğrulandı; üç null/karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA401-kanonik-v326.csv'den sıfırdan hesaplandı. 45-kaynak katmanında **POMC-AgRP** kaldı (son doğrudan VA368, 42→45). K13: scratch/k13-va402.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **17671657** (2007, J Clin Invest) | POMC/AgRP AMPKα2 KO | POMC KO obez, AgRP KO zayıf; glukoz yanıtı **yok**, leptin duyarlı. |
| **38395148** (2024, Mol Metab) | Kronik HFD POMC-Cre | Morfoloji/leptin elektrofizyolojisi **değişmedi**; POMC stimülasyonu yemeği **arttırdı**. |
| **41722850** (2026, Metabolism) | AgRP Gβγ manipülasyonu | İnhibisyon iştahı azalttı, aşırı ifade hipofaji/obezite yaptı. |

Sonuç: farklı kaynak **45 → 48**; 19 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd852d98affeX60NNR0YxlEOxP) EPMC core + proje geneli tekrar arama: üç PMID için 0 hit. Derleme/korelasyon/manipülasyonsuz adaylar elendi.

## 4. Kopru ve sınırlar
İki **AMPK**, üç **iştah/hipotalamus**, iki **leptin** köprüsü; merkezi fruktoz ölçümü yok (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (glukoz/morfoloji null'ları, POMC karşı-yönü), Ö3 TUTTU, Ö4 TUTTU (fare ARC).

## 6. Dürüst kısıt
Genetik KO/kemogenetik ve gallein deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v338
| Ölçü | VA401 | VA402 |
|---|---|---|
| Kenar | 3030 | **3049** (+19) |
| Düğüm | 1185 | **1188** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
235 uygulamanın ardından rule 7, POMC-AgRP'yi 'anoreksiyenik POMC / oreksiyenik AgRP' şemasından çıkarıyor: AMPK kaybı cinsiyet/vezire göre zıt fenotip veriyor, kronik HFD morfolojiyi değiştirmeden POMC uyarımını oreksiyenik yapıyor ve AgRP Gβγ çift yönlü kontrol ediyor.

## 9. VA44 → VA402 zinciri
VA44–VA401 → **VA402: POMC-AgRP 45→48 kaynağa çıkarıldı; 3049 kenar/1188 düğüm; matris v338**; 45-kaynak katmanı artık boş.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va402_pomc_agrp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
