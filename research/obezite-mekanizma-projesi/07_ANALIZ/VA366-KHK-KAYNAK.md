# VA366 — KHK kaynakça çeşitlendi (55. tur); matris v302

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; doğrudan etki null'u ve KHK kaybının zararlı olduğu karşı-yönler ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA365-kanonik-v290.csv dosyasından sıfırdan hesaplandı. 39-kaynak katmanında **KHK** (73 kenar) vardı; hedef KHK seçildi (alfabetik ilk; son doğrudan hedef VA348'de 36→39 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va366.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **39633044** (2024, Nature) | Fare tümör + hepatosit KHK-C | Fruktoz tümörü **artırdı**; kanser hücreleri KHK-C ifade etmedi, inhibitörün doğrudan etkisi **yok**. |
| **41138206** (2025, Am J Physiol) | HepG2, GAN fare, insan MASLD biyopsisi | KHK kaybı IRE1α adaptasyonunu bozdu, PERK-CHOP apoptozuna kaydırdı. |
| **32694791** (2020, Nat Metab) | Bağırsak KHK-C KO/fazla ifade fare | Bağırsakta KHK-C silinmesi karaciğer steatozunu **artırdı**; ifade korudu. |

Sonuç: farklı kaynak **39 → 42**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `ketohexokinase+inhibitor+fructose+mice+liver`, `KHK+KO+fructose+kidney`, `KHK-A+isoform+metabolic`; ayrı K5 no-effect/not-required/worsens sorguları.
- **39633044** inhibitörün kanser hücrelerinde doğrudan etkisiz olduğunu kaydetti → `MEASUREMENT_ABSENT`.
- **41138206** ve **32694791** KHK kaybının zararlı olduğunu verdi → karşı-yön.
- 43019150, 41555787, 42336330, 41214144, 42664326, 36822479, 37230214 zaten grafikte; derlemeler/önbaskılar elendi.

## 4. Kopru ve sınırlar

- **DNL:** 39633044 hepatosit kaynaklı LPC'lerin tümör zarı sentezine girmesini verdi → DNL köprüsü.
- **Fruktoz/ER:** 41138206 KHK'nin fruktoz akışını ve ER proteostazını birlikte yönettiğini gösterdi → fruktoz köprüsü.
- **Bağırsak:** 32694791 bağırsak KHK-C'nin karaciğeri fruktoz taşmasından koruduğunu kaydetti → fruktoz/DNL/bağırsak-beyin köprüleri.
- **Beşli açık:** fare tümör/karaciğer modelleri ve insan biyopsileri; hipotalamus + KHK + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (doğrudan etki null'u; iki koruyucu-KHK karşı-yönü) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — karaciğer/böbrek/bağırsak | **Tuttu** (karaciğer/bağırsak/tümör; böbrek bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare tümör/karaciğer modelleri ve insan MASLD biyopsileri; §A.4 korundu. KHK inhibitörü deneysel uygulamadır, öneri değil; tümör bulgusu kanser biyolojisidir, obezite tedavisi iddiası değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v302

| Ölçü | VA365 | VA366 |
|---|---|---|
| Kenar | 2574 | **2588** (+14) |
| Düğüm | 1077 | **1080** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 215019.8 > iştah 137320.8 > hipotalamus 102349.4 > inflamasyon 52515.4 > leptin 51993.9 > CBF 38241.6.

## 8. AIKit iç-işleyiş bulgusu

199 uygulamanın ardından rule 7, KHK'i tek bir 'fruktozu yakıp steatoz yaratán enzim' anlatısından çıkarıyor: tümör büyümesi hepatosit kaynaklı lipitlerle oluyor, KHK kaybı hepatosit ER dengesini bozuyor ve bağırsak KHK-C'si karaciğeri koruyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA366 zinciri

VA44–VA365 → **VA366: KHK 39→42 kaynağa çıkarıldı (hepatosit-tümör lipit transferi, ER proteostaz karşı-yönü, bağırsak koruması; DNL/fruktoz/bağırsak köprüleri); 2588 kenar/1080 düğüm; matris v302**; 39-kaynak katmanında 5 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va366_khk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
