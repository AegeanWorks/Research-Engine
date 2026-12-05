# VA158 — RS-fMRI merkezi: 4 insan çalışması, aç/tok hipotalamus; matris v94

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; hepsi insan gözlemsel/kesitsel çalışma.

## 1. Hedef

Zayıf-merkez kuralı sekizinci kez uygulandı: `mek:RS_fMRI` (derece 5, sıfır `FULLTEXT_VERIFIED`). Dört **insan** kayıt doğrulandı, **10 kenar** eklendi.

| PMID | Örneklem | Bulgular |
|---|---|---|
| **42230985** | Ergen, ciddi obezite | **Hipotalamik istirahet-hâli bağlantısı** aç ve tok durumda; NCT04208256 çift-kör crossover |
| **43030110** | n=99 | RED-13 ödül bazlı yeme ile rs-fMRI DC/ReHo/VMHC ilişkisi |
| 43012903 | n=48 | Yeme tutumları (AEBQ) ve rs-FC örüntüleri |
| **41495379** | Premenopozal kadınlar | İntranasal insulin × **menstrüal siklus fazı** beyin ağlarını ve food-cue reaktivitesini değiştiriyor |

41495379'dan `TEMPORAL_CONTEXT` kenarı eklendi: siklus fazı, tıpkı VA109'daki örnekleme penceresi gibi, ölçülen sinyalin hangi fazda okunduğunu belirliyor.

## 2. Anlamı

VA125'te `mek:RS_fMRI` yalnızca 27760995 (L-triptofan/MPa) ve 25131690 (insan hipotalamik RSFC) üzerinden kurulmuştu. Bu tur onu **doğrudan iştah ve hipotalamus ölçümlü dört insan çalışmasıyla** destekledi — yine "zayıf merkez = doğru soru sorulmamış" deseni.

42230985 özellikle önemli: hipotalamik bağlantıyı **aç ve tok durumda aynı protokolde** ölçüyor. Bu, VA110'da tanımlanan "aynı protokolda bileşen birleştirme" ilkesinin bir başka örneği.

## 3. Graf ve matris v94

| Ölçü | VA157 | VA158 |
|---|---|---|
| Kenar | 861 | **871** (+10) |
| Düğüm | 438 | **442** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 43497.7 > iştah 20651.1 > hipotalamus 18012.9 > leptin 17354.9 > POMC-AgRP 12328.5 > inflamasyon 8269.3.

## 4. Dürüst kısıt

- Dört çalışma da gözlemsel/kesitsel; nedensellik iddiası yok.
- 41495379 menstrual faz etkisi, fruktoz maruziyeti içermiyor — zaman bağlamı için kullanıldı.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Sekizinci uygulamada kuralın verimi arttı: dört insan birincil çalışma birden eklendi. Zayıf-merkez teşhisi ne doyum ne de istisna gösteriyor — her seferinde eksiklik **belirli bir yöntemin teriminde** (burada "resting-state" yerine "rs-fMRI"/"fasting vs fed" kullanılması) bulunuyor. Kural, literatürün kapsamını değil, sorgu sözlüğünün kapsamını ölçüyor.

## 6. VA44 → VA158 zinciri

VA44–VA157 → **VA158: RS-fMRI merkezi dört insan çalışmasıyla desteklendi, aç/tok hipotalamik bağlantı ve siklus-fazı zaman bağlamı eklendi; 871 kenar/442 düğüm; matris v94**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va158_rsfmri_merkez.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
