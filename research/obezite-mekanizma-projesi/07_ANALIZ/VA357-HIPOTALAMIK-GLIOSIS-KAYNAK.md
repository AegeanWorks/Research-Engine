# VA357 — hipotalamik_gliosis kaynakça çeşitlendi (46. tur); matris v293

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; mikroglia KO karşı-yönü, volumetrik null ve amiloid null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA356-kanonik-v281.csv dosyasından sıfırdan hesaplandı. 37-kaynak katmanında **hipotalamik_gliosis** (72 kenar) vardı; hedef bu düğüm seçildi (alfabetik ilk; son doğrudan hedef VA339'te 34→37 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va357.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42805954** (2026, Nat Commun) | Fare PVH mikroglia ALKBH5 KO | Sempatik aktivasyon/bej yağlaşma **arttı**; yaşlanmada korudu. |
| **41914665** (2026, Sleep) | NT1 hastaları, 3T hipotalamus volumetri | Hipotalamik hacim azaldı **AMA** gliosis doğrudan ölçülmedi; postmortem değişken. |
| **43027279** (2026, Cells) | Tg2576 fare, IL-6 eksikliği | Gliosis ölçüldü; dolaşan Aβ yüksek **AMA** beyinde plak yok; kısmi kurtarma. |

Sonuç: farklı kaynak **37 → 40**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `hypothalamic+GFAP+gliosis+obesity+mice`, `hypothalamic+astrocyte+inflammation+not+food intake`, `arcuate+gliosis+fructose+mice`; KO/volumetri aramaları.
- **42805954** mikroglia KO'sunun faydalı olduğunu verdi → karşı-yön.
- **41914665** gliosis ölçümü olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **43027279** dolaşan Aβ'ya karşın beyin amiloidi olmadığını gösterdi → `MEASUREMENT_ABSENT`.
- 42997298, 42985128, 41748769, 40741982, 40304241, 41065953, 40240914 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **PVH mikroglia:** 42805954 mikroglia epigenetiğini sempatik/adipoz yanıta bağladı → hipotalamus/mikroglia köprüleri.
- **NT1:** 41914665 hipotalamik atrofiyi gösterdi ama gliosis ölçmedi → `MEASUREMENT_ABSENT` + hipotalamus köprüsü.
- **AD modeli:** 43027279 gliosis ve IL-6'yı ölçtü; hipotalamik-özgül değil, kapsam sınırı belirtildi → iltihap köprüsü.
- **Beşli açık:** insan NT1, fare PVH/AD; fruktoz + iştah/leptin aynı protokolde yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (mikroglia KO faydası; gliosis ölçüm null'u; amiloid null'u) |
| Ö3 — beşli açık | **Tuttu** (fruktoz/leptin bir arada yok) |
| Ö4 — hayvan hipotalamusu | **Kısmen tuttu** ( fare PVH/insan NT1; AD modeli hipotalamik-özgül değil) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan volumetri ve fare modelleri; §A.4 korundu. ALKBH5 KO, IL-6 eksikliği ve MRI deneysel/ölçümsel uygulamalardır, öneri değil; 43027279'un hipotalamik özgüllüğü yok. Ledger'a yazılmadı.

## 7. Graf ve matris v293

| Ölçü | VA356 | VA357 |
|---|---|---|
| Kenar | 2468 | **2482** (+14) |
| Düğüm | 1050 | **1053** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 205470.3 > iştah 129575.8 > hipotalamus 100494.1 > leptin 50965.8 > inflamasyon 48056.3 > CBF 34568.4.

## 8. AIKit iç-işleyiş bulgusu

190 uygulamanın ardından rule 7, hipotalamik_gliosis'u tek bir 'obezite iltihabı' anlatısından çıkarıyor: mikroglia gen kaybı metabolik fayda sağlıyor, hipotalamik atrofi gliosis ölçümü olmadan görülüyor ve bir AD modelinde gliosis amid oluşumundan bağımsız seyrediyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA357 zinciri

VA44–VA356 → **VA357: hipotalamik_gliosis 37→40 kaynağa çıkarıldı (mikroglia KO karşı-yönü, volumetrik null, amiloid null'u; hipotalamus/mikroglia/iltihap köprüleri); 2482 kenar/1053 düğüm; matris v293**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va357_hipotalamik_gliosis_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
