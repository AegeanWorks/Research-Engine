# VA361 — FGF21 kaynakça çeşitlendi (50. tur); matris v297

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; merkezi PVH devresi, karaciğer-KO null'u ve açlık null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA360-kanonik-v285.csv dosyasından sıfırdan hesaplandı. 38-kaynak katmanında **FGF21** (69 kenar) vardı; hedef FGF21 seçildi (alfabetik ilk; son doğrudan hedef VA343'te 35→38 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va361.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **41533444** (2026, PNAS) | Fare FGF21-PVH OXT → VTA DA | Alkol alımını **azaltan** negatif geri besleme; merkezi hipotalamik devre. |
| **41093544** (2026, Endocr J) | Fare β3 agonist + karaciğer Fgf21 KO | Enerji alımı azaldı, FGF21 yükseldi **AMA** etki KO'da da sürdü → FGF21'den bağımsız. |
| **42045447** (2026, EMBO Rep) | Fare hepatosit-özgül Fgf21 KO | Açlık metabolizması **değişmedi**; protein iştahını yönlendirdi. |

Sonuç: farklı kaynak **38 → 41**; 14 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `FGF21+fructose+mice+liver+KO`, `FGF21+obesity+human+placebo+trial`, `FGF21+appetite+food intake+mice+hypothalamus`; ayrı K5 null/bağımsızlık sorguları (`not required`, `no effect`, `independent`).
- **42045447** hepatik FGF21'in açlıkta gerekli olmadığını verdi → `MEASUREMENT_ABSENT`.
- **41093544** yüksek sükroz alımı düşüşünün karaciğer FGF21'inden bağımsız olduğunu kaydetti → `MEASUREMENT_ABSENT`.
- **42393832** Depp1-KO'da kısa açlık uyumunun normal olduğunu verdi (ikincil null).
- 42461584, 42903659, 41920739, 41638650, 41090371, 42883860, 42570698 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **PVH devresi:** 41533444 hipotalamik oksitosin-nöron devresini alkol alımına bağladı → hipotalamus/iştah köprüleri.
- **Karaciğer-KO:** 41093544 artan plazma FGF21'e karşın etkinin KO'da sürmesini verdi → `MEASUREMENT_ABSENT`.
- **Açlık:** 42045447 glukoneogenez/lipoliz/keton üretiminin korunduğunu, protein iştahının değiştiğini kaydetti → `MEASUREMENT_ABSENT` + `PARTIAL_MEASUREMENT`.
- **Beşli açık:** fare PVH/KO; fruktoz aynı protokolde yok, insan ölçümü yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (KO null'ları; iştahı azaltan merkezi devre) |
| Ö3 — beşli açık | **Tuttu** (insan/fruktoz ölçümü yok) |
| Ö4 — karaciğer/adipoz/klinik | **Kısmen tuttu** (karaciğer KO + merkezi PVH; klinik kohort bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu derleme/zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare PVH ve KO modelleri; §A.4 korundu. Alkol, β3 agonist ve genetik silme deneysel uygulamalardır, öneri değil; FGF21 indükleyen şekerler farelerde alkol alımını azalttı, insan önerisi değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v297

| Ölçü | VA360 | VA361 |
|---|---|---|
| Kenar | 2511 | **2525** (+14) |
| Düğüm | 1062 | **1065** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 209371.7 > iştah 132466.5 > hipotalamus 103371.8 > leptin 51763.4 > inflamasyon 49334.1 > CBF 37362.4.

## 8. AIKit iç-işleyiş bulgusu

194 uygulamanın ardından rule 7, FGF21'i tek bir 'açlık/iştah hormonu' anlatısından çıkarıyor: merkezi PVH devresi alımı baskılıyor, karaciğer kaynaklı FGF21 artışına karşın etki KO'da sürüyor ve hepatosit FGF21'i açlık metabolizmasını değil protein seçimini yönetiyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA361 zinciri

VA44–VA360 → **VA361: FGF21 38→41 kaynağa çıkarıldı (PVH merkezi devre, karaciğer-KO null'u, açlık null'u; hipotalamus/iştah köprüleri); 2525 kenar/1065 düğüm; matris v297**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va361_fgf21_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
