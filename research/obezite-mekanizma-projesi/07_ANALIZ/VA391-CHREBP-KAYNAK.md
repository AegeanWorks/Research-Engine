# VA391 — ChREBP kaynakça çeşitlendi (80. tur); matris v327

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporu ana oturumda yeniden doğrulandı; steatoz-IR ayrışması karşı-yön olarak tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA390-kanonik-v315.csv'den sıfırdan hesaplandı. 43-kaynak katmanında **ChREBP** vardı; hedef ChREBP seçildi (son doğrudan hedef VA373'te 40→43). K13 ön-kaydı: scratch/k13-va391.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **22546860** (2012, J Clin Invest) | ChREBP KO fare + insan NASH | Steatoz arttı **AMA** insulin duyarlılığı korundu/iyileşti (karşı-yön). |
| **23443556** (2013, Nat Commun) | İnsan WAT/liver | DNL dokusal olarak zıt; bariatrik kilo kaybı WAT DNL'yi geri döndürdü. |
| **29153407** (2018, Cell Metab) | Soğuk BAT, insan Ucp1 korelasyonu | AKT2-ChREBPβ DNL'yi artırdı. |

Sonuç: farklı kaynak **43 → 46**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Alt-ajan (explore) EPMC core taraması ve ana oturum EXT_ID doğrulaması. 32214246 ChREBP ölçmediği, 30605676 ChREBP içermediği, 29335275 zaten grafikte olduğu için elendi.

## 4. Kopru ve sınırlar

- Üç kaynak da DNL köprüsü taşıyor; merkezi hipotalamik ölçüm yok (K12e).

- Beşli açık: insan+hipotalamus+ChREBP+fruktoz+iştah/leptin bir arada yok.

## 5. K13 sonucu

Ö1 TUTTU (3 yeni birincil), Ö2 TUTTU (steatoz-IR ayrışması), Ö3 TUTTU (merkezi ölçüm yok), Ö4 TUTTU (karaciğer/BAT/insan).

## 6. Dürüst kısıt

Aşırı ChREBP ifadesi ve soğuk adaptasyonu deneysel uygulamalardır, öneri değil; insan biyopsi korelasyonları nedensel değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v327

| Ölçü | VA390 | VA391 |
|---|---|---|
| Kenar | 2886 | **2897** (+11) |
| Düğüm | 1152 | **1155** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu

224 uygulamanın ardından rule 7, ChREBP'i 'steatoz = insulin direnci' varsayımından çıkarıyor: ChREBP artışı steatozu artırırken glucose toleransını iyileştiriyor, insan WAT/liver DNL zıt yönlerde değişiyor ve soğuk BAT'ta AKT2-ChREBPβ yolu açılıyor.

## 9. VA44 → VA391 zinciri

VA44–VA390 → **VA391: ChREBP 43→46 kaynağa çıkarıldı; 2897 kenar/1155 düğüm; matris v327**; 43-kaynak katmanında 3 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va391_chrebp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
