# VA433 — NG2_glia kaynakça çeşitlendi (122. tur); matris v369

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-10 alt-ajan raporu yeniden doğrulandı; global/OPC karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA432-kanonik-v357.csv'den sıfırdan hesaplandı. 50-kaynak katmanında **NG2_glia** vardı (son doğrudan VA413, 47→50). K13: scratch/k13-va433.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41781676** (2026, Nat Aging) | ACSS2 OPC + asetat | OPC havuzu korundu, miyelin düzeldi. |
| **31585093** (2019, Cell Stem Cell) | Metformin/oruç, yaşlı OPC | Diferansiyasyon ve remiyelinasyon geri döndü. |
| **22295099** (2012, PLoS One) | Global vs OPC-özgü NG2 KO | Global obez, OPC-özgü zayıf (ters-yön). |

Sonuç: farklı kaynak **50 → 53**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7f9082affet3hxDQ816Sbgla) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/NG2-GFAP karışık/metabolik uç noktasız adaylar elendi.

## 4. Kopru ve sınırlar
**DNL** (asetil-CoA) ve **AMPK** köprüleri; kompartman farkı ayrı kenarla tutuldu.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/rodent OPC).

## 6. Dürüst kısıt
Asetat/metformin/genetik KO deneyseldir, öneri değil; OPC sonucu merkezi iştah iddiası değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA432 | VA433 |
|---|---|---|
| Kenar | 3450 | **3462** (+12) |
| Düğüm | 1278 | **1281** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
266 uygulamanın ardından rule 7, NG2_glia'yı 'tek bir miyelin hücresi' anlatısından çıkarıyor: metabolik enzim OPC havuzunu belirliyor, metformin yaşlı hücreleri gençleştiriyor ve aynı genin silinmesi kompartmana göre obezite ya da zayıflık veriyor.

## 9. VA44 → VA433 zinciri
VA44–VA432 → **VA433: NG2_glia 50→53 kaynağa çıkarıldı; 50-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va433_ng2_glia_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
