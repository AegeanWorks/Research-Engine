# VA364 — poliyol_yolu kaynakça çeşitlendi (53. tur); matris v300

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; korelasyon, vasküler mekanizma ve faz III null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA363-kanonik-v288.csv dosyasından sıfırdan hesaplandı. 38-kaynak katmanında yalnızca **poliyol_yolu** kaldı; hedef bu düğüm seçildi (son doğrudan hedef VA346'da 35→38 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va364.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42477477** (2026, Int J Obes) | POUNDS Lost, 802 overweight/obez | Eritrinol azalısı HOMA-IR/A1c iyileşmesiyle **ilişkili** (korelasyon). |
| **41897339** (2026, Biomolecules) | ApoE-/- fare + HUVEC, AKR1B1 | Aldose redüktaz hedefi endotel enerji dengesini **düzeltti**. |
| **42538062** (2026, Open Heart) | ARISE-HF faz III, 625 hasta | AT-001 ARI: peak VO2 değişimi **anlamlı değil**; ırk farkları gözlendi. |

Sonuç: farklı kaynak **38 → 41**; 8 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `aldose reductase+fructose+mice+KO`, `polyol pathway+diabetic complications+trial`, `sorbitol+HFD+mice+insulin`; K5 inhibitor-no-effect/not-associated/no-difference sorguları.
- **42538062** ARI'nin anlamlı etkisinin olmadığını verdi → `MEASUREMENT_ABSENT`.
- **42477477** yalnızca korelasyon sundu → `PARTIAL_MEASUREMENT`.
- 42286318 (FDS/FDS PET yöntemi), 41089670, 42511318, 42940272, 43043510 zaten grafikte/derleme; birincil sonuç olmadığı için elendi.

## 4. Kopru ve sınırlar

- **Plazma:** 42477477 eritrinolü insulin duyarlılığıyla ilişkilendirdi → korelasyon, nedensellik yok.
- **Damar:** 41897339 AKR1B1/SIRT3/PFKFB3 eksenini endotel enerjisine bağladı → ateroskleroz kapsamı.
- **Faz III null:** 42538062 tedavi etkisinin anlamlı olmadığını kaydetti → `MEASUREMENT_ABSENT`.
- **Beşli açık:** insan kohort/RCT ve fare damar; hipotalamus + poliyol + fruktoz + iştah/leptin bir arada yok (K12e). Bu turda köprü eklenmedi.

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (faz III null; eritrinol azalısı koruma yönünde korelasyon) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — karaciğer/böbrek/sinir/doku | **Kısmen tuttu** (plazma/damar/kardiyomiyopati; karaciğer bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu derleme/zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

İnsan kohort/faz III ve fare damar modeli; §A.4 korundu. Rosmarinik asit ve AT-001 deneysel uygulamalardır, öneri değil; eritrinol ilişkisi nedensellik kurmaz; ırk grupları arası farklar hipotez üreticidir. Ledger'a yazılmadı.

## 7. Graf ve matris v300

| Ölçü | VA363 | VA364 |
|---|---|---|
| Kenar | 2551 | **2559** (+8) |
| Düğüm | 1071 | **1074** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 211701.5 > iştah 136586.4 > hipotalamus 102023.3 > leptin 51923.6 > inflamasyon 51131.6 > CBF 38066.5.

## 8. AIKit iç-işleyiş bulgusu

197 uygulamanın ardından rule 7, poliyol_yolu'yu tek bir 'diyabetik komplikasyon yolu' anlatısından çıkarıyor: plazma şekeralcoholleri kilo kaybıyla birlikte düşüyor, aldose redüktaz hedeflemesi endotel enerjisini düzeltiyor ve faz III inhibitör denemesi anlamlı fayda göstermiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA364 zinciri

VA44–VA363 → **VA364: poliyol_yolu 38→41 kaynağa çıkarıldı (eritrinol korelasyonu, AKR1B1 vasküler mekanizması, faz III null); 2559 kenar/1074 düğüm; matris v300**. 38-kaynak katmanı artık boş; sonraki katman 39 (AMPK, KHK, MRS_BRAIN_FRUCTOZ, POMC-AgRP, RS_fMRI, fMRI_food_cue, tanycit).

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va364_poliyol_yolu_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
