# VA459 — AMPK kaynakça çeşitlendi (148. tur); matris v395

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-14 alt-ajan raporu yeniden doğrulandı; AMPK karşı-yönü ve ölçüm null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA458-kanonik-v383.csv'den sıfırdan hesaplandı. 56-kaynak katmanında **AMPK** vardı (son doğrudan VA427, 50→56). K13: scratch/k13-va459.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42100877 (2026, JCI Insight)** | TBK1 AMPK freni | TBK1 silme açlık AMPK'ını artırdı. |
| **42665093 (2026, J Biol Chem)** | Karaciğer SCD1 | Yeme azaldı AMA beyin p-AMPK azaldı. |
| **42952798 (2026, Front Nutr)** | D-allulose + dorsomorphin | İnhibitör faydayı **engellemedi**; AMPK ölçülmedi. |

Sonuç: farklı kaynak **56 → 59**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7b53b34ffe2n6C3Tcp9c4v9P) EPMC core taraması; üç PMID yeniden doğrulandı. Derleme/zaten grafikteki adaylar elendi.

## 4. Kopru ve sınırlar
İki **DNL**, bir **iştah**, bir **hipotalamus** köprüsü; AMPK aktivitesi bir kayıtta doğrudan ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/balık/sıçan).

## 6. Dürüst kısıt
Genetik KO ve ilaç deneyseldir, öneri değil; dorsomorphin AMPK ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA458 | VA459 |
|---|---|---|
| Kenar | 3809 | **3822** (+13) |
| Düğüm | 1356 | **1359** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
292 uygulamanın ardından rule 7, AMPK'ı 'aktivasyonu her zaman iyi enerji sensörü' anlatısından çıkarıyor: TBK1 freni açlık yanıtını sınırlıyor, karaciğer SCD1 yeme azaltırken beyin AMPK'ını düşürüyor ve inhibitör faydayı engellemiyor.

## 9. VA44 → VA459 zinciri
VA44–VA458 → **VA459: AMPK 56→59 kaynağa çıkarıldı; 56-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va459_ampk_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
