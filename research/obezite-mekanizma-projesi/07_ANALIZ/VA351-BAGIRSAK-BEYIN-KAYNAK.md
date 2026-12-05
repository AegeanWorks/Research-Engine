# VA351 — bagirsak_beyin_ekseni kaynakça çeşitlendi (40. tur); matris v287

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; L-hücre FFAR2, 3MI sinerjisi ve mikrobiyom tüketimi ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA350-kanonik-v275.csv dosyasından sıfırdan hesaplandı. 36-kaynak katmanında **bagirsak_beyin_ekseni** (54 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk; son doğrudan hedef VA333'te 33→36 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va351.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41844830** (2026, Commun Biol) | İnsan L hücresi + fare organoid | Butirat/FFAR2 PYY-yanlı profil; **dynamin internalizasyonu gerekli değil**; AZ-1729 artırdı. |
| **42836611** (2026, Microbiol Spectr) | Sepsis fare + dışkı transplantı | E. coli 3MI **tek başına etkisiz**, LPS ile sinerjiyle mikroglial NLRP3'ü artırdı. |
| **43034459** (2026, Food Sci Nutr) | CUMS fare + ORPH | Davranış iyileşti; mikrobiyom tüketimi/TPH-SphK blokaji etkiyi **zayıflattı**. |

Sonuç: farklı kaynak **36 → 39**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `gut-brain axis+obesity+mice+vagus+KO`, `microbiota-gut-brain+not+obesity+human trial`, `gut-brain axis+fructose+liver+mice`; FMT/vagus/SCFA aramaları.
- **42836611** 3MI'nın tek başına iltihap yapmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **43034459** mikrobiyom tüketiminin faydayı azalttığını verdi → karşı-yön.
- **41844830** sinyalin reseptör internalizasyonu olmadan çalıştığını gösterdi → karşı-yön.
- 42942979, 42883860, 40837338, 42195997, 42662784 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **L hücresi:** 41844830 bağırsak metabolitinin GLP-1/PYY yoluyla merkezi iştah kontrolüne bağlandığını gösterdi → `mek:istah_davranis` köprüsü.
- **3MI:** 42836611 mikrobiyal metabolitin konak sinyaliyle birlikte gerektiğini verdi → `MEASUREMENT_ABSENT` + iltihap/mikroglia köprüleri.
- **ORPH:** 43034459 etkinin mikrobiyom bağımlılığını gösterdi → `PARTIAL_MEASUREMENT` + iltihap köprüsü.
- **Beşli açık:** insan L hücresi ve fare GBA modelleri; fruktoz aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (3MI null'u; mikrobiyom tüketimi; internalizasyon yok) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — bağırsak/mikrobiyom/vagus | **Kısmen tuttu** (L hücresi, mikrobiyal metabolit; vagus doğrudan ölçülmedi) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 5'i zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan L hücresi ve fare modelleri; §A.4 korundu. AZ-1729, dışkı transplantı ve ORPH deneysel uygulamalardır, öneri değil; 42836611 sepsis modelidir, obezite iddiası taşımaz. Ledger'a yazılmadı.

## 7. Graf ve matris v287

| Ölçü | VA350 | VA351 |
|---|---|---|
| Kenar | 2391 | **2405** (+14) |
| Düğüm | 1032 | **1035** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 197358.9 > iştah 126212.8 > hipotalamus 96115.6 > leptin 50197.5 > inflamasyon 46680.6 > CBF 33954.4.

## 8. AIKit iç-işleyiş bulgusu

184 uygulamanın ardından rule 7, bağırsak-beyni eksenini tek bir 'mikrobiyom-iştah hattı' anlatısından çıkarıyor: butirat L hücresini yeniden programlıyor, microbial 3MI ancak konak sinyaliyle iltihabı artırıyor ve bir müdahalenin etkisi mikrobiyom tüketilince kayboluyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA351 zinciri

VA44–VA350 → **VA351: bagirsak_beyin_ekseni 36→39 kaynağa çıkarıldı (L-hücre FFAR2, 3MI sinerjisi, mikrobiyom tüketimi; iştah/iltihap/mikroglia köprüleri); 2405 kenar/1035 düğüm; matris v287**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va351_bagirsak_beyin_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
