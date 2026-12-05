# VA304 — Mikroglia kaynakça çeşitlendi (5. tur); matris v240

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; yaşa bağlı ayrışma, metabolik bozukluk altında koruma ve mikrobiyota katmanı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA303-kanonik-v228.csv dosyasından sıfırdan hesaplandı. 28-kaynak katmanında **mikroglia** (44 kenar) vardı; hedef bu düğüm seçildi (son doğrudan hedef VA281'de 25→28 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va304.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42799071** (2026, Brain Behav Immun Health) | Jüvenil/erişkin sıçan HFD | Jüvenil BLA'da IL-1β/Iba-1+ reaktivite, D2R↑/dopamin turnover↓; erişkinde **moleküler nöroinflamasyon yok**; iki grubun hiperfajisi **benzer**. |
| **42575451** (2026, Brain Behav Immun) | RGS5 KO fare, 23 hafta HFD | Obezite/insulin direnci **sürdü** ama BBB kaçağı, mikroglial aktivasyon ve bellek bozukluğu **önlendi**. |
| **42884014** (2026, IJMS) | Orta yaşlı HFD fare + Akkermansia | Kilo artışı azaldı, hipokampal glial hiperaktivasyon/sitokinler baskılandı, sinaptik bütünlük korundu. |

Sonuç: farklı kaynak **28 → 31**; 16 kenar eklendi.

## 3. K5 — aleyhte arama

Sekiz ayrı sorgu: `microglia+obesity+hypothalamus`, `microglia+HFD+neuroinflammation`, `microglial activation+metabolic syndrome+not`.
- **42799071** nöroinflamasyon farkına karşın hiperfajinin benzer olduğunu bildirdi → `MEASUREMENT_ABSENT`.
- **42575451** metabolik bozukluk sürerken mikroglia/BBB/bellek sonlanımlarının düzeldiğini kaydetti → `MEASUREMENT_ABSENT`.
- 42722379, 43024513, 42997298, 42392258, 42440439, 42224300, 42457861, 42429375, 42942979 zaten grafikte; derlemeler/baskı öncesi kayıtlar elendi.

## 4. Kopru ve sınırlar

- **Yaşa bağlı ayrışma:** 42799071 jüvenil amigdalada aktif nöroinflamasyon, erişkinde yalnızca morfolojik değişim gösterdi → `mek:inflamasyon`, `mek:istah_davranis` köprüleri; benzer hiperfaji tek başına açıklayıcı değil.
- **Koruma altında kalan bozukluk:** 42575451 RGS5 silinmesi BBB ve mikroglia hasarını önledi ama obeziteyi düzeltmedi → `mek:BBB`, `mek:inflamasyon`, `mek:hipokampus` köprüleri ve `MEASUREMENT_ABSENT`.
- **Mikrobiyota:** 42884014 Akkermansia takviyesi hipokampal glial aktivasyonu baskıladı → `mek:bagirsak_beyin_ekseni`, `mek:hipokampus`, `mek:inflamasyon` köprüleri.
- **Beşli açık:** fare/sıçan, fruktoz verilmedi; insan + hipotalamus + mikroglia + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (benzer hiperfaji; metabolik bozukluk altında koruma) |
| Ö3 — beşli açık | **Tuttu** (fruktoz verilmedi) |
| Ö4 — hipotalamus/ARC/klinik | **Kısmen tuttu** (amigdala/hipokampus/BBB; hipotalamus bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | 10 adayın 10'u EPMC'de doğrulandı; 9'u zaten grafikte, derlemeler/baskı öncesi elendi |

## 6. Dürüst kısıt

Sıçan/fare modelleri; §A.4 korundu. RGS5 knockout ve Akkermansia takviyesi deneysel uygulamalardır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v240

| Ölçü | VA303 | VA304 |
|---|---|---|
| Kenar | 1853 | **1869** (+16) |
| Düğüm | 891 | **894** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 154186.0 > iştah 93068.3 > hipotalamus 73161.4 > leptin 42999.7 > inflamasyon 30988.6 > POMC-AgRP 27355.4.

## 8. AIKit iç-işleyiş bulgusu

137 uygulamanın ardından rule 7, mikroglia'yı tek bir 'obezitede zararlı nöroinflamasyon' anlatısından çıkarıyor: jüvenil amigdalada moleküler aktivasyon olurken hiperfaji aynı kalabiliyor, RGS5 kaybı metabolik bozukluk sürerken bariyeri ve belleği koruyor ve Akkermansia glial aktivasyonu baskılıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA304 zinciri

VA44–VA303 → **VA304: mikroglia 28→31 kaynağa çıkarıldı (yaşa bağlı ayrışma, RGS5 koruması, Akkermansia katmanı; BBB/iltihap/iştah/hipokampus/bağırsak-beyin köprüleri); 1869 kenar/894 düğüm; matris v240**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va304_mikroglia_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
