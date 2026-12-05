# VA372 — BBB kaynakça çeşitlendi (61. tur); matris v308

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; bariyer onarımı, kan-sinir kapsamı ve serum claudin null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA371-kanonik-v296.csv dosyasından sıfırdan hesaplandı. 40-kaynak katmanında **BBB** (52 kenar) vardı; hedef BBB seçildi (alfabetik ilk; son doğrudan hedef VA354'te 37→40 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va372.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42585680** (2026, Phytomedicine) | 16 hafta HFD fare, pericit LRP1 | ZO-1/Claudin-5 kaybı, hipokampal sızıntı; ZXYF LRP1'i geri döndürdü, CypA/NF-κB/MMP-9'u bastırdı. |
| **43081858** (2026, J Diabetes Investig) | Diyabetik nöropati, kan-sinir bariyeri | Mcam yükseldi, tight junction parçalandı; Mcam susturması **kurtardı**. |
| **43091954** (2026, Int J Mol Sci) | 40 ADHD + 40 kontrol çocuk | Claudin-12/25 yüksek **AMA** düzeltmeye dayanmadı; BBB disfonksiyonu kanıtlanmadı. |

Sonuç: farklı kaynak **40 → 43**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Üç ana sorgu: `BBB+fructose+mice+permeability`, `BBB+obesity+human+MRI`, `BBB+insulin resistance+cohort`; K5 bariatric/exercise/no-change/not-altered sorguları.
- **43091954** claudin-25'in çoklu düzeltmeye dayanmadığını ve BBB disfonksiyonunun kanıtlanmadığını verdi → `MEASUREMENT_ABSENT`.
- **43081858** Mcam susturmasının bariyeri kurtardığını gösterdi → karşı-yön.
- 42642765, 42196588, 42742987 zaten grafikte; derlemeler ve 42914897 (TBI/itaconat) kapsam dışı elendi.

## 4. Kopru ve sınırlar

- **Hipokampus:** 42585680 HFD'nin hipokampal BBB bütünlüğünü pericit LRP1 üzerinden bozduğunu verdi → hipokampus/iltihap köprüleri.
- **Kan-sinir:** 43081858 diyabetik kan-sinir bariyerinde tight junction parçalanmasını ve MCAM susturmasının onarımını kaydetti → kapsam sınırı belirtildi.
- **Serum:** 43091954 çocukluk serum claudinlerini ölçtü; doğrudan BBB geçirgenliği değil → `MEASUREMENT_ABSENT` + `PARTIAL_MEASUREMENT`.
- **Beşli açık:** insan+hipotalamus+BBB+fruktoz+iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (serum claudin null'u; iki bariyer onarımı karşı-yönü) |
| Ö3 — beşli açık | **Tuttu** (merkezi fruktoz ölçümü yok) |
| Ö4 — insan görüntüleme/hayvan damar | **Kısmen tuttu** (fare damar + insan serum; insan görüntüleme bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu derleme/zaten grafikte; 3'ü doğrulandı |

## 6. Dürüst kısıt

Fare HFD/diyabet modelleri ve insan çocuk serum kohortu; §A.4 korundu. ZXYF ve Mcam susturması deneysel uygulamalardır, öneri değil; 43081858 kan-sinir, 43091954 serum belirtecidir, doğrudan BBB ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris v308

| Ölçü | VA371 | VA372 |
|---|---|---|
| Kenar | 2654 | **2665** (+11) |
| Düğüm | 1095 | **1098** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 220862.2 > iştah 144517.2 > hipotalamus 106582.8 > inflamasyon 53748.0 > leptin 52675.2 > CBF 38872.6.

## 8. AIKit iç-işleyiş bulgusu

205 uygulamanın ardından rule 7, BBB'yi tek bir 'obezitede sızdıran bariyer' anlatısından çıkarıyor: HFD hasarını pericit LRP1 kaybı açıklıyor, diyabetik kan-sinir bariyeri gen susturmasıyla onarılıyor ve insan serum claudinleri BBB disfonksiyonunu kanıtlamıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA372 zinciri

VA44–VA371 → **VA372: BBB 40→43 kaynağa çıkarıldı (HFD pericit LRP1 hasarı, kan-sinir onarımı, serum claudin null'u; hipokampus/iltihap köprüleri); 2665 kenar/1098 düğüm; matris v308**. 40-kaynak katmanında 5 düğüm kaldı.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va372_bbb_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
