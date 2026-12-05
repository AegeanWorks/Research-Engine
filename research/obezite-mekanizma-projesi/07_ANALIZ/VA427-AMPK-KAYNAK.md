# VA427 — AMPK kaynakça çeşitlendi (116. tur); matris v363

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-9 alt-ajan raporu yeniden doğrulandı; pAMPK yönü dokuya göre ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA426-kanonik-v351.csv'den sıfırdan hesaplandı. 50-kaynak katmanında **AMPK** vardı (son köprü VA417, 49→50). K13: scratch/k13-va427.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41220189 (2025, J Neuroendocrinol)** | HFD fare + metformin | Hipotalamik pAMPK arttı, metformin geri döndürdü. |
| **42332016 (2026, Int J Obes)** | LY6D / GRB2-AMPK-SREBP1 | AMPK fosforilasyonu düştü, DNL arttı. |
| **42913361 (2026, J Diabetes Complicat)** | Fruktoz-STZ sıçan kas | pAMPK arttı AMA bu **katabolik** kayıpla ilişkili. |

Sonuç: farklı kaynak **50 → 53**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd8057489ffer71I5DL7pYdvZD) EPMC core taraması; üç PMID yeniden doğrulandı. In-vito/tümör/docking/derleme adaylar elendi.

## 4. Kopru ve sınırlar
**hipotalamus/iştah/leptin**, **DNL/leptin** ve **fruktoz** köprüleri; dokuya özgü yönler ayrı tutuldu.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (pAMPK karşı-yönü), Ö3 TUTTU, Ö4 TUTTU (fare/insan/sıçan).

## 6. Dürüst kısıt
Metformin ve LY6D manipülasyonu deneyseldir, öneri değil; fruktoz-STZ modeli merkezi iştah iddiası değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA427 | VA427 |
|---|---|---|
| Kenar | 3375 | **3389** (+14) |
| Düğüm | 1260 | **1263** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
260 uygulamanın ardından rule 7, AMPK'ı 'tek bir enerji düzeltici anahtar' anlatısından çıkarıyor: obez hipotalamusta pAMPK yüksek, karaciğerde LY6D AMPK'ı baskılayıp yağ üretiyor ve diyabetik kasta AMPK aktivasyonu kayıpla birlikte görülüyor.

## 9. VA44 → VA427 zinciri
VA44–VA426 → **VA427: AMPK 50→53 kaynağa çıkarıldı; 50-kaynak katmanında 8 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va427_ampk_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
