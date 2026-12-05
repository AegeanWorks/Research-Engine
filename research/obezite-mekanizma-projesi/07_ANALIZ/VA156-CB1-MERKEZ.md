# VA156 — CB1 merkezi: hipotalamik nöronlar fruktoza duyarlı; matris v92

**Tarih:** 2026-11-24
**Kural:** Ledger'a yazmaz; tek-hücre kanıtı hayvan, insan değil.

## 1. Hedef

Zayıf-merkez kuralı altıncı kez uygulandı: `mek:CB1` (derece 6, sıfır `FULLTEXT_VERIFIED`). Dört kayıt doğrulandı, **9 kenar** eklendi.

| PMID | Tür | Bulgular |
|---|---|---|
| **40349341** | Fare, çok-doku scRNA-seq | **Hipotalamik nöronlar fruktoza duyarlı**; adiposit öncüleri/makrofajlar HFHS'e yanıtlı; iki diyet de hipotalamik sinaptik yeniden modellemeyi uyarıyor (periferik iltihap yanıtı ayrı katmanda) |
| 39941025 | Sıçan | Binge eating ve obezite mezolimbik endokannabinoid sistemini farklı değiştiriyor (NAc/DS/VTA/RMTg) |
| **41760917** | **63 çalışma meta-analizi** | CB1R ters agonistleri ve CBD alımı azaltıyor; CB1R agonistleri artırıyor |
| 42513202 | Derleme | Palmitoylethanolamid (PEA) insan/hayvan obezitesinde; iltihap bağlantısı |

## 2. Anlamı

40349341, VA131'de tanycit→POMC köprüsüyle kurulan "fruktoz → hipotalamus" bağlantısını **bağımsız bir yöntemle** (çok-doku tek-hücre RNA-seq) doğruluyor. Fruktoz yanıtı hipotalamik nöronlarda, HFHS yanıtı ise periferik yağ dokusu/iltihap hücrelerinde — yani iki diyet aynı sistemin **farklı katmanlarını** hedefliyor. Bu, VA125/VA131'deki ayrımın genişletilmiş hâli.

41760917, CB1'i "obezite derlemesi" olmaktan çıkarıp **ölçülebilir davranışsal bir düğüme** (alım azaltma/artırma) bağlıyor.

## 3. Graf ve matris v92

| Ölçü | VA155 | VA156 |
|---|---|---|
| Kenar | 844 | **853** (+9) |
| Düğüm | 431 | **435** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 43047.5 > iştah 19385.8 > hipotalamus 17230.2 > leptin 16945.6 > POMC-AgRP 11900.4 > **inflamasyon 7690.6** (ilk kez ilk altıda).

## 4. Dürüst kısıt

- 40349341 ve 39941025 fare/sıçan; insan tek-hücre kanıtı bu turda yok.
- 41760917 meta-analiz ağırlıklı olarak klinik öncesi çalışmalar; insan alt grubu heterojen.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

Altıncı zayıf-merkez uygulaması da aynı sonucu verdi: merkezin zayıflığı bir **arama-terimi sorunuydu**. Bu tur bir de yöntemsel çeşitlilik getirdi — aynı "fruktoz → hipotalamus" bağlantısı artık fMRI (VA131), tanycit devresi (VA129) ve tek-hücre transkriptom (bu tur) olmak üzere üç bağımsız yöntemle destekleniyor. Üç yöntemin aynı yönü göstermesi, tek bir yöntemin güçlü sonucundan daha değerli.

## 6. VA44 → VA156 zinciri

VA44–VA155 → **VA156: CB1 merkezi 9 kenarla desteklendi, fruktoz→hipotalamus üçüncü bağımsız yöntemle doğrulandı; 853 kenar/435 düğüm; matris v92**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va156_cb1_merkez.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
