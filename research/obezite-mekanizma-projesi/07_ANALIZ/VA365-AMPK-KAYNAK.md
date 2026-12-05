# VA365 — AMPK kaynakça çeşitlendi (54. tur); matris v301

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; AMPK-ilişkili sinyal, kısmi inhibitör geri alımı ve inhibisyonun karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA364-kanonik-v289.csv dosyasından sıfırdan hesaplandı. 39-kaynak katmanında **AMPK** (57 kenar) vardı; hedef AMPK seçildi (alfabetik ilk; son doğrudan hedef VA347'de 36→39 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va365.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42760849** (2026, Gut Microbes) | L. acidophilus, çoklu model | Steatoz/iltihap azaldi, AMPK-ilişkili sinyal değişti; ob/ob'de glisemi iyileşti. |
| **42653692** (2026, Pharmaceuticals) | SSF, HFD + yüksek fruktoz/glukoz | AMPK/ACC fosforilasyonu geri döndü; inhibitörler etkiyi **kısmen** geri aldı. |
| **43081299** (2026, Pathophysiology) | HFD + CR + Compound C | CR bazı CBC değişimlerini geri çevirdi; AMPK inhibisyonu iltihap indekslerini **artırdı**. |

Sonuç: farklı kaynak **39 → 42**; 15 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `AMPK+fructose+KO+mice+liver`, `AMPK+obesity+human+trial+adipose`, `AMPK+hypothalamus+food intake+leptin`; ayrı K5 not-required/inhibition-improved/no-effect sorguları.
- **43081299** AMPK inhibisyonunun CR'nin iltihap profilini bozduğunu verdi → karşı-yön.
- **38902324** dorsomorphin ile AMPK inhibisyonunun follikül aktivasyonunu artırdığını gösterdi → karşı-yön (K5).
- **43032636** metforminin AMPK yerine HK1-glikoliz yoluyla etki ettiğini verdi → kapsam sınırı.
- 43103266, 41922933, 43024104, 42555357, 42810392 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **Bağırsak:** 42760849 mikrobiyom, fruktoz-palmitat modeli ve AMPK sinyalini birlikte ölçtü → bağırsak-beyin/fruktoz/iltihap köprüleri.
- **Fruktoz/DNL:** 42653692 yüksek fruktozlu MASLD modelinde AMPK/ACC'yi geri döndürdü → fruktoz/DNL köprüleri.
- **Kan:** 43081299 AMPK inhibisyonunun iltihap indekslerini artırdığını kaydetti → iltihap köprüsü.
- **Beşli açık:** fare/sıçan karaciğer/kan modelleri; hipotalamus + AMPK + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (inhibitör kısmi geri alımı; AMPK inhibisyonunun karşı-yönü) |
| Ö3 — beşli açık | **Tuttu** (merkezi ölçüm yok) |
| Ö4 — karaciğer/adipoz/hayvan | **Tuttu** (karaciğer/kan modelleri) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu derleme/zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare/sıçan modelleri ve insan mikrobiyom kohortu; §A.4 korundu. Probiyotik, bitkisel formül ve Compound C deneysel uygulamalardır, öneri değil; AMPK İLİŞKİLİ sinyal değişimi nedensel aktivasyon kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v301

| Ölçü | VA364 | VA365 |
|---|---|---|
| Kenar | 2559 | **2574** (+15) |
| Düğüm | 1074 | **1077** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 213587.6 > iştah 136795.5 > hipotalamus 102177.2 > inflamasyon 52424.2 > leptin 51907.2 > CBF 38158.8.

## 8. AIKit iç-işleyiş bulgusu

198 uygulamanın ardından rule 7, AMPK'i tek bir 'enerji sensörü, aktivasyonu iyi' anlatısından çıkarıyor: probiyotik etkileri AMPK ile ilişkili ama nedensel değil, bitkisel formülün etkisi inhibitörlerle yalnızca kısmen geri alınıyor ve AMPK'yı inhibe etmek kalori kısıtlamasının iltihap profilini bozuyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA365 zinciri

VA44–VA364 → **VA365: AMPK 39→42 kaynağa çıkarıldı (AMPK-ilişkili probiyotik sinyali, kısmi inhibitör geri alımı, inhibisyon karşı-yönü; bağırsak/fruktoz/DNL/iltihap köprüleri); 2574 kenar/1077 düğüm; matris v301**; 39-kaynak katmanında 6 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va365_ampk_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
