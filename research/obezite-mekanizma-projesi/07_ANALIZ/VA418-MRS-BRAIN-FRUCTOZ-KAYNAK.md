# VA418 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (107. tur); matris v354

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-7 alt-ajan raporu yeniden doğrulandı; fruktoz-özgülük sınırı açıkça korundu.

## 1. Denetim ve hedef seçimi
Denetim VA415-kanonik-v342.csv'den sıfırdan hesaplandı. 48-kaynak katmanında **MRS_BRAIN_FRUCTOZ** vardı (son doğrudan VA401, 45→48). K13: scratch/k13-va418.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **26993070** (2016, Diabetes) | Tip1 DM, hipoglisemi klamp, 1H-MRS | Beyin laktatı IAH grubunda **düştü**. |
| **32306383** (2020, J Neurochem) | Sıçan korteks perfüzyon + MRS | MRS değişimi perfüzyondan **önce** başladı. |
| **20389303** (2010, J Cereb Blood Flow Metab) | İnsan, 31P-MRS | PCr/ATP BMI ile ters orantılı; klamp etkisiz. |

Sonuç: farklı kaynak **48 → 51**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd825211dffejTF12H72tmDh7c) EPMC core taraması; üç PMID yeniden doğrulandı. Fruktoz-özgül MRS birincilleri zaten grafikte; karaciğer/ex-vivo/derleme adaylar elendi.

## 4. Kopru ve sınırlar
Köprüler yalnızca doğrudan ölçülen **PET_beyin_metabolizma** ve **CBF**'ye kuruldu. **Hiçbir kayıt beyin fruktozunu ölçmedi** — bu yüzden üçü de PARTIAL_MEASUREMENT + MEASUREMENT_ABSENT ile tutuldu (beşli açık, K12e korundu).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (laktat karşı-yönü, klamp null'u), Ö3 TUTTU (fruktoz ölçümü yok), Ö4 TUTTU (insan/sıçan beyin spektroskopisi).

## 6. Dürüst kısıt
Hipoglisemi klamp deneyseldir, öneri değil; laktat/PCr sinyali fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v354
| Ölçü | VA415 | VA418 |
|---|---|---|
| Kenar | 3254 | **3268** (+14) |
| Düğüm | 1233 | **1236** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
251 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'un 'beyin fruktozunu ölçen yöntem' anlatısını doğrulayamıyor: grafikteki fruktoz-özgül çalışmalar dışında kalan spektroskopi literatürü laktat, glutamin ve yüksek enerjili fosfatları ölçüyor; bu yüzden düğüm büyürken fruktoz iddiası genişlemiyor.

## 9. VA44 → VA418 zinciri
VA44–VA415 → **VA418: MRS_BRAIN_FRUCTOZ 48→51 kaynağa çıkarıldı; 3268 kenar/1236 düğüm; matris v354**; 48-kaynak katmanında 2 düğüm kaldı.

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va418_mrs_brain_fruktoz_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
