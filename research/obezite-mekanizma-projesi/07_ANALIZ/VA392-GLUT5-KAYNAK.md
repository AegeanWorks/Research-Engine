# VA392 — GLUT5 kaynakça çeşitlendi (81. tur); matris v328

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; alt-ajan raporu EXT_ID ile yeniden doğrulandı; üç karşı-yön/null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA391-kanonik-v316.csv'den sıfırdan hesaplandı. 43-kaynak katmanında **GLUT5** vardı; hedef GLUT5 (son doğrudan hedef VA374'te 42→45). K13: scratch/k13-va392.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **27056716** (2016, Schizophr Bull) | GLUT5-null fare + clozapin | Kilo kazanımı KO'da **yok**; intestinal GLUT5 ifadesi değişmedi. |
| **34133236** (2021, Am J Physiol GI) | Glut5 KO + fruktozlu kolit | KO koliti **kötüleştirdi** (karşı-yön); insan Crohn verisi. |
| **34687200** (2022, J Nutr) | NTS Glut5 shRNA, sıçan | NTS knockdown hipertansiyonu **azalttı**. |

Sonuç: farklı kaynak **43 → 46**; 15 kenar eklendi.

## 3. K5 — aleyhte arama

Alt-ajan (ses_dd8874bdbffeXB04AiYhgPkYcN) EPMC core taraması; üç PMID ana oturumda EXT_ID ile yeniden doğrulandı. 35806073 zaten grafikte, 43093680 derleme, 42277625 GLUT1 odaklı, 29017895'te GLUT5 manipüle edilmedi.

## 4. Kopru ve sınırlar

- Üç kaynak da **fruktoz** köprüsü; 27056716 ayrıca **KHK** köprüsü.

- Beşli açık: insan+hipotalamus+GLUT5+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

Ö1 TUTTU (3 yeni birincil), Ö2 TUTTU (KO koruması/kötüleşmesi, ifade null'u), Ö3 TUTTU, Ö4 TUTTU (bağırsak/kolon/NTS).

## 6. Dürüst kısıt

Hayvan modelleri ve insan Crohn dokusu; shRNA/ilaç uygulamaları deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v328

| Ölçü | VA391 | VA392 |
|---|---|---|
| Kenar | 2897 | **2912** (+15) |
| Düğüm | 1155 | **1158** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu

225 uygulamanın ardından rule 7, GLUT5'i tek bir 'fruktoz emilim taşıyıcısı' anlatısından çıkarıyor: ilaç kilo kazanımı taşıyıcıya bağlı ama ifadesi değişmiyor, taşıyıcı kaybı koliti kötüleştiriyor ve beyinsapı nakavtı basıncı düşürüyor.

## 9. VA44 → VA392 zinciri

VA44–VA391 → **VA392: GLUT5 43→46 kaynağa çıkarıldı; 2912 kenar/1158 düğüm; matris v328**; 43-kaynak katmanında 2 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va392_glut5_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
