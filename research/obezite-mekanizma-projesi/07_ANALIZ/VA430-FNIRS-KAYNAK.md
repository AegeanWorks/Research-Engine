# VA430 — fNIRS kaynakça çeşitlendi (119. tur); matris v366

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-9 alt-ajan raporu yeniden doğrulandı; oksi-Hb null'u ve nörovasküler karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA429-kanonik-v354.csv'den sıfırdan hesaplandı. 50-kaynak katmanında **fNIRS** vardı (son doğrudan VA414, 47→50). K13: scratch/k13-va430.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41156548 (2025, Nutrients)** | Glisemik indeks RCT | Glukoz değişti AMA prefrontal oksi-Hb **aynı**. |
| **40387835 (2025, J Appl Physiol)** | Metabolik sendrom, n-back | Nörovasküler kupplama azaldı. |
| **41704175 (2026, J Alzheimers Dis)** | T2DM-MCI, fNIRS | Hipoaktivasyon; tek hastalıklarda **fark yok**. |

Sonuç: farklı kaynak **50 → 53**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd805209cffe5fZ77iFZi4SwXZ) EPMC core taraması; üç PMID yeniden doğrulandı. VA414 kayıtları/protokol/derleme/TCD adaylar elendi.

## 4. Kopru ve sınırlar
Üç **CBF** köprüsü (görevle uyarılmış kortikal hemodinami); iştah/gıda-cue ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (oksi-Hb null'u, tek-hastalık null'u), Ö3 TUTTU, Ö4 TUTTU (insan PFC).

## 6. Dürüst kısıt
Kahvaltı/keton müdahaleleri deneyseldir, öneri değil; kortikal oksijenasyon merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA430 | VA430 |
|---|---|---|
| Kenar | 3410 | **3420** (+10) |
| Düğüm | 1269 | **1272** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
263 uygulamanın ardından rule 7, fNIRS'i 'glukoz değişince kortikal oksijenasyon da değişir' anlatısından çıkarıyor: glisemik manipülasyon yanıt vermiyor, metabolik sendrom kupplamayı zayıflatıyor ve birleşik hastalık tek hastalıklardan ayrışıyor.

## 9. VA44 → VA430 zinciri
VA44–VA429 → **VA430: fNIRS 50→53 kaynağa çıkarıldı; 50-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va430_fnirs_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
