# VA429 — ChREBP kaynakça çeşitlendi (118. tur); matris v365

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-9 alt-ajan raporu yeniden doğrulandı; termogenez null'u ve karaciğer karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA428-kanonik-v353.csv'den sıfırdan hesaplandı. 50-kaynak katmanında **ChREBP** vardı (son köprü VA412, 49→50). K13: scratch/k13-va429.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35152269 (2022, Int J Obes)** | BAT ChREBP KO | DNL düştü AMA sıcaklık/termogenez **değişmedi**. |
| **40055186 (2025, Am J Physiol Cell Physiol)** | FBP1 KO karaciğer | ChREBP steatoz yaptı AMA karaciğeri korudu. |
| **39091296 (2024, Anim Nutr)** | Tavuk iskelet kası, %10 fruktoz | ChREBP DNL ile kas içi yağı artırdı. |

Sonuç: farklı kaynak **50 → 53**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd80539d3ffejq6JYqk9ihZ6Qu) EPMC core taraması; üç PMID yeniden doğrulandı. Zaten grafikteki/in-siliko/derleme adaylar elendi.

## 4. Kopru ve sınırlar
Üç **DNL** köprüsü, bir **fruktoz** köprüsü; hipotalamus/leptin ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (termogenez null'u, karaciğer karşı-yönü), Ö3 TUTTU, Ö4 TUTTU (fare/tavuk).

## 6. Dürüst kısıt
Genetik KO ve fruktoz yüklemesi deneyseldir, öneri değil; DNL ölçümü merkezi iştah iddiası değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA429 | VA429 |
|---|---|---|
| Kenar | 3397 | **3410** (+13) |
| Düğüm | 1266 | **1269** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
262 uygulamanın ardından rule 7, ChREBP'i 'fruktozun yağ sentezini açan tek anahtar' anlatısından çıkarıyor: kahverengi yağda DNL için gerekli ama ısı üretimi için değil, karaciğerde yağlandırırken koruyucu ve iskelet kasında fruktozla birlikte çalışıyor.

## 9. VA44 → VA429 zinciri
VA44–VA428 → **VA429: ChREBP 50→53 kaynağa çıkarıldı; 50-kaynak katmanında 6 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va429_chrebp_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
